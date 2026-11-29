# Frontier versus established

**Date:** 2026-11-27
**Scope:** Learner-facing RC charging and discharging correction on the `finish-cell-culture-practice` branch.

## Established for this correction

- Independent arithmetic using `R = 100 kΩ`, `C = 10 μF`, and `t = 0.693147 s` gives `τ = RC = 1.000000 s`, `100 exp(−t/τ) = 50.000009028%` initial voltage remaining, and `100 exp(−2t/τ) = 25.000009028%` initial energy remaining.
- Tool ID `rc` retains the `#/tools/rc` route. The passing unit/component suite covers the discharge arithmetic and accessible labels. The passing Chromium suite exercised the direct route, `aria-current`, discharge labels of 50% initial voltage and 25% initial energy, automated accessibility checks, and the 390 × 844 horizontal-overflow assertion.

## Current local validation

- `npm run test` from `frontend/` passed: **22 test files, 137 tests, 0 failed/skipped**. The existing Three CommonJS deprecation warning remained.
- `npm run build` from `frontend/` passed, including TypeScript and the Vite production build (**902 modules transformed**). Vite retained its advisory that some chunks exceed 500 kB after minification.
- `npm run lint` from `frontend/` passed, including ESLint and Prettier.
- The final full command, run from `frontend/`, was `PLAYWRIGHT_BROWSERS_PATH=/workspace/uniStemCourseSimulators/frontend/node_modules/.cache/ms-playwright E2E_BASE_URL=http://127.0.0.1:5173 npm run test:e2e`. It completed in **11.6 minutes: 65 passed, 2 skipped, 0 failed (67 total)**. No assertion was skipped or weakened to obtain this result.

### Browser runtime and services

- Repository Playwright **1.63.0** reused its existing cache through the supported `PLAYWRIGHT_BROWSERS_PATH` environment variable; no config change, package installation, `PW_CORE`, or `CHROME` override was needed. The selected executable was `/workspace/uniStemCourseSimulators/frontend/node_modules/.cache/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell`, resolving to `/home/vscode/.cache/ms-playwright/chromium_headless_shell-1247/chrome-headless-shell-linux64/chrome-headless-shell`. Its reported version was **Google Chrome for Testing 155.0.8059.12**.
- The backend was the existing local Python environment running Uvicorn on `127.0.0.1:8000`, with a disposable SQLite database at `/tmp/kilo/unistem-e2e-20261127.db` migrated through Alembic **0012**. Its health endpoint returned `status: ok`, with the programming runner and LLM feedback disabled.
- The final frontend was the production `frontend/dist` build served on `127.0.0.1:5173` by a temporary loopback Node static/API-proxy server implementing the committed `frontend/nginx.conf` API proxy, SPA fallback, and explicit 404 rules for content, legacy, source, backend, and dotfile paths. This is a **host-only service substitute, not hosted Compose validation**; PostgreSQL, nginx, and Docker were not run.
- Before that final run, the full suite against the standalone Vite development server produced **64 passed, 1 failed, 2 skipped in 13.9 minutes**. The sole failure was environmental: Vite returned its SPA HTML with status 200 for the protected paths where the production nginx configuration requires 404. No product/test defect was indicated. With unchanged tests and the production-routing substitute, the focused security test plus both study-tool tests passed **3/3 in 8.9 seconds**, followed by the full 65-pass result above.
- The two skips are the existing `protected-graded.spec.ts` tests, which require the separate protected QA fixture enabled by `E2E_PROTECTED_FIXTURE=1`. They were not converted into passes.

## Frontier / open

- Run the hosted CI workflow and the real Compose/PostgreSQL/nginx stack, including the separately provisioned protected-graded QA fixture when required. These local native results do not replace hosted CI, Compose validation, or explicit owner approval before merge.
- Firefox, WebKit, physical-device, manual accessibility, and owner visual review remain unrun; the passing axe assertions are automated checks, not a complete accessibility audit.
- Obtain qualified instructional and scientific review of the corrected explanation and worked example.
- University equivalence remains unestablished and would require separate institutional evaluation.
- Accreditation remains unestablished and is not claimed by this repository or correction.

## Verification result (2026-11-27, agent-run, local native environment)

On branch `finish-cell-culture-practice` at base commit `3bd051a`, the previously prepared unit/component corrections remained intact. Resolving the browser runtime and service-routing environment required no product source or test changes. The final unit, build, lint, focused browser, and full Chromium results above are current local software evidence only. Existing `implementation_plan.md`, `.local/`, source changes, and branch history were preserved; no commit, merge, push, installation, external network operation, or sibling-repository edit occurred.

## Verification addendum (2026-11-28, agent-run local closeout)

Three stale version cells in `COURSE_PLAN_COMPLETION.md` were updated to match Bioreactors 0.7.0, Genetics 0.10.0 and Robotics 0.7.0. The index check went from 30 passed and 3 failed to 33 passed. The earlier root run had 14 passing groups and no terminal result for group 2; the isolated validator file also timed out on the mounted checkout (exit 124). Bounded retries in a temporary Linux copy passed all 101 validator cases. The standalone validator passed with 0 errors and 0 explicit limitation/depth warnings. Reconciling the retained grouped and per-file results with the fresh retries gives 4,874 root pytest passes and 1 protected-data skip, not a single uninterrupted run.

No hosted CI, real Compose/PostgreSQL/nginx, protected-fixture run, manual or visual accessibility review, or qualified instructional/scientific review was performed in closeout. Course maturity and grading status are unchanged. No staging or publication was performed.

## Update when evidence changes

Update this record when new evidence changes a claim or closes a validation gap. Move an item from frontier/open to established only with current, directly relevant evidence; retain skipped checks and review limits until then.
