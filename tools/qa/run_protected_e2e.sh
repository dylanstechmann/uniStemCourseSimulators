#!/usr/bin/env bash
# Browser QA of protected graded assignments without Docker: builds the throwaway QA fixture,
# migrates a SQLite database, starts the API and the Vite dev server, runs
# frontend/e2e/protected-graded.spec.ts in Chromium and stops both servers.
#
#   tools/qa/run_protected_e2e.sh [WORK_DIR]
#
# Needs a Python environment with backend/requirements.txt (PYTHON=...), frontend dependencies
# installed with npm ci (FRONTEND_DIR=..., default frontend/) and Playwright's Chromium
# (npx playwright install chromium). Everything the run writes goes to WORK_DIR, never the repo.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
WORK="${1:-$(mktemp -d)}"
PY="${PYTHON:-python3}"
FRONTEND="${FRONTEND_DIR:-$REPO/frontend}"
API_PORT="${API_PORT:-8000}"
WEB_PORT="${WEB_PORT:-5173}"
mkdir -p "$WORK"
WORK="$(cd "$WORK" && pwd)"

"$PY" -B "$REPO/tools/qa/build_protected_fixture.py" "$WORK/fixture" > "$WORK/fixture.json"
rm -f "$WORK/qa.db"
export DATABASE_URL="sqlite:///$WORK/qa.db"
export CONTENT_ROOT="$WORK/fixture/content"
export PRIVATE_ASSESSMENTS_ROOT="$WORK/fixture/private"
export COOKIE_SECURE=false
export ALLOWED_ORIGINS="http://127.0.0.1:$WEB_PORT,http://localhost:$WEB_PORT"
(cd "$REPO/backend" && "$PY" -B -m alembic upgrade head > "$WORK/migrate.log" 2>&1)

(cd "$REPO/backend" && exec "$PY" -B -m uvicorn courselab.main:app --host 127.0.0.1 --port "$API_PORT" --no-access-log) \
  > "$WORK/api.log" 2>&1 &
API_PID=$!
(cd "$FRONTEND" && API_PROXY_TARGET="http://127.0.0.1:$API_PORT" \
  exec node_modules/.bin/vite --host 127.0.0.1 --port "$WEB_PORT" --strictPort) > "$WORK/web.log" 2>&1 &
WEB_PID=$!
trap 'kill "$API_PID" "$WEB_PID" 2>/dev/null || true' EXIT

dump_logs() {
  echo "--- API log ($WORK/api.log) ---" >&2
  if [ -f "$WORK/api.log" ]; then
    tail -n 60 "$WORK/api.log" | sed -E 's/([?&]q=)[^&[:space:]"'"'"']*/\1[REDACTED]/g' >&2 || true
  fi
  echo "--- Web log ($WORK/web.log) ---" >&2
  if [ -f "$WORK/web.log" ]; then
    tail -n 60 "$WORK/web.log" | sed -E 's/([?&]q=)[^&[:space:]"'"'"']*/\1[REDACTED]/g' >&2 || true
  fi
}

ready=0
for _ in $(seq 1 60); do
  if ! kill -0 "$API_PID" 2>/dev/null; then
    echo "ERROR: API server (pid $API_PID) exited before becoming ready." >&2
    dump_logs
    exit 1
  fi
  if ! kill -0 "$WEB_PID" 2>/dev/null; then
    echo "ERROR: Vite dev server (pid $WEB_PID) exited before becoming ready." >&2
    dump_logs
    exit 1
  fi
  if curl -fs --connect-timeout 2 --max-time 3 "http://127.0.0.1:$WEB_PORT/api/v1/health" > /dev/null 2>&1; then
    ready=1
    break
  fi
  sleep 1
done
if [ "$ready" -ne 1 ]; then
  echo "ERROR: Timed out waiting for http://127.0.0.1:$WEB_PORT/api/v1/health after 60s." >&2
  dump_logs
  exit 1
fi
cd "$FRONTEND"
E2E_BASE_URL="http://127.0.0.1:$WEB_PORT" E2E_PROTECTED_FIXTURE=1 \
  node_modules/.bin/playwright test e2e/protected-graded.spec.ts --reporter=list
