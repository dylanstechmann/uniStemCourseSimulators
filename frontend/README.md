# uniStemCourseSimulators frontend

React and TypeScript render public course metadata and Markdown returned by
the FastAPI API. Course packages and private answer specifications are never
imported into the frontend. Raw HTML in Markdown is disabled; unsafe URL
schemes are rejected by the Markdown renderer. Learner notes render as text.

The production image uses nginx (`frontend/nginx.conf`) and proxies `/api/` to `api:8000`. Its build
context is this directory only. For BREACH mitigation, both `frontend/nginx.conf`
and `deploy/Caddyfile` restrict HTTP compression (`gzip`/`zstd`) to static assets
and the exact 5-route unauthenticated public `GET`/`HEAD` JSON allowlist
(`/api/v1/courses`, `/api/v1/curriculum`, `/api/v1/sources`,
`/api/v1/bench/protocols`, and `/api/v1/courses/<slug>` matching
`^/api/v1/courses/[^/]+$`), with `gzip off;` on fallback `location /api/`. Never
enable `gzip`, `zstd`, or `br` on authenticated `/api/*` responses (including
`/api/v1/reviews` and `/api/v1/learning/summary`),
`/api/v1/auth/*` (session/CSRF tokens), or `/api/v1/courses/*/lessons/*`
(`variant_token`). In production, `deploy/Caddyfile` strips `Accept-Encoding`
upstream (`header_up -Accept-Encoding`) so Caddy performs single-pass compression
on `@compressible_public`, while nginx serves missing hashed `/assets/*` chunks
with `404` instead of SPA `index.html`. The historical local reader is not included
in the image. The link to `http://localhost:4173/` is a separate local tool;
its browser scores are explicitly unverified and do not feed this gradebook.

## Developer commands

Use the repository's Compose development service for `npm ci`, `npm run lint`,
`npm run test`, `npm run build`, and `npm run test:e2e`. The parent README
documents the complete application's one-command Compose startup.

For a standalone Vite development server, `npm run dev` binds port 5173.
`API_PROXY_TARGET` selects its API proxy destination (default `http://api:8000`).
The API must allow the actual browser Origin. Production uses the same-origin
nginx proxy and does not need browser API credentials in environment variables.

Playwright expects a running complete application at `E2E_BASE_URL`
(default `http://localhost:8080`). Install the Chromium browser and its system
dependencies in the test container using `npx playwright install --with-deps
chromium` before running end-to-end tests. Do not use the frontend's nginx
runtime container to run tests. Pin the Playwright container/browser version
to the version in `package-lock.json` if using a prebuilt test image.
`PLAYWRIGHT_WORKERS` defaults to `1` locally so runs stay safely within the
default `compose.yaml` mutation rate limits (`RATE_LIMIT=120` ordinary writes
and `AUTH_RATE_LIMIT=30` authentication writes per rolling minute), and defaults
to `2` in CI (`CI=true`, where the disposable test stack raises those limits).
Developers can opt into `PLAYWRIGHT_WORKERS=2` locally when running against a
Compose stack configured with raised `COURSELAB_RATE_LIMIT` and
`COURSELAB_AUTH_RATE_LIMIT`.

## Current behavior and limits

The app uses lazy route splitting wrapped in keyed `ChunkErrorBoundary`
instances around lazy `<Suspense>` routes and `CourseWorkspace` sub-tabs
(`MyLearningView`, `AccountPanel`, `DailyReviewHub`, `StudyTools`,
`BenchPractice`, `CourseWorkspace`, `NotebookView`, `InstructorReview`, plus six
lazy `CourseWorkspace` sub-views: `AssessmentPlanView`, `CaseStudio`,
`GradebookView`, `GradedAssessment`, `PracticeAssessmentView`, and
`ReviewQueueView`, cutting the `CourseWorkspace` request waterfall from `7 -> 2`
on overview and `7 -> 4` on lessons), modularized `DegreeTrackExplorer` extracted
from `CourseCatalog.tsx`, and unified client export helpers
(`downloadFile.ts`, `flashcardExport.ts`). It supports guest/account sessions,
version-pinned enrollment, safe KaTeX-capable lesson reading across all 116
partial packages, 28 Goal-Driven Degree Tracks, 11 curriculum pathways, 91 Study
Tools (across 4 UI categories split into 9 internal lazy chunks—`foundationalMathPhysicsTools`,
`foundationalChemAnalyticalTools`, `regenerativeBioTools`,
`regenerativeDeliveryTissueTools`, `autonomousRoboticsTools`,
`autonomousComputingTools`, `facilitiesCoreTools`,
`facilitiesNuclearReactorTools`, and `facilitiesRadiationEnergyTools`—so every
lazy tool chunk stays `< 54 kB` raw, with client-side `"Pin baseline"`
comparison curve overlay and side-by-side output delta table), and 53 Bench
Practice simulations across 15 lazy WCAG 2.1 SC 1.4.11 SVG chunks, including
`wave21FrontierLabsViews.tsx`, `wave22ProteinEditingViews.tsx`, and
`wave22CellTherapyViews.tsx`.

Implemented learner and instructor workflows include:
- **`Assessment`:** single-choice, multiple-select, numeric (with a non-leaky
  lexical significant-figure counter and unit enforcement driven by
  `PublicQuestion.unit_required` and `PublicResponseField.unit_required`),
  bounded symbolic (with clickable variable
  chips from leak-free `PublicQuestion.symbolic_variables` and post-interaction
  syntax pre-check), structured analytic-rubric, data-interpretation, fixed-axis
  graph (with non-blocking inline axis-bounds validation), and bounded CSV
  numeric-table formative submissions, plus versioned graded-assignment
  submissions where configured, layered feedback, and learner appeal requests.
- **`CourseWorkspace`:** `"Degree tracks containing this course"` badges,
  `"Unlocks next"` downstream navigation, live prerequisite readiness chips, and
  cycle-safe transitive prerequisite path disclosure (`computePrerequisiteClosure`
  in `curriculumGraph.ts`).
- **`CaseStudio`:** self-assessed case prompts and saved private drafts with
  Markdown copy/download export across all 116 packages.
- **`DailyReviewHub` (`#/review`) and per-course `ReviewQueueView`:** spaced
  retrieval scheduling via `GET /api/v1/reviews` (server-scoped repeatable
  `?course_id=` degree-track and course filters plus `?limit=` batch cap) and
  `/api/v1/reviews/{course_id}`, plus Anki-compatible TSV and JSON flashcard
  export (`flashcardExport.ts`, with spreadsheet-formula sanitization and
  non-credentialing limitations metadata). `DailyReviewHub` (also reachable via
  `Daily review` in `QuickJumpDialog`) enables Focus Mode by default (toggleable
  to the full list view) with focus restoration and `Space` reveal / `1`–`4` rate
  shortcuts; per-course `ReviewQueueView` offers opt-in Focus Mode with `Space`
  reveal and `1`–`4` rate shortcuts.
- **`MyLearningView`:** powered by enriched `GET /api/v1/learning/summary`,
  showing `"Start daily review"`, `"X / Y lessons marked read"` progress,
  `"X / Y practice items attempted"`, `"X / Y objectives (provisional practice
  indicator)"` (`provisional_mastered_objectives` / `total_objectives`),
  `"Continue reading"` links, degree-track progress cards, and bookmarks.
- **`InstructorReview`:** operator-provisioned appeal review queue with
  separate immutable score-adjustment recording for formative and graded work.
- **`NotebookView` and `AccountPanel`:** cross-course literal case-insensitive
  note search and Markdown export, learner-data JSON export, typed-confirmation
  account deletion, CSP-safe Dark Mode, larger-text/high-contrast controls, and
  repo-wide WCAG live-region accessibility markup.
Session cookies are HttpOnly. Mutations use the API-issued CSRF token;
authentication and account ownership are enforced by the backend.

A read mark is a learner self-report. A correct practice result does not assess
reasoning, mastery, transfer, or course completion. All 116 live catalog
packages remain formative-only (`0` shipped graded assignments), so the current
gradebook aggregates practice evidence and does not display a weighted semester
course grade. Timed exams, late-penalty policies, objective mastery models,
isolated code execution, and LLM feedback remain out of scope / future
milestones. Content maturity and omissions remain visible.

Vitest exercises the Markdown boundary, keyboard-focusable code blocks,
numerical value/unit/sig-fig validation, symbolic variable chips and syntax
pre-checks, graph bounds validation, Daily Review Hub, Anki TSV/JSON flashcard
exports, Focus Mode shortcuts, transitive prerequisite closure, Study Tools
baseline comparison overlays, disabled non-enrolled submission,
result-versus-reasoning feedback, maturity labels/filtering, live-region
accessibility, and CSRF request behavior.
Playwright exercises real saved enrollment/submission/feedback/notes/progress/
Daily Review Hub workflows, guest-to-account preservation, export/deletion,
public DTO answer exclusion, working package-local lesson links, and axe WCAG
checks on the catalog, all Cell Biology lesson routes, and semester-packet
practice routes (each per-course loop samples only its first and last practice
check — for example, programming lessons 16–26 — while the standalone project
tests scan after submission). Automated accessibility
checks supplement manual review.
