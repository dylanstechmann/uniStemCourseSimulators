#!/usr/bin/env python3
"""Check that the arithmetic shown to learners agrees with itself and with the stored answer keys.

Four checks run over the committed course packages:

1. ``equation``: when both sides of an ``=`` or ``≈`` are plain numbers (functions, powers, units and simple LaTeX
   are understood), both sides are evaluated and compared. The allowance comes from the digits on display, so
   ``2.0 / 3.0 = 0.67`` passes and ``2.0 / 3.0 = 0.76`` does not.
2. ``key``: the worked solution of a numeric item must arrive at the stored answer key within its effective tolerance
   (absolute ``tolerance`` plus ``relative_tolerance * abs(answer)``), respecting unit conversions for ``unit``.
3. ``hint``: deterministic spec check flagging hints that appear truncated at a decimal point relative to the solution.
4. ``tolerance``: deterministic spec check verifying non-integer numeric items (including ``data_interpretation``
   ``field_specs`` and ``randomization.variants``) accept 4-significant-figure rounding unless tighter precision is
   stated in the prompt or ``significant_figures`` is set.

An equation containing a symbol the tool does not recognise is skipped, never guessed at. The tool cannot tell
whether the right formula was chosen, whether a source supports a claim, or whether a course is any good. A clean
run is evidence of consistent arithmetic only; it is not a subject-matter review.

Recorded exceptions live in ``tools/worked_arithmetic_exceptions.json`` with schema:

    {"exceptions": [{"course": "<course-id>", "location": "<location>", "detail": "<detail>"}]}

Only prose findings (``equation`` and ``key``) consult recorded exceptions. Deterministic spec findings (``hint`` and
``tolerance``) are never suppressed by the exception file. Any recorded exception that does not match a current prose
finding is reported as stale and fails ``--check``.

    python tools/worked_arithmetic_audit.py                   # print findings
    python tools/worked_arithmetic_audit.py --check           # exit 1 on unexplained findings, spec violations, or stale exceptions
    python tools/worked_arithmetic_audit.py --json            # print totals, recorded/stale exceptions, and findings as JSON
    python tools/worked_arithmetic_audit.py --course <id>     # scope audit, totals, findings, and exceptions to one course
"""
from __future__ import annotations

import argparse
import importlib.machinery
import importlib.util
import json
import math
import multiprocessing
import os
import pickle
import re
import sys
from collections import Counter
from concurrent.futures import BrokenExecutor, ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COURSES = ROOT / "content" / "courses"
EXCEPTIONS = ROOT / "tools" / "worked_arithmetic_exceptions.json"
PROSE_EXCEPTION_KINDS = frozenset({"equation", "key"})

SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")
_THIN_SPACE_REPLACEMENTS = (("\u2009", " "), ("\u202f", " "), ("\xa0", " "), ("\u200a", " "))
_SYMBOL_REPLACEMENTS = (
    ("×", "*"), ("·", "*"), ("⋅", "*"), ("−", "-"), ("÷", "/"), ("√", " sqrt"), ("≃", "≈"), ("½", "(1/2)"),
)

FUNCTIONS = {
    "sqrt": math.sqrt, "exp": math.exp, "ln": math.log, "log10": math.log10, "log2": math.log2, "log": math.log10,
    "sin": math.sin, "cos": math.cos, "tan": math.tan, "arcsin": math.asin, "arccos": math.acos, "arctan": math.atan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan, "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
    "arcsinh": math.asinh, "asinh": math.asinh, "arccosh": math.acosh, "acosh": math.acosh, "arctanh": math.atanh,
    "atanh": math.atanh, "erf": math.erf, "erfc": math.erfc, "abs": abs,
}
INVERSE_TRIG = {math.asin, math.acos, math.atan}
FORWARD_TRIG = {"sin", "cos", "tan"}
INVERSES = {"sin": math.asin, "cos": math.acos, "tan": math.atan, "sinh": math.asinh, "cosh": math.acosh,
            "tanh": math.atanh}
NUMBER_WORDS = {word: value for value, word in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
    "seventeen eighteen nineteen twenty".split())}

_PREFIXED = {
    "m": "k c m µ μ u n p f", "g": "k m µ μ u n p f", "s": "m µ μ u n p f", "L": "m µ μ u n p f d", "l": "m µ μ",
    "M": "m µ μ u n p f", "mol": "k m µ μ u n p f", "V": "k M m µ μ u n", "A": "k m µ μ u n p f", "W": "k M G m µ μ u n",
    "J": "k M G m µ μ u n p f", "N": "k M m µ μ u n p f", "Pa": "k M G m µ μ u h", "Hz": "k M G T m", "Ω": "k M G m",
    "Ohm": "k M G m", "ohm": "k M G m", "F": "m µ μ u n p f", "H": "m µ μ u n p", "S": "m µ μ u n p", "C": "m µ μ u n p f",
    "T": "m µ μ u n", "eV": "k M G m", "Gy": "m k c µ μ", "Sv": "m µ μ", "Bq": "k M G T", "Ci": "m µ μ n", "bar": "m",
    "cal": "k", "Wh": "k M G", "B": "k K M G T", "bit": "k M G", "FLOP": "G T M", "mm": "", "K": "m", "Da": "k M",
    "rad": "m µ μ n",
}
UNITS = set(_PREFIXED) | {prefix + base for base, prefixes in _PREFIXED.items() for prefix in prefixes.split()}
UNITS |= set(
    "min h hr hours hour d day days week weeks yr year years rad deg degrees sr rpm atm Torr mmHg psi Å U IU CU ppm ppb dB dBm "
    "dBi Np bits byte bytes cells cell fold ratio kcal Btu lb t kt ha au a.u. sec seconds second minutes minute "
    "cycles cycle photons photon electrons electron counts count cpm dpm GWd MWd MWh kWh GWh MWe MWt kWe kWt VA kVA "
    "MVA var kvar cP mPa pN nN CFU PFU MOI vg copies copy reads read gal cd lm lx Pas mils mil mol% wt% vol% pp "
    "pcm percent million billion CPM arcsec bm molecules".split())

TOKEN = re.compile(
    r"(?P<space>\s+)"
    r"|(?P<word>[A-Za-z_][A-Za-z0-9_'′]*(?![^\Wπ]|['′])|[^\W\dπ](?:[^\Wπ]|['′])*)"
    r"|(?P<num>\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|\.\d+)"
    r"|(?P<pow>\*\*)|(?P<op>[*/+\-()])|(?P<eq>[=≈])|(?P<const>π)|(?P<pct>[%‰°])|(?P<other>.)",
    re.S,
)
# Punctuation that can stand next to a complete expression. Everything else (|, ±, ∫, …) makes it unreadable.
BOUNDARY = set(",;.:!?\"“”‘’—→⇒<>≤≥≪≫~\n[]{}…✓✗&")
NATURAL_WORD = re.compile(r"[a-z]{2,}|[A-Z][a-z]{2,}|[A-Z]{3,}")
# Words after which a sign or an opening parenthesis starts a new expression rather than continuing "f(3)" or "x - 1".
CONNECTORS = set("a an and are as at be equals for from gives giving hence is leaves leaving namely of or so than that the then "
                 "thus to totaling totalling was with yield yielding yields".split())
# Conversion factors, offered only when a unit of that family is written on one of the two sides. Powers of ten are
# always allowed between different units, because prefixes and percentages change nothing else.
CONVERSIONS = tuple((re.compile(rf"(?<![A-Za-z])(?:{units})(?![A-Za-z])"), factors) for units, factors in (
    ("min|minutes?|h|hrs?|hours?|d|days?|weeks?|yr|years?|rpm|cpm|dpm|L/min",
     (60, 3600, 24, 86400, 1440, 7, 168, 365, 365.25, 8760, 8766, 31536000, 31557600, 525600)),
    ("rad|[mµμn]rad|deg|degrees|rpm|cycles?|Hz|[kMGT]Hz|arcsec", (180 / math.pi, 2 * math.pi, 30 / math.pi, 648000 / math.pi)),
    ("mmHg|Torr|atm|psi", (133.322, 760, 101.325, 6.89476, 14.6959, 51.7149)),
    ("k?cal", (4.184, 4.1868)), ("Btu", (1055.06, 3.412)), ("[kMG]?eV", (1.602177, 96.4853, 8.06554)), ("u|k?Da", (1.66054,)),
    ("mils?|in|ft", (2.54, 0.3048)), ("bits?|[kKMG]?B|bytes?", (8, 1024, 1024**2)), ("Ci|[mµμn]Ci", (3.7,)),
    ("[mµμnpf]?M|mol|molecules|cells?|copies|photons?|[kM]?J/mol", (6.02214, 96.4853)), (r"cm\^-1", (83.5935,)), ("[kM]?Wh", (3.6, 3600)), ("lb", (4.53592,)),
))
DEGREE = re.compile("°(?![CF])")
PRECISION_WORDING = re.compile(
    r"significant fig|decimal place|decimals|\bdigits\b|nearest|whole number|\binteger\b"
    r"|\bexact(?:ly)? (?:count|integer|fraction|value)|round(?:ed)? to|places after",
    re.I,
)

# Pre-compiled patterns for LaTeX, Markdown, normalisation, and parsing.
_UPRIGHT_RE = re.compile(
    r"\\(?:mathrm|text|operatorname|textrm|mbox|rm|mathsf)\s*\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|\\[A-Za-z]+"
)
_BARE_LETTER_RE = re.compile(r"(?<![A-Za-z])(?!e\s*\^)([A-Za-z])(?![A-Za-z])")
_DTCFRAC_RE = re.compile(r"\\(?:d|t|c)frac(?![A-Za-z])")
_FRAC_DIGITS_RE = re.compile(r"\\frac\s*(\d)\s*(\d)")
_BRACE_COMMA_RE = re.compile(r"(?<=\d)\{,\}(?=\d)")
_STYLE_DELIM_RE = re.compile(
    r"\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big|bigg|Bigg|displaystyle|textstyle|limits|nolimits)(?![A-Za-z])\.?"
)
_MU_TEXT_RE = re.compile(r"\\mu\s*\\(?:mathrm|text|rm)\s*\{\s*")
_SQRT_OPT_RE = re.compile(r"\\sqrt\s*\[(\d+)\]")
_WRAPPER_COMMANDS = (
    "\\mathrm", "\\text", "\\operatorname", "\\mathbf", "\\textbf", "\\boldsymbol", "\\mathit", "\\textit",
    "\\boxed", "\\rm", "\\mathsf", "\\textrm", "\\mbox",
)
_EXPAND_PATTERNS: dict[str, re.Pattern[str]] = {
    cmd: re.compile(re.escape(cmd) + r"(?![A-Za-z])")
    for cmd in (*_WRAPPER_COMMANDS, "\\nthroot", "\\sqrt", "\\frac")
}
_THIN_SPACE_MUL_RE = re.compile(
    r"(?<=[\d)}])\s*\\[,;:!]\s*(?=\(\s*[-+]?[\d.(])(?!\(\s*[-+]?[\d.,{}]+\s*(?:\\?%|\\?[A-Za-zµμΩ°])[^()^+*]*\))"
)
_CIRC_RE = re.compile(r"\^\s*(?:\{\s*\\circ\s*\}|\\circ)")
_LATEX_LOG_BASE_RE = re.compile(r"\\log\s*_\s*(?:\{\s*(10|2)\s*\}|(2))")
_ALIGN_EQ_RE = re.compile(r"\\\\\s*(?:\[[^\]]*\])?\s*&?\s*(?==|\\approx)")
_LATEX_SYMBOL_MAP = {
    "\\\\": " ; ",
    "&": " ",
    "\\times": "*",
    "\\cdot": "*",
    "\\div": "/",
    "\\approx": "≈",
    "\\simeq": "≈",
    "\\cong": "≈",
    "\\%": "%",
    "\\pi": "π",
    "\\mu": "μ",
    "\\Omega": "Ω",
    "\\pm": "±",
    "\\$": " unreadable_cmd ",
    "\\,": " ",
    "\\;": " ",
    "\\:": " ",
    "\\!": "",
    "\\ ": " ",
    "~": " ",
}
_LATEX_SYMBOL_RE = re.compile(
    r"\\\\|&|~|\\(?:times|cdot|div|approx|simeq|cong|pi|mu|Omega|pm)(?![A-Za-z])|\\[%$,;:! ]"
)
_LATEX_REL_RE = re.compile(
    r"\\(?:q?quad|implies|Rightarrow|rightarrow|to|Longrightarrow|le|leq|ge|geq|ll|gg|lt|gt|ne|neq|sim|propto)(?![A-Za-z])"
)
_LATEX_FUNC_RE = re.compile(
    r"\\(exp|ln|log|sin|cos|tan|arcsin|arccos|arctan|sinh|cosh|tanh)(?![A-Za-z])"
)
_LATEX_SUB_RE = re.compile(r"_\s*\{([^{}]*)\}")
_NON_WORD_RE = re.compile(r"\W+")
_LATEX_SUP_RE = re.compile(r"\^\s*\{([^{}]*)\}")
_LATEX_UNKNOWN_CMD_RE = re.compile(r"\\[A-Za-z]+")

_MD_FENCE_RE = re.compile(r"```.*?```", re.S)
_MD_MATH_SPLIT_RE = re.compile(r"(\$\$.+?\$\$|\$[^$\n]+?\$)", re.S)
_MD_LINK_RE = re.compile(r"\]\([^)\s]*\)")
_MD_PIPE_RE = re.compile(r"(?m)(?<!\|)\|(?!\|)")

_NORM_THOUSANDS_RE = re.compile(r"(?<=\d),(?=\d{3}(?!\d))")
_NORM_FOLD_END_RE = re.compile(r"(?<=\d)×(?=[\s,.;:!?)]|$)(?!\s*[\d(])")
_NORM_FOLD_SIGN_RE = re.compile(r"(?<=\d)\s*(?:×|\*)(?=\s*\(\s*[+~])")
_NORM_FOLD_DB_RE = re.compile(r"(?<=\d)\s*(?:×|\*)(?=\s*\(\s*[-+−]?[\d.]+\s*dB)")
_NORM_X_MUL_RE = re.compile(r"(?<=\d)\s+x\s+(?=\d)")
_NORM_STRESS_LABEL_RE = re.compile(r"(_\w+,\w+)=[-−]?\d+(?=\s*=)")
_NORM_SUB_COMMA_RE = re.compile(r"(_\w+),(?=\w)")
_NORM_PER_DAYS_RE = re.compile(r"(?<=[A-Za-z])/\d+ (?=d\b|days\b)")
_NORM_HALF_POW_RE = re.compile(r"\^1/2\b")
_NORM_UNIT_NEG_EXP_RE = re.compile(r"(?<=\d )(s|min|h|d|K|m|M|cm|mm|mol|L|kg)[-−](\d)\b(?!\s*[\d.(*/×])")
_NORM_SUPER_RE = re.compile(r"([⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)")
_NORM_LOG_BASE_RE = re.compile(r"\blog_?(10|2)(?=\s*\()|\blog_?(10|2)\b")
_NORM_LOG10_SUB_RE = re.compile(r"\blog₁₀")
_NORM_LOG2_SUB_RE = re.compile(r"\blog₂")
_NORM_NUM_HYPHEN_WORD_RE = re.compile(r"(?<=\d)-(?=[A-Za-z]{2,})")

_VOWEL_RE = re.compile(r"[aeiouyAEIOUY]")
_WS_RE = re.compile(r"\s+")
_VARIANCE_E2_RE = re.compile(r"e\*\*\(?2\)?")
_WHOLE_INT_RE = re.compile(r"[-+]?\s*(\d+)(?![\d.])")
_SYMBOL_UNIT_RE = re.compile(r"\W*[A-Za-z]|mg")
_TIME_FACTORS = frozenset({60.0, 3600.0, 24.0, 86400.0})
SHARE = re.compile(r"\b(\w+) (?:out )?of (?:the )?(\w+)\b")


class Unreadable(Exception):
    """The tokens do not form a purely numeric expression."""


@dataclass(slots=True)
class Token:
    kind: str
    value: str
    start: int
    spaced: bool


_END_TOKEN = Token("end", "", -1, True)


@dataclass(slots=True)
class Node:
    """A small expression tree. ``half`` is half of the last displayed digit of a literal."""

    kind: str
    value: object = None
    children: list = field(default_factory=list)
    half: float = 0.0
    ambiguous: bool = False

    def literals(self):
        if self.kind == "num":
            yield self
        for child in self.children:
            yield from child.literals()

    def has_ambiguous(self) -> bool:
        if self.ambiguous:
            return True
        return any(child.has_ambiguous() for child in self.children)

    def evaluate(self, log=math.log10, degrees=False):
        kids = [child.evaluate(log, degrees) for child in self.children]
        if self.kind == "num":
            return self.value
        if self.kind == "neg":
            return -kids[0]
        if self.kind == "call":
            if degrees and self.ambiguous and self.value in (math.sin, math.cos, math.tan):
                kids = [math.radians(kids[0])]
            return (log if self.value is math.log10 and self.ambiguous else self.value)(*kids)
        left, right = kids
        if self.kind == "+":
            return left + right
        if self.kind == "-":
            return left - right
        if self.kind == "*":
            return left * right
        if self.kind == "/":
            return left / right
        if abs(right) > 400:
            raise OverflowError
        result = left ** right
        if isinstance(result, complex):
            raise ValueError
        return result


# The base of a bare "log" and the unit of a bare trigonometric argument are not stated, so each reading is tried.
READINGS = ((math.log10, False), (math.log, False), (math.log10, True))


def value_and_allowance(node: Node, log=math.log10, degrees=False):
    """Return the value and how far display rounding of its literals could move it."""
    try:
        base = node.evaluate(log, degrees)
        allowance = 0.0
        for literal in node.literals():
            if not literal.half:
                continue
            original, moved = literal.value, []
            for candidate in (original + literal.half, original - literal.half):
                literal.value = candidate
                try:
                    moved.append(abs(node.evaluate(log, degrees) - base))
                except (ArithmeticError, ValueError):
                    pass
            literal.value = original
            allowance += max(moved, default=0.0)
        return (float(base), allowance) if math.isfinite(base) else None
    except (ArithmeticError, ValueError, TypeError):
        return None


def _braced(text: str, start: int):
    """Return the contents of the balanced {...} group at ``start`` and the index after it."""
    depth = 0
    for index in range(start, len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:index], index + 1
    raise ValueError("unbalanced braces")


def _argument(text: str, start: int):
    while start < len(text) and text[start] == " ":
        start += 1
    if start < len(text) and text[start] == "{":
        return _braced(text, start)
    if start < len(text) and text[start] != "\\":
        return text[start], start + 1
    raise ValueError("unsupported argument")


def _expand(text: str, command: str, arity: int, render, pattern: re.Pattern[str] | None = None) -> str:
    if command not in text:
        return text
    if pattern is None:
        pattern = _EXPAND_PATTERNS.get(command)
        if pattern is None:
            pattern = re.compile(re.escape(command) + r"(?![A-Za-z])")
            _EXPAND_PATTERNS[command] = pattern
    while (match := pattern.search(text)):
        try:
            position, arguments = match.end(), []
            for _ in range(arity):
                argument, position = _argument(text, position)
                arguments.append(argument)
            text = text[:match.start()] + render(*arguments) + text[position:]
        except ValueError:
            text = text[:match.start()] + " unreadable_cmd " + text[match.end():]
    return text


def _mark_variables(text: str) -> str:
    """Prime every bare letter: in math mode "25 K" is 25 times K, while "25 \\text{ K}" is a temperature."""
    if "\\" not in text:
        return _BARE_LETTER_RE.sub(r"\1′", text)
    pieces, last = [], 0
    for match in _UPRIGHT_RE.finditer(text):
        pieces.append(_BARE_LETTER_RE.sub(r"\1′", text[last:match.start()]))
        pieces.append(match.group())
        last = match.end()
    pieces.append(_BARE_LETTER_RE.sub(r"\1′", text[last:]))
    return "".join(pieces)


def _pad_body(body: str) -> str:
    return f" {body} "


def _render_nthroot(degree: str, body: str) -> str:
    return f" (({body})**(1/{degree}))"


def _render_sqrt(body: str) -> str:
    return f" sqrt({body})"


def _render_frac(top: str, bottom: str) -> str:
    return f" (({top})/({bottom}))"


def _replace_latex_log(match: re.Match[str]) -> str:
    return " log" + (match.group(1) or match.group(2)) + " "


def _replace_latex_symbol(match: re.Match[str]) -> str:
    return _LATEX_SYMBOL_MAP[match.group(0)]


def _replace_latex_sub(match: re.Match[str]) -> str:
    return "_" + _NON_WORD_RE.sub("", match.group(1)) + "_"


def latex_to_plain(text: str) -> str:
    """Rewrite the LaTeX subset used in the lessons as the plain notation used in question banks."""
    has_backslash = "\\" in text
    if has_backslash:
        if "frac" in text:
            text = _DTCFRAC_RE.sub(r"\\frac", text)
            text = _FRAC_DIGITS_RE.sub(r"\\frac{\1}{\2}", text)
        if "{,}" in text:
            text = _BRACE_COMMA_RE.sub("", text)
        text = _STYLE_DELIM_RE.sub("", text)
        if "\\mu" in text:
            text = _MU_TEXT_RE.sub(r"\\mathrm{μ", text)
        text = _mark_variables(text)
        if "\\sqrt" in text:
            text = _SQRT_OPT_RE.sub(r"\\nthroot{\1}", text)
        for command in _WRAPPER_COMMANDS:
            if command in text:
                text = _expand(text, command, 1, _pad_body, _EXPAND_PATTERNS[command])
        if "\\nthroot" in text:
            text = _expand(text, "\\nthroot", 2, _render_nthroot, _EXPAND_PATTERNS["\\nthroot"])
        if "\\sqrt" in text:
            text = _expand(text, "\\sqrt", 1, _render_sqrt, _EXPAND_PATTERNS["\\sqrt"])
        if "\\frac" in text:
            text = _expand(text, "\\frac", 2, _render_frac, _EXPAND_PATTERNS["\\frac"])
        # A thin space before a bracketed number is a product, as in "0.023\\,(30000)^{0.8}"; before a bracketed quantity
        # with a unit or a percent sign, as in "0.500\\,(50.0\\%)", it introduces a restatement.
        if "\\" in text:
            text = _THIN_SPACE_MUL_RE.sub("*", text)
            if "\\circ" in text:
                text = _CIRC_RE.sub("°", text)
            if "\\log" in text:
                text = _LATEX_LOG_BASE_RE.sub(_replace_latex_log, text)
            if "\\\\" in text:
                text = _ALIGN_EQ_RE.sub(" ", text)
        text = _LATEX_SYMBOL_RE.sub(_replace_latex_symbol, text)
        if "\\" in text:
            text = _LATEX_REL_RE.sub(" ; ", text)
            text = _LATEX_FUNC_RE.sub(r" \1", text)
    else:
        if "{,}" in text:
            text = _BRACE_COMMA_RE.sub("", text)
        text = _mark_variables(text)
        if "&" in text or "~" in text:
            text = text.replace("&", " ").replace("~", " ")
    if "_" in text:
        text = _LATEX_SUB_RE.sub(_replace_latex_sub, text)
    if "^" in text:
        while True:
            text, count = _LATEX_SUP_RE.subn(r"**(\1)", text)
            if not count:
                break
    if "\\" in text:
        text = _LATEX_UNKNOWN_CMD_RE.sub(" unreadable_cmd ", text)
    if "{" in text:
        text = text.replace("{", "(")
    if "}" in text:
        text = text.replace("}", ")")
    if "[" in text:
        text = text.replace("[", "(")
    if "]" in text:
        text = text.replace("]", ")")
    return text


def markdown_to_plain(text: str) -> str:
    if "```" in text:
        text = _MD_FENCE_RE.sub("\n", text)
    if "$" not in text:
        text = _MD_LINK_RE.sub("] ", text).replace("**", "").replace("`", " ")
        return _MD_PIPE_RE.sub(" ; ", text) if "|" in text else text
    pieces = _MD_MATH_SPLIT_RE.split(text)
    plain = []
    for piece in pieces:
        if piece.startswith("$$"):
            plain.append(" ; " + latex_to_plain(piece[2:-2]) + " ; ")
        elif piece.startswith("$") and len(piece) > 1:
            plain.append(" " + latex_to_plain(piece[1:-1]) + " ")
        else:
            if "](" in piece:
                piece = _MD_LINK_RE.sub("] ", piece)
            piece = piece.replace("**", "").replace("`", " ")
            plain.append(_MD_PIPE_RE.sub(" ; ", piece) if "|" in piece else piece)
    return "".join(plain)


def _replace_super(match: re.Match[str]) -> str:
    return "**(" + match.group(1).translate(SUPERSCRIPTS) + ")"


def _replace_log_base(match: re.Match[str]) -> str:
    return "log" + (match.group(1) or match.group(2))


def normalise(text: str) -> str:
    non_ascii = not text.isascii()
    if non_ascii:
        for source, target in _THIN_SPACE_REPLACEMENTS:
            if source in text:
                text = text.replace(source, target)
    if "," in text:
        text = _NORM_THOUSANDS_RE.sub("", text)
    if "×" in text:
        text = _NORM_FOLD_END_RE.sub(" fold", text)
    if "×" in text or "*" in text:
        text = _NORM_FOLD_SIGN_RE.sub(" fold ", text)
        if "dB" in text:
            text = _NORM_FOLD_DB_RE.sub(" fold ", text)
    if "x" in text:
        text = _NORM_X_MUL_RE.sub(" * ", text)
    if "per cent" in text:
        text = text.replace("per cent", "percent")
    if "[" in text:
        text = text.replace("[", "(")
    if "]" in text:
        text = text.replace("]", ")")
    if "_" in text:
        text = _NORM_STRESS_LABEL_RE.sub(r"\1", text)  # the stress ratio in "N_f,R=-1 = …" is a label
        text = _NORM_SUB_COMMA_RE.sub(r"\1_", text)
    if "/" in text:
        text = _NORM_PER_DAYS_RE.sub("/", text)  # "kg/180 d" is a rate, not a division by 180
    if "^1/2" in text:
        text = _NORM_HALF_POW_RE.sub("^(1/2)", text)
    if "-" in text or "−" in text:
        text = _NORM_UNIT_NEG_EXP_RE.sub(r"\1**(-\2)", text)
    if non_ascii:
        for source, target in _SYMBOL_REPLACEMENTS:
            if source in text:
                text = text.replace(source, target)
        text = _NORM_SUPER_RE.sub(_replace_super, text)
    if "log" in text:
        text = _NORM_LOG_BASE_RE.sub(_replace_log_base, text)
        if non_ascii:
            text = _NORM_LOG10_SUB_RE.sub("log10", text)
            text = _NORM_LOG2_SUB_RE.sub("log2", text)
    if "-" in text:
        text = _NORM_NUM_HYPHEN_WORD_RE.sub(" ", text)
    return text.replace("^", "**") if "^" in text else text


def tokenise(text: str) -> list[Token]:
    tokens, spaced = [], True
    append = tokens.append
    for match in TOKEN.finditer(text):
        kind = match.lastgroup
        if kind == "space":
            if "\n\n" in match.group():
                append(Token("other", "\n", match.start(), True))
            spaced = True
            continue
        append(Token(kind, match.group(), match.start(), spaced))
        spaced = False
    return tokens


class Parser:
    """Recursive-descent parser. ``strict`` reads "100/2π" and "4/500 × 10^6" from left to right, as a calculator does;
    otherwise "2π" and "500 × 10^6" bind first, as most authors intend."""

    __slots__ = ("tokens", "position", "strict", "_length")

    def __init__(self, tokens: list[Token], position: int, strict: bool = False):
        self.tokens = tokens
        self.position = position
        self.strict = strict
        self._length = len(tokens)

    def peek(self, offset: int = 0) -> Token:
        index = self.position + offset
        return self.tokens[index] if index < self._length else _END_TOKEN

    def expression(self):
        node, unit = self.term()
        while self.peek().value in ("+", "-") and self.peek().kind == "op":
            mark = self.position
            operator = self.peek().value
            self.position += 1
            try:
                right, right_unit = self.term()
            except Unreadable:
                self.position = mark
                break
            if {unit, right_unit} == {"°", "rad"}:
                scale = Node("num", 180 / math.pi)
                node = Node("*", children=[node, scale]) if unit == "rad" else node
                right = Node("*", children=[right, scale]) if right_unit == "rad" else right
                unit = right_unit = "°"
            if unit != right_unit and (unit and right_unit or "/" in unit + right_unit):
                raise Unreadable("a sum mixes units")
            node, unit = Node(operator, children=[node, right]), unit or right_unit
        return node, unit

    def term(self):
        node, unit = self.factor()
        while True:
            token, mark = self.peek(), self.position
            if token.kind == "op" and token.value in "*/":
                self.position += 1
                try:
                    right, right_unit = self.factor()
                except Unreadable:
                    self.position = mark
                    break
                node = Node(token.value, children=[node, right])
                unit = f"{unit}{token.value}{right_unit}" if right_unit else unit
            elif not unit and ((token.value == "(" and not token.spaced) or token.kind == "const"
                               or (token.kind == "word" and (token.value in FUNCTIONS or token.value == "pi"))):
                try:
                    right, right_unit = self.power()
                except Unreadable:
                    self.position = mark
                    break
                node, unit = Node("*", children=[node, right]), right_unit
            else:
                break
        return node, unit

    def factor(self):
        if self.peek().kind == "op" and self.peek().value in "+-":
            sign = self.peek().value
            self.position += 1
            node, unit = self.factor()
            return (Node("neg", children=[node]) if sign == "-" else node), unit
        return self.power()

    def power(self):
        node, unit = self.atom()
        if self.peek().kind == "pow":
            self.position += 1
            exponent = self.exponent()
            if node.kind == "num" and node.value != 10:
                # In "28 × 831.1^(-0.55)" the exponent is a stated constant, not a rounded intermediate.
                for literal in exponent.literals():
                    literal.half = 0.0
            node = Node("**", children=[node, exponent])
            unit = unit or self.unit()
        return node, unit

    def exponent(self) -> Node:
        """An exponent carries no unit and must not swallow the unit that follows it."""
        token = self.peek()
        if token.kind == "op" and token.value in "+-":
            self.position += 1
            inner = self.exponent()
            return Node("neg", children=[inner]) if token.value == "-" else inner
        if token.value == "(":
            self.position += 1
            node, unit = self.expression()
            if unit or self.peek().value != ")":
                raise Unreadable("exponent")
            self.position += 1
            return node
        if token.kind == "num":
            self.position += 1
            return Node("num", float(token.value))
        raise Unreadable("exponent")

    def atom(self):
        token = self.peek()
        if token.kind == "num":
            self.position += 1
            raw = token.value
            exp_idx = raw.find("e")
            if exp_idx == -1:
                exp_idx = raw.find("E")
            if exp_idx != -1:
                digits = raw[:exp_idx]
                scale = float("1" + raw[exp_idx:])
            else:
                digits = raw
                scale = 1.0
            dot_idx = digits.find(".")
            if dot_idx != -1:
                half = 0.5 * 10 ** -(len(digits) - dot_idx - 1) * scale
            else:
                half = 0.5 * scale if float(digits) >= 100 and not digits.endswith("0") else 0.0
            if self.peek().value == "…" and not self.peek().spaced:
                self.position += 1
                half *= 2.0
            node = Node("num", float(raw), half=half)
            divisor = self.position > 1 and self.tokens[self.position - 2].value == "/"
            if divisor and not self.strict and self.peek().kind == "const" and not self.peek().spaced:
                self.position += 1
                node = Node("*", children=[node, Node("num", math.pi)])
            if (self.peek().value == "*" and self.peek(1).value == "10" and self.peek(2).kind == "pow"
                    and not (divisor and self.strict)):
                mark = self.position
                self.position += 3
                try:
                    power = value_and_allowance(self.exponent())
                    if power is None or power[0] != int(power[0]) or abs(power[0]) > 300:
                        raise Unreadable("power of ten")
                    node = Node("num", node.value * 10.0 ** power[0], half=node.half * 10.0 ** power[0])
                except Unreadable:
                    self.position = mark
            return node, "" if self.peek().kind == "pow" else self.unit()
        if token.kind == "const" or (token.kind == "word" and token.value == "pi"):
            self.position += 1
            return Node("num", math.pi), ""
        if token.value == "(":
            self.position += 1
            node, unit = self.expression()
            if self.peek().value != ")":
                raise Unreadable("unclosed group")
            self.position += 1
            return node, unit or ("" if self.peek().kind == "pow" else self.unit())
        if token.kind == "word" and token.value == "e" and self.peek(1).kind == "pow":
            self.position += 2
            return Node("call", math.exp, [self.exponent()]), ""
        if token.kind == "word" and token.value in FUNCTIONS:
            return self.call(token.value)
        raise Unreadable(token.value)

    def call(self, name: str):
        self.position += 1
        function, exponent = FUNCTIONS[name], None
        if self.peek().kind == "pow":
            self.position += 1
            exponent = self.exponent()
            value = value_and_allowance(exponent)
            if name in INVERSES and value and value[0] == -1:
                function, exponent, name = INVERSES[name], None, "inverse"
        argument, unit = self.atom()
        if name in FORWARD_TRIG and unit in ("°", "deg"):
            argument = Node("*", children=[argument, Node("num", math.pi / 180)])
        elif unit and unit != "rad" and name not in ("sqrt", "abs"):
            raise Unreadable("function of a dimensional quantity")
        # ``ambiguous`` marks a call whose reading is unstated: bare "log" or trigonometry without an angle unit.
        ambiguous = name == "log" or (name in FORWARD_TRIG and not unit)
        node = Node("call", function, [argument], ambiguous=ambiguous)
        if exponent is not None:
            node = Node("**", children=[node, exponent])
        written = ("sqrt " + unit if unit and name == "sqrt" else "") or self.unit()
        return node, written or ("rad" if function in INVERSE_TRIG else "")

    def unit_word(self, offset: int = 0) -> bool:
        token = self.peek(offset)
        return token.kind == "word" and token.value in UNITS and (token.spaced or len(token.value) > 1 or offset > 0)

    def unit_power(self) -> str:
        if self.peek().kind != "pow":
            return ""
        mark = self.position
        self.position += 1
        try:
            value = value_and_allowance(self.exponent())
        except Unreadable:
            value = None
        if value is None:
            self.position = mark
            return ""
        return f"^{value[0]:g}"

    def unit(self) -> str:
        """Consume a trailing unit such as ``mg``, ``W/(m*K)`` or ``s**(-1)``."""
        label = ""
        if self.peek().kind == "pct":
            label = self.peek().value
            self.position += 1
            if label == "°" and self.peek().value in ("C", "F"):
                label += self.peek().value
                self.position += 1
            label += self.unit_power()
        elif self.unit_word():
            label = self.peek().value
            self.position += 1
            label += self.unit_power()
        else:
            return ""
        while True:
            token = self.peek()
            if token.kind == "op" and token.value in "*/" and self.unit_word(1):
                label += token.value + self.peek(1).value
                self.position += 2
                label += self.unit_power()
            elif token.value == "/" and self.peek(1).value == "(" and self.unit_word(2):
                mark, depth = self.position, 0
                body = ""
                self.position += 1
                while self.peek().kind != "end":
                    current = self.peek()
                    if current.kind == "word" and current.value not in UNITS or current.kind in ("eq", "other"):
                        break
                    depth += {"(": 1, ")": -1}.get(current.value, 0)
                    body += current.value
                    self.position += 1
                    if depth == 0:
                        break
                if depth:
                    self.position = mark
                    return label
                label += "/" + body
            else:
                return label


def is_boundary(token: Token, side: str) -> bool:
    if token.kind in ("end", "eq"):
        return True
    if token.kind == "other":
        return token.value in BOUNDARY
    if token.kind == "op":
        return token.value == "(" if side == "left" else token.value == ")" or (token.value == "(" and token.spaced)
    if token.kind != "word" or token.value in FUNCTIONS or token.value == "pi":
        return False
    return token.value in CONNECTORS or (
        bool(NATURAL_WORD.fullmatch(token.value)) and token.value not in UNITS and token.value != "cis")


@dataclass(slots=True)
class Side:
    text: str
    unit: str
    node: Node


def _parse(tokens: list[Token], start: int, strict: bool = False):
    parser = Parser(tokens, start, strict)
    node, unit = parser.expression()
    return node, unit, parser.position


def _starts_expression(tokens: list[Token], begin: int) -> bool:
    """Reject "f(3) = …", "x - 1 = …" and a bare "row 2 = …", which name something instead of computing it."""
    token = tokens[begin]
    if not (token.kind in ("num", "const") or (token.kind == "op" and token.value in "(-")
            or (token.kind == "word" and (token.value in FUNCTIONS or token.value in ("e", "pi")))):
        return False
    if not begin:
        return True
    previous = tokens[begin - 1]
    if not is_boundary(previous, "left"):
        return False
    if previous.kind == "word" and previous.value not in CONNECTORS:
        if token.kind == "word" and not _VOWEL_RE.search(previous.value):
            return False  # "mgr sin(0.6)" is a product of symbols
        earlier = begin - 1
        while earlier >= 0 and tokens[earlier].kind == "word":
            earlier -= 1
        if earlier >= 0 and tokens[earlier].kind == "op" and tokens[earlier].value in "*/+-":
            return False  # "14.6 nM * free ligand 34.6 nM" started before the words
    return not (token.kind == "op" and previous.kind == "word") or (previous.value in CONNECTORS and token.spaced)


def _is_plain(node: Node) -> bool:
    return node.kind == "num" or (node.kind == "neg" and node.children[0].kind == "num")


def _source(text: str, tokens: list[Token], start: int, end: int) -> str:
    stop = tokens[end].start if end < len(tokens) else len(text)
    return _WS_RE.sub(" ", text[tokens[start].start:stop]).strip()


def _equations_from_tokens(text: str, tokens: list[Token]):
    total = len(tokens)
    for index, token in enumerate(tokens):
        if token.kind != "eq":
            continue
        try:
            node, unit, end = _parse(tokens, index + 1)
        except Unreadable:
            continue
        following = tokens[end] if end < total else _END_TOKEN
        if not is_boundary(following, "right"):
            continue
        if following.value == "(" and end + 1 < total and not unit and (
            tokens[end + 1].kind in ("num", "const") or tokens[end + 1].value in FUNCTIONS
        ):
            continue  # "1.40 (1.600)" may be a product or a remark
        right = Side(_source(text, tokens, index + 1, end), unit, node)
        start = index - 1
        while start >= 0 and index - start < 90 and tokens[start].kind != "eq" and tokens[start].value not in (";", "\n"):
            start -= 1
        for begin in range(max(start, 0), index):
            if not _starts_expression(tokens, begin):
                continue
            try:
                node, unit, end = _parse(tokens, begin)
            except Unreadable:
                continue
            if end == index:
                written = _source(text, tokens, begin, index)
                if (_is_plain(node) and not (begin and tokens[begin - 1].kind == "eq")) or _VARIANCE_E2_RE.fullmatch(written):
                    break  # a lone number is a label, and a lone "e²" is a variance component
                lefts = [Side(written, unit, node)]
                try:
                    node, unit, end = _parse(tokens, begin, strict=True)
                    if end == index:
                        lefts.append(Side(written, unit, node))
                except Unreadable:
                    pass
                yield lefts, right, token.value == "≈"
                break


def equations(text: str, tokens: list[Token] | None = None):
    """Yield (lefts, right, approximate) for every equation whose two sides are both plain numbers."""
    if "=" not in text and "≈" not in text:
        return
    if tokens is not None:
        yield from _equations_from_tokens(text, tokens)
        return
    if "\n\n" in text:
        for paragraph in text.split("\n\n"):
            if "=" in paragraph or "≈" in paragraph:
                yield from _equations_from_tokens(paragraph, tokenise(paragraph))
        return
    yield from _equations_from_tokens(text, tokenise(text))


def numbers(text: str, tokens: list[Token] | None = None):
    """Yield every value a reader could take from the text, including spelled-out small integers."""
    if tokens is None:
        tokens = tokenise(text)
    for index, token in enumerate(tokens):
        if token.kind == "word":
            value = NUMBER_WORDS.get(token.value.lower())
            if value is not None:
                yield float(value), 0.0, ""
        if token.kind not in ("num", "const") and token.value not in ("(", "-", "e", "pi") and token.value not in FUNCTIONS:
            continue
        try:
            node, unit, _ = _parse(tokens, index)
        except Unreadable:
            continue
        readings = READINGS if node.has_ambiguous() else READINGS[:1]
        for reading in readings:
            result = value_and_allowance(node, *reading)
            if result:
                yield result[0], result[1], unit


def convertible(left: float, right: float, units: str, relative: float) -> bool:
    """True when two values differ only by a power of ten or by a conversion that the written units call for."""
    if left * right <= 0:
        return False
    factors = {1.0}
    if units.strip():
        for pattern, family in CONVERSIONS:
            if pattern.search(units):
                factors.update(family)
        if DEGREE.search(units):
            factors.update((180 / math.pi, 60, 3600))
    for ratio in (left / right, right / left):
        for factor in factors:
            exponent = math.log10(ratio / factor)
            if abs(10 ** (exponent - round(exponent)) - 1) <= relative + 2e-4 and (factor != 1 or round(exponent) != 0):
                return True
    return False


def disagreement(lefts: list[Side], right: Side, approximate: bool) -> tuple[float | None, float] | None:
    """Return ``(relative_gap, matched_left_value)`` for the closest fair reading, or None when one agrees."""
    best: tuple[tuple[int, float], float | None, float] | None = None
    for left in lefts:
        result = _disagreement(left, right, approximate)
        if result is None:
            return None
        if best is None or result[0] < best[0]:
            best = result
    return (best[1], best[2]) if best is not None else None


def _disagreement(
    left: Side, right: Side, approximate: bool
) -> tuple[tuple[int, float], float | None, float] | None:
    """Return ``(rank_key, relative_gap, left_value)`` when display rounding and unit conversion cannot explain it."""
    best: tuple[tuple[int, float], float | None, float] | None = None
    whole_floor = 0.0
    if _is_plain(right.node):
        whole = _WHOLE_INT_RE.match(right.text)
        if whole:
            digits = whole.group(1)
            zeros = min(len(digits) - len(digits.rstrip("0")), max(len(digits) - 2, 0))
            whole_floor = 0.51 * 10 ** zeros
    readings = READINGS if (left.node.has_ambiguous() or right.node.has_ambiguous()) else READINGS[:1]
    for reading in readings:
        first, second = value_and_allowance(left.node, *reading), value_and_allowance(right.node, *reading)
        if first is None or second is None:
            return None
        gap, shown = abs(first[0] - second[0]), max(second[1], whole_floor)
        if approximate:
            shown = max(shown, 0.03 * abs(second[0]))
        # Correct rounding of every displayed number cannot move the two sides further apart than this.
        if gap <= (first[1] + shown) + 1e-9 * max(1.0, abs(first[0])):
            return None
        if left.unit != right.unit:
            relative_allow = 2 * min(
                first[1] / max(abs(first[0]), 1e-300) + shown / max(abs(second[0]), 1e-300),
                0.15,
            )
            units = f"{left.unit} {right.unit}"
            if _TIME_FACTORS & {literal.value for side in (left, right) for literal in side.node.literals()}:
                units += " h"  # an explicit time conversion is under way
            if convertible(first[0], second[0], units, relative_allow):
                return None
            if {"K", "°C"} == {left.unit, right.unit} and abs(gap - 273.15) <= 2 * (first[1] + shown) + 0.16:
                return None
            if right.unit.startswith("dB") and first[0] > 0 and any(
                abs(factor * math.log10(first[0]) - second[0]) <= 2 * shown + 0.05 for factor in (10, 20, -10, -20)
            ):
                return None
            if _SYMBOL_UNIT_RE.fullmatch(left.unit):
                return None  # "sqrt(6) L = 54 cm" and "(1/4) mg = 12 N" use the letters as symbols
        if second[0] == 0:
            relative: float | None = None
        else:
            ratio = gap / abs(second[0])
            relative = ratio if math.isfinite(ratio) else None
        rank_key = (0, relative) if relative is not None else (1, gap)
        if best is None or rank_key < best[0]:
            best = (rank_key, relative, first[0])
    return best


def shares(text: str):
    """Yield the fraction meant by "six of eight" or "18 out of 20"."""
    for match in SHARE.finditer(text.lower()):
        top, bottom = (NUMBER_WORDS.get(word, int(word) if word.isdigit() else None) for word in match.groups())
        if top is not None and bottom:
            yield top / bottom


def key_reached(
    solution: str,
    answer: float,
    tolerance: float,
    key_unit: str = "",
    tokens: list[Token] | None = None,
) -> bool:
    for value, allowance, unit in numbers(solution, tokens=tokens):
        margin = max(tolerance, 1e-9 * max(1.0, abs(answer))) * 1.0001 + allowance
        if abs(value - answer) <= margin or (
                value and answer and convertible(value, answer, f"{unit} {key_unit}", min(margin / abs(answer), 0.02))):
            return True
    return any(abs(value - answer) <= max(tolerance, 5e-4 * abs(answer)) for value in shares(solution))


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _is_numeric_value(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _effective_tolerance(spec: dict, answer: float) -> float:
    return float(spec.get("tolerance") or 0.0) + float(spec.get("relative_tolerance") or 0.0) * abs(answer)


def _resolve_course_manifest(courses: Path, course_id: str) -> Path | None:
    if (
        not isinstance(course_id, str)
        or not course_id
        or course_id in {".", ".."}
        or any(ch in course_id for ch in ("/", "\\", "\x00"))
    ):
        return None
    try:
        courses_root = courses.resolve()
        course_dir = (courses_root / course_id).resolve()
        if course_dir.parent != courses_root or course_dir.name != course_id:
            return None
        manifest = course_dir / "course.json"
        return manifest if manifest.is_file() else None
    except (OSError, ValueError):
        return None


def _course_manifests(courses: Path, course_id: str | None = None) -> list[Path]:
    if course_id is not None:
        manifest = _resolve_course_manifest(courses, course_id)
        return [manifest] if manifest is not None else []
    return sorted(courses.glob("*/course.json"))


def _resolve_question_banks(base: Path, manifest: dict) -> list[Path]:
    """Resolve question banks once from course.json plus question-banks/*.json without duplicates."""
    base_resolved = base.resolve()
    seen: set[Path] = set()
    banks: list[Path] = []

    def add_path(candidate: Path) -> None:
        try:
            if not candidate.is_file():
                return
            resolved = candidate.resolve()
        except (OSError, ValueError):
            return
        if not resolved.is_relative_to(base_resolved) or resolved in seen:
            return
        seen.add(resolved)
        banks.append(candidate)

    practice_ref = manifest.get("practice_question_bank", "question-banks/practice.json")
    if isinstance(practice_ref, str) and practice_ref:
        add_path(base / practice_ref)
    for assessment in manifest.get("assessments") or []:
        if isinstance(assessment, dict) and assessment.get("question_ids") and isinstance(assessment.get("path"), str):
            add_path(base / assessment["path"])
    qbank_dir = base / "question-banks"
    if qbank_dir.is_dir():
        for bank in sorted(qbank_dir.glob("*.json")):
            add_path(bank)
    return banks


def _iter_course_documents(courses: Path = COURSES, course_id: str | None = None):
    for manifest_path in _course_manifests(courses, course_id):
        base, course = manifest_path.parent, manifest_path.parent.name
        manifest = load(manifest_path)
        bank_documents = [load(bank) for bank in _resolve_question_banks(base, manifest)]
        yield course, base, manifest, bank_documents


_EQ_CANDIDATES = ("=", "≈", "≃", "\\approx", "\\simeq", "\\cong")


def _maybe_normalise(text: str) -> str:
    return normalise(text) if ("=" in text or "≈" in text or "≃" in text) else ""


def _markdown_eq_paragraphs_to_plain(raw: str) -> str:
    if "```" in raw:
        raw = _MD_FENCE_RE.sub("\n", raw)
    if not any(token in raw for token in _EQ_CANDIDATES):
        return ""
    if "\n\n" not in raw:
        return _maybe_normalise(markdown_to_plain(raw))
    # Keep multi-paragraph $$...$$ blocks intact when splitting on blank lines.
    chunks: list[str] = []
    pending: list[str] = []
    open_display = False
    for part in raw.split("\n\n"):
        if open_display:
            pending.append(part)
            if part.count("$$") % 2 == 1:
                chunks.append("\n\n".join(pending))
                pending.clear()
                open_display = False
        elif part.count("$$") % 2 == 1:
            pending.append(part)
            open_display = True
        else:
            chunks.append(part)
    if pending:
        chunks.append("\n\n".join(pending))
    out: list[str] = []
    for chunk in chunks:
        if not any(token in chunk for token in _EQ_CANDIDATES):
            continue
        plain = markdown_to_plain(chunk)
        if "\n\n" in plain:
            for sub in plain.split("\n\n"):
                if "=" in sub or "≈" in sub or "≃" in sub:
                    out.append(normalise(sub))
        elif "=" in plain or "≈" in plain or "≃" in plain:
            out.append(normalise(plain))
    return "\n\n".join(out)


def _course_learner_texts(course: str, base: Path, manifest: dict, bank_documents: list, *, skip_eq_free: bool = False):
    norm_optional = _maybe_normalise if skip_eq_free else normalise
    for document in bank_documents:
        if not isinstance(document, dict):
            continue
        for question in document.get("questions", []):
            versions = [("", question)]
            versions += [(f"[{item['id']}]", item) for item in (question.get("randomization") or {}).get("variants") or []]
            for tag, version in versions:
                feedback, spec = version.get("feedback") or {}, version.get("solution_spec") or {}
                raw_answer = spec.get("answer")
                numeric = question.get("type") == "numeric" and _is_numeric_value(raw_answer)
                where = f"{question['id']}{tag}"
                sol_raw = feedback.get("solution") or ""
                if numeric:
                    answer = float(raw_answer)
                    effective_tol = _effective_tolerance(spec, answer)
                    key_unit = spec.get("unit") or ""
                    yield course, f"{where} solution", normalise(sol_raw), raw_answer, effective_tol, key_unit
                else:
                    yield course, f"{where} solution", norm_optional(sol_raw), None, 0.0, ""
                yield course, f"{where} hint", norm_optional(feedback.get("hint") or ""), None, 0.0, ""
        for card in document.get("cards", []):
            for side in ("front", "back", "prompt", "answer", "explanation"):
                if isinstance(card.get(side), str):
                    yield course, f"card {card.get('id')} {side}", norm_optional(card[side]), None, 0.0, ""
    for objective in manifest.get("lesson_objectives", []):
        if isinstance(objective.get("worked_example"), str):
            yield course, f"objective {objective.get('id')}", norm_optional(objective["worked_example"]), None, 0.0, ""
    for folder in ("modules", "assignments", "labs"):
        folder_path = base / folder
        if not folder_path.is_dir():
            continue
        for page in sorted(folder_path.glob("*.md")):
            raw = page.read_text(encoding="utf-8")
            plain = _markdown_eq_paragraphs_to_plain(raw) if skip_eq_free else normalise(markdown_to_plain(raw))
            yield course, f"{folder}/{page.name}", plain, None, 0.0, ""


def learner_texts(courses: Path = COURSES, course_id: str | None = None):
    """Yield (course, location, text, answer, effective_tolerance, key_unit); answer is None except for numeric items."""
    for course, base, manifest, bank_documents in _iter_course_documents(courses, course_id):
        yield from _course_learner_texts(course, base, manifest, bank_documents)


def _round_sig(value: float, digits: int) -> float:
    if value == 0:
        return 0.0
    return round(value, -int(math.floor(math.log10(abs(value)))) + digits - 1)


def _audit_course_question_specs(course: str, bank_documents: list, totals: Counter | None = None) -> list[dict]:
    findings = []
    for document in bank_documents:
        if not isinstance(document, dict):
            continue
        for question in document.get("questions", []):
            versions = [("", question)]
            versions += [(f"[{item['id']}]", item) for item in (question.get("randomization") or {}).get("variants") or []]
            for tag, version in versions:
                where = f"{question['id']}{tag}"
                feedback = version.get("feedback") or {}
                hint = (feedback.get("hint") or "").strip()
                solution = (feedback.get("solution") or "").strip()
                if hint:
                    if totals is not None:
                        totals["hints_checked"] += 1
                    if hint.endswith(".") and solution.startswith(hint) and len(solution) > len(hint) and solution[len(hint)].isdigit():
                        findings.append({
                            "kind": "hint",
                            "course": course,
                            "location": f"{where} hint",
                            "detail": f"hint appears truncated at a decimal point: {hint[-40:]!r}",
                            "evaluates_to": None,
                            "relative_gap": None,
                        })
                spec = version.get("solution_spec") or {}
                prompt = version.get("prompt") or question.get("prompt") or ""
                rf_map = {
                    f["id"]: f.get("prompt", "")
                    for f in (version.get("response_fields") or question.get("response_fields") or [])
                }
                specs = [("", spec)] if question.get("type") == "numeric" else [
                    (f["id"], f) for f in (spec.get("field_specs") or []) if f.get("type") == "numeric"
                ]
                for fid, item in specs:
                    answer = item.get("answer")
                    if not _is_numeric_value(answer):
                        continue
                    if totals is not None:
                        totals["tolerances_checked"] += 1
                    if answer == 0:
                        continue
                    answer_f = float(answer)
                    tol = _effective_tolerance(item, answer_f)
                    loc = f"{where}{'.' + fid if fid else ''}"
                    if not answer_f.is_integer() and not item.get("significant_figures"):
                        full_prompt = f"{prompt} {rf_map.get(fid, '')}"
                        if not PRECISION_WORDING.search(full_prompt):
                            r4 = _round_sig(answer_f, 4)
                            if abs(r4 - answer_f) > tol * (1.0 + 1e-9) + 1e-15:
                                findings.append({
                                    "kind": "tolerance",
                                    "course": course,
                                    "location": loc,
                                    "detail": f"key {answer} ± {tol} rejects 4-sig-fig rounding {r4} without stated precision",
                                    "evaluates_to": r4,
                                    "relative_gap": None,
                                })
    return findings


def audit_question_specs(courses: Path = COURSES, course_id: str | None = None) -> list[dict]:
    """Check numeric tolerances (4-sig-fig acceptance unless precision is stated) and truncated hints."""
    findings = []
    for course, _base, _manifest, bank_documents in _iter_course_documents(courses, course_id):
        findings.extend(_audit_course_question_specs(course, bank_documents))
    return findings


def _audit_course_manifest(manifest_path: Path) -> tuple[list[dict], Counter]:
    base, course = manifest_path.parent, manifest_path.parent.name
    manifest = load(manifest_path)
    bank_documents = [load(bank) for bank in _resolve_question_banks(base, manifest)]
    findings = []
    totals = Counter({
        "courses": 1,
        "texts": 0,
        "equations": 0,
        "numeric_keys": 0,
        "hints_checked": 0,
        "tolerances_checked": 0,
    })
    for _course, location, text, answer, tolerance, key_unit in _course_learner_texts(
        course, base, manifest, bank_documents, skip_eq_free=True
    ):
        totals["texts"] += 1
        tokens = tokenise(text) if answer is not None else None
        for lefts, right, approximate in equations(text, tokens=tokens):
            totals["equations"] += 1
            mismatch = disagreement(lefts, right, approximate)
            if mismatch is not None:
                gap, evaluated = mismatch
                left = lefts[0]
                rounded_eval = float(f"{evaluated:.6g}")
                if not math.isfinite(rounded_eval):
                    rounded_eval = evaluated
                if gap is None:
                    rounded_gap = None
                else:
                    rounded_gap = float(f"{gap:.3g}")
                    if not math.isfinite(rounded_gap):
                        rounded_gap = None
                findings.append({
                    "kind": "equation",
                    "course": course,
                    "location": location,
                    "detail": f"{left.text} {'≈' if approximate else '='} {right.text}",
                    "evaluates_to": rounded_eval,
                    "relative_gap": rounded_gap,
                })
        if answer is not None:
            totals["numeric_keys"] += 1
            if not key_reached(text, float(answer), float(tolerance), key_unit, tokens=tokens):
                findings.append({
                    "kind": "key",
                    "course": course,
                    "location": location,
                    "detail": f"stored key {answer} ± {tolerance} is not reached by the worked solution",
                    "evaluates_to": None,
                    "relative_gap": None,
                })
    findings.extend(_audit_course_question_specs(course, bank_documents, totals=totals))
    return findings, totals


def _default_workers() -> int:
    if hasattr(os, "sched_getaffinity"):
        try:
            detected = len(os.sched_getaffinity(0))
        except OSError:
            detected = os.cpu_count() or 1
    else:
        detected = os.cpu_count() or 1
    limit = min(detected, 16)
    if os.name == "nt":
        limit = min(limit, 60)
    return max(1, limit)


def _is_importable_in_worker(module_name: str) -> bool:
    if module_name == "__main__":
        return True
    try:
        if importlib.util.find_spec(module_name) is None:
            return False
    except (ImportError, ValueError):
        return False
    search_path = None
    parts = module_name.split(".")
    for idx in range(len(parts)):
        fullname = ".".join(parts[: idx + 1])
        spec = importlib.machinery.PathFinder.find_spec(fullname, search_path)
        if spec is None:
            return False
        search_path = spec.submodule_search_locations
    return True


def _effective_start_method() -> str:
    method = multiprocessing.get_start_method(allow_none=True)
    if method is not None:
        return method
    methods = multiprocessing.get_all_start_methods()
    return methods[0] if methods else "spawn"


def _can_use_process_pool() -> bool:
    if os.name == "nt" or _effective_start_method() != "fork":
        return _is_importable_in_worker(__name__)
    return True


def audit(courses: Path = COURSES, course_id: str | None = None, workers: int | None = None):
    findings = []
    totals = Counter({
        "courses": 0,
        "texts": 0,
        "equations": 0,
        "numeric_keys": 0,
        "hints_checked": 0,
        "tolerances_checked": 0,
    })
    manifests = _course_manifests(courses, course_id)
    max_workers = _default_workers() if workers is None else workers
    if os.name == "nt":
        max_workers = min(max_workers, 60)
    if len(manifests) > 4 and max_workers > 1 and _can_use_process_pool():
        try:
            with ProcessPoolExecutor(max_workers=min(max_workers, len(manifests))) as pool:
                results = list(pool.map(_audit_course_manifest, manifests))
        except (
            BrokenExecutor,
            OSError,
            AttributeError,
            ModuleNotFoundError,
            ValueError,
            EOFError,
            pickle.PicklingError,
        ):
            results = [_audit_course_manifest(path) for path in manifests]
    else:
        results = [_audit_course_manifest(path) for path in manifests]
    for course_findings, course_totals in results:
        findings.extend(course_findings)
        totals.update(course_totals)
    return findings, totals


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 on unexplained findings, spec violations (hint/tolerance), or stale exceptions",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print totals, recorded/stale exceptions, and findings as JSON",
    )
    parser.add_argument("--course", help="limit the audit and findings to one course id")
    options = parser.parse_args(argv)
    if options.course is not None:
        if _resolve_course_manifest(COURSES, options.course) is None:
            print(
                f"error: unknown or invalid course id {options.course!r} "
                f"(expected a single course directory name under {COURSES} containing course.json)",
                file=sys.stderr,
            )
            return 2
    findings, totals = audit(COURSES, course_id=options.course)
    all_recorded = (
        {(item["course"], item["location"], item["detail"]) for item in load(EXCEPTIONS)["exceptions"]}
        if EXCEPTIONS.is_file()
        else set()
    )
    recorded = (
        {entry for entry in all_recorded if entry[0] == options.course}
        if options.course is not None
        else all_recorded
    )
    seen = {
        (item["course"], item["location"], item["detail"])
        for item in findings
        if item["kind"] in PROSE_EXCEPTION_KINDS
    }
    fresh = [
        item
        for item in findings
        if not (
            item["kind"] in PROSE_EXCEPTION_KINDS
            and (item["course"], item["location"], item["detail"]) in recorded
        )
    ]
    stale = sorted(recorded - seen)
    matched_exceptions = len(recorded & seen)
    if options.json:
        print(
            json.dumps(
                {
                    "totals": dict(totals),
                    "recorded_exceptions": matched_exceptions,
                    "stale_exceptions": [
                        {"course": course, "location": location, "detail": detail}
                        for course, location, detail in stale
                    ],
                    "findings": fresh,
                },
                ensure_ascii=False,
                allow_nan=False,
                indent=1,
            )
        )
    else:
        for item in fresh:
            if item["kind"] == "equation":
                rel = item["relative_gap"]
                if rel is None:
                    note = f" (left side is {item['evaluates_to']})"
                elif rel >= 1000:
                    note = f" (left side is {item['evaluates_to']}, off by {rel:.2e}x)"
                else:
                    note = f" (left side is {item['evaluates_to']}, off by {rel:.2%})"
            else:
                note = ""
            print(f"{item['kind']}: {item['course']} | {item['location']} | {item['detail']}{note}")
        print(
            f"Checked {totals['courses']} course(s), {totals['equations']} equations, "
            f"{totals['numeric_keys']} numeric keys, {totals['hints_checked']} hints, and "
            f"{totals['tolerances_checked']} tolerances in {totals['texts']} texts: "
            f"{len(fresh)} unexplained finding(s), {matched_exceptions} recorded exception(s), "
            f"{len(stale)} stale exception(s)."
        )
        for course, location, detail in stale:
            print(f"stale exception: {course} | {location} | {detail}", file=sys.stderr)
    return 1 if options.check and (fresh or stale) else 0


if __name__ == "__main__":
    raise SystemExit(main())
