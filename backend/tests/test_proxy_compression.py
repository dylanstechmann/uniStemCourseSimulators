"""Tests for BREACH-safe proxy compression, header inheritance, and log redaction."""

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

PUBLIC_API_PATHS = (
    "/api/v1/courses",
    "/api/v1/curriculum",
    "/api/v1/sources",
    "/api/v1/bench/protocols",
    "/api/v1/courses/cell-biology",
)

SENSITIVE_API_PATHS = (
    "/api/v1/auth/session",
    "/api/v1/auth/login",
    "/api/v1/auth/register",
    "/api/v1/auth/guest",
    "/api/v1/courses/cell-biology/lessons/cell-biology-1",
    "/api/v1/courses/cell-biology/versions/0.1.0/lessons/cell-biology-1",
    "/api/v1/courses/cell-biology/questions/q1/attempts",
    "/api/v1/learning/summary",
    "/api/v1/enrollments",
    "/api/v1/notes",
    "/api/v1/progress/cell-biology",
    "/api/v1/reviews",
    "/api/v1/reviews/cell-biology",
    "/api/v1/gradebook/cell-biology",
    "/api/v1/learner/export",
    "/api/v1/bench/protocols/micropipette-gravimetric-verification/replay",
)


def _assert_balanced_braces(config_text: str) -> None:
    depth = 0
    for char in config_text:
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            assert depth >= 0, "Unbalanced closing brace in proxy configuration"
    assert depth == 0, "Unbalanced opening brace in proxy configuration"


def _extract_block(config_text: str, header_pattern: str) -> str:
    """Extract the full body of a brace-delimited block, preserving nested blocks."""
    match = re.search(header_pattern + r"\s*\{", config_text, flags=re.MULTILINE)
    assert match is not None, f"Could not find block matching {header_pattern!r}"
    start = match.end()
    depth = 1
    idx = start
    while idx < len(config_text) and depth > 0:
        if config_text[idx] == "{":
            depth += 1
        elif config_text[idx] == "}":
            depth -= 1
        idx += 1
    assert depth == 0, f"Unclosed block matching {header_pattern!r}"
    return config_text[start : idx - 1]


def _parse_nginx_locations(config_text: str) -> list[tuple[str, str]]:
    """Extract (location_spec, block_body) tuples from nginx.conf."""
    locations: list[tuple[str, str]] = []
    for match in re.finditer(r"location\s+([^{]+?)\s*\{([^}]*)\}", config_text, flags=re.DOTALL):
        locations.append((match.group(1).strip(), match.group(2)))
    return locations


def _strip_nginx_location_blocks(server_body: str) -> str:
    """Return only server-scope directives outside location blocks."""
    return re.sub(r"location\s+[^{]+?\{[^}]*\}", "", server_body, flags=re.DOTALL)


def _nginx_spec_matches(spec: str, path: str) -> bool:
    if spec.startswith("= "):
        return path == spec[2:].strip()
    if spec.startswith("~ "):
        return re.search(spec[2:].strip(), path) is not None
    return False


def test_nginx_breach_safe_compression_header_inheritance_and_assets():
    nginx_conf = (REPO_ROOT / "frontend" / "nginx.conf").read_text(encoding="utf-8")
    _assert_balanced_braces(nginx_conf)

    server_body = _extract_block(nginx_conf, r"^\s*server")
    server_scope = _strip_nginx_location_blocks(server_body)

    # Server-level gzip settings must enable compression for proxied JSON catalog routes.
    assert re.search(r"^\s*gzip\s+on;", server_scope, flags=re.MULTILINE)
    assert re.search(r"^\s*gzip_vary\s+on;", server_scope, flags=re.MULTILINE)
    assert re.search(r"^\s*gzip_proxied\s+any;", server_scope, flags=re.MULTILINE)
    gzip_types_match = re.search(r"^\s*gzip_types\s+([^;]+);", server_scope, flags=re.MULTILINE)
    assert gzip_types_match is not None
    assert "application/json" in gzip_types_match.group(1).split()

    # Shared proxy_set_header directives live at server scope and are never shadowed in locations.
    for header_name in ("Host", "X-Real-IP", "X-Forwarded-For", "X-Forwarded-Proto"):
        assert re.search(
            rf"^\s*proxy_set_header\s+{re.escape(header_name)}\s+\S+;",
            server_scope,
            flags=re.MULTILINE,
        ), f"server scope missing proxy_set_header {header_name}"

    locations = _parse_nginx_locations(server_body)
    by_spec = dict(locations)

    for spec, body in locations:
        assert "add_header" not in body, (
            f"location {spec!r} must not define add_header (drops inherited server security headers)"
        )
        assert "proxy_set_header" not in body, (
            f"location {spec!r} must not define proxy_set_header (drops inherited server proxy headers)"
        )

    # Vite hashed assets cache aggressively, fail closed on missing chunks, and inherit security headers.
    assert "^~ /assets/" in by_spec
    assets_body = by_spec["^~ /assets/"]
    assert re.search(r"\bexpires\s+1y;", assets_body)
    assert re.search(r"\btry_files\s+\$uri\s+=404;", assets_body)
    assert "add_header" not in assets_body

    # Fallback /api/ MUST disable gzip to prevent BREACH on CSRF/variant tokens & private data.
    assert "/api/" in by_spec
    assert re.search(r"\bgzip\s+off;", by_spec["/api/"])

    # Every /api/ location block must forward to http://api:8000.
    api_locations = [(spec, body) for spec, body in locations if "/api/" in spec]
    assert len(api_locations) == 6
    for spec, body in api_locations:
        assert re.search(r"\bproxy_pass\s+http://api:8000;", body), (
            f"API location {spec!r} must proxy_pass to http://api:8000"
        )

    # Exactly the 5 public, unauthenticated, read-only catalog JSON routes may enable gzip on.
    expected_public_api_specs = {
        "= /api/v1/courses",
        "= /api/v1/curriculum",
        "= /api/v1/sources",
        "= /api/v1/bench/protocols",
        "~ ^/api/v1/courses/[^/]+$",
    }
    api_gzip_on_specs = {
        spec
        for spec, body in api_locations
        if re.search(r"\bgzip\s+on;", body)
    }
    assert api_gzip_on_specs == expected_public_api_specs

    # Extract the actual regex allowlist directly from nginx.conf rather than hardcoding a copy.
    regex_specs = [spec for spec in api_gzip_on_specs if spec.startswith("~ ")]
    assert len(regex_specs) == 1
    extracted_course_regex = re.compile(regex_specs[0][2:].strip())
    assert extracted_course_regex.search("/api/v1/courses/cell-biology")

    for public_path in PUBLIC_API_PATHS:
        assert any(_nginx_spec_matches(spec, public_path) for spec in api_gzip_on_specs), (
            f"expected nginx allowlist to compress {public_path}"
        )

    for sensitive_path in SENSITIVE_API_PATHS:
        assert not any(_nginx_spec_matches(spec, sensitive_path) for spec in api_gzip_on_specs), (
            f"nginx must not compress sensitive route {sensitive_path}"
        )


def test_caddyfile_breach_safe_compression_single_pass_and_log_redaction():
    caddyfile = (REPO_ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")
    _assert_balanced_braces(caddyfile)

    # Must NOT have an unscoped global `encode zstd gzip` line.
    assert not re.search(r"^\s*encode\s+(?:zstd|gzip)\b", caddyfile, flags=re.MULTILINE)

    # Must scope `encode` to the named matcher `@compressible_public`.
    assert re.search(
        r"^\s*encode\s+@compressible_public\s+zstd\s+gzip\s*$",
        caddyfile,
        flags=re.MULTILINE,
    )

    matcher_body = _extract_block(caddyfile, r"^\s*@compressible_public")
    assert re.search(r"\bmethod\s+GET\s+HEAD\b", matcher_body)

    regex_match = re.search(r"\bpath_regexp\s+(\S+)", matcher_body)
    assert regex_match is not None
    caddy_pattern = re.compile(regex_match.group(1))

    # Static assets and the exact same 5 public read-only catalog JSON routes match.
    for public_path in (
        "/",
        "/index.html",
        "/assets/index-abc123.js",
        "/assets/StudyTools-xyz789.js",
        "/assets/style-123.css",
        "/favicon.svg",
        *PUBLIC_API_PATHS,
    ):
        assert caddy_pattern.search(public_path), f"expected Caddy to compress {public_path}"

    # Auth, lesson variant-token, and authenticated learner endpoints MUST NOT match.
    for sensitive_path in SENSITIVE_API_PATHS:
        assert not caddy_pattern.search(sensitive_path), (
            f"Caddy must not compress sensitive route {sensitive_path}"
        )

    # Single-pass compression: strip Accept-Encoding upstream inside reverse_proxy web:80.
    proxy_body = _extract_block(caddyfile, r"^\s*reverse_proxy\s+web:80")
    assert re.search(r"^\s*header_up\s+-Accept-Encoding\s*$", proxy_body, flags=re.MULTILINE)

    # Structured access/error logs must redact sensitive headers (Cookie, Authorization, X-Csrf-Token),
    # and Caddy requires any global options block `{ ... }` to precede snippets/sites with single-pass imports.
    def _expand_single_pass_imports(text: str, block_start: int, body: str) -> str:
        snippet_positions: dict[str, tuple[int, str]] = {}
        for sm in re.finditer(r"(?m)^[ \t]*\(([A-Za-z0-9_-]+)\)[ \t]*\{", text):
            snippet_positions[sm.group(1)] = (sm.start(), _extract_block(text, rf"^\s*\({re.escape(sm.group(1))}\)"))

        def _replace(match: re.Match[str]) -> str:
            snippet_name = match.group(1)
            assert snippet_name in snippet_positions, f"Unknown Caddyfile snippet import: {snippet_name}"
            defined_at, snippet_body = snippet_positions[snippet_name]
            assert defined_at < block_start + match.start(), (
                f"Caddyfile forward-references snippet ({snippet_name}) before declaration"
            )
            return snippet_body

        return re.sub(r"^\s*import\s+([A-Za-z0-9_-]+)\s*$", _replace, body, flags=re.MULTILINE)

    for header_pattern in (r"^\s*log\s+default", r"^\s*log\s*(?=\{)"):
        hdr_match = re.search(header_pattern, caddyfile, flags=re.MULTILINE)
        assert hdr_match is not None, f"Caddyfile missing block matching {header_pattern}"
        log_body = _expand_single_pass_imports(
            caddyfile, hdr_match.start(), _extract_block(caddyfile, header_pattern)
        )
        assert re.search(r"^\s*output\s+stdout\s*$", log_body, flags=re.MULTILINE)
        filter_body = _extract_block(log_body, r"^\s*format\s+filter")
        assert re.search(r"^\s*wrap\s+json\s*$", filter_body, flags=re.MULTILINE)
        fields_body = _extract_block(filter_body, r"^\s*fields")
        for header_name in ("Cookie", "Authorization", "X-Csrf-Token"):
            assert re.search(
                rf"^\s*request>headers>{re.escape(header_name)}\s+delete\s*$",
                fields_body,
                flags=re.MULTILINE,
            ), f"Caddy log filter must delete request>headers>{header_name}"
