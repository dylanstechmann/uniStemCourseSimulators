# Static GitHub Pages Demo Mode

`uniStemCourseSimulators` is a personal hobby and learning project developed with substantial assistance from AI coding tools. In addition to the full local FastAPI + PostgreSQL stack (`docker compose up --build`), the React reader supports a zero-backend **Static GitHub Pages Demo** build (`VITE_STATIC_DEMO=1`).

- **Live URL (after GitHub Pages is enabled via Settings -> Pages -> GitHub Actions):** <https://dylanstechmann.github.io/uniStemCourseSimulators/>

## How It Works

1. **Build-time lazy chunk export (`scripts/export_static_demo.py`):**
   - Pure Python standard-library exporter (no backend dependencies required).
   - Generates deterministic JSON chunks under `frontend/public/demo-data/` (gitignored so multi-megabyte generated data is never committed to git; built fresh in `.github/workflows/pages.yml`):
     - `catalog.json`: compact initial payload with course summaries, curriculum graph, pathways, and degree tracks (~660 KB uncompressed, ~110 KB gzipped) instead of loading the entire `content/` directory upfront.
     - `sources.json`: source comparator registry.
     - `courses/<slug>.json`: lazy per-course bundles loaded on demand when a learner opens a course, lesson, practice set, or review queue.
     - `bench/protocols.json` and `bench/protocols/<id>.json`: compact bench index and lazy per-protocol bundles (with authentic initial equipment panels exported from the pure-stdlib bench models).
     - `resources/<course_id>/*.csv`: explicit CSV learner resources linked from course readings.
     - `manifest.json`: deterministic SHA-256 content manifest verified by `--check`.

2. **Client-side static demo adapter (`frontend/src/staticDemo/`):**
   - Activated strictly when `VITE_STATIC_DEMO=1` at Vite build time; normal builds (`npm run build`) leave `frontend/src/api.ts` behavior 100% unchanged and tree-shake static demo code out of production bundles.
   - Persists browser-local demo state (`enrollments`, `progress`, `notes`, `bookmarks`, `attempts`, `caseDrafts`, and SM-2 spaced-retrieval `cardSchedules`) in `localStorage` under `unistem:static-demo:v1`.
   - Includes a deterministic client-side formative practice grader across all 8 question formats (`single_choice`, `multiple_select`, `numeric`, `symbolic`, `data_interpretation`, `structured`, `graph`, `file_upload`).
   - Runs all 83 interactive Study Tools (`studyTools` + `studyToolCurves` + KaTeX equations), all 47 lazy SVG `BenchSchematic` views, and faithful client-side interactive simulations for the three visual bench labs (`PipetteBench3D`, `AsepticBench3D`, and `HemocytometerField`), plus interactive parameter-validated protocol rehearsal for the remaining 44 bench labs.

3. **Boundaries & Differences from the Local FastAPI Backend:**
   - All demo records live only in the visitor's browser (`localStorage`); use **Account and data -> Export learner data** for a personal JSON backup.
   - Multi-device accounts, PostgreSQL-backed course-package version archives, instructor appeal workflows, and full hidden-fault physics models for all 47 bench protocols remain available via the local FastAPI + PostgreSQL installation (`docker compose up --build`).
   - Like the full repository, the static demo is formative self-study material only and confers no academic credit, certification, or laboratory authorization.

## Local Build & Subpath Preview

Generate the static demo data, verify determinism, and build with the GitHub Pages base path:

```sh
python3 scripts/export_static_demo.py
python3 scripts/export_static_demo.py --check
cd frontend
VITE_STATIC_DEMO=1 VITE_BASE_PATH=/uniStemCourseSimulators/ npm run build
```

Preview locally mounted at `/uniStemCourseSimulators/` (matching GitHub Pages subpath routing):

```sh
cd frontend
VITE_BASE_PATH=/uniStemCourseSimulators/ npx vite preview --host 127.0.0.1 --port 4173
```

Then open <http://127.0.0.1:4173/uniStemCourseSimulators/>.
