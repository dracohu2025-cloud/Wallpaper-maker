# AIGC X/Twitter Creative Copilot Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a local-first, single-user creative copilot that turns a brief into structured concepts, compiles prompts, generates image batches through a provider contract, preserves experiment lineage, supports human curation, and exports reproducible artwork bundles.

**Architecture:** A React/Vite local UI talks to a loopback-only FastAPI monolith. FastAPI coordinates immutable creative revisions, a SQLite-backed job state machine, managed local image storage, one real OpenAI GPT Image 2 provider, and deterministic fake providers for tests. External model details stay behind `ConceptProvider` and `ImageProvider` contracts.

**Tech Stack:** Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, SQLite, OpenAI Python SDK, Pillow, pytest; React, TypeScript, Vite, React Router, Vitest, Testing Library, Playwright.

**Design spec:** `docs/superpowers/specs/2026-07-11-aigc-x-creative-copilot-design.md`

**Repository policy:** Git branch/commit steps are intentionally omitted. The repository `AGENTS.md` requires explicit confirmation before Git operations and says not to plan or execute them unless requested.

---

## 1. Locked file structure

```text
.
├── .env.example
├── .gitignore
├── Makefile
├── README.md
├── backend/
│   ├── pyproject.toml
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   └── versions/0001_initial.py
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI lifecycle, loopback/CORS configuration
│   │   ├── config.py                  # Environment-derived settings and managed paths
│   │   ├── db.py                      # SQLAlchemy engine/session/transaction helper
│   │   ├── api/
│   │   │   ├── schemas.py             # Public request/response schemas only
│   │   │   ├── dependencies.py        # DB and application-service dependencies
│   │   │   └── router.py              # Thin HTTP endpoints and SSE job events
│   │   ├── domain/
│   │   │   ├── ideas.py               # Idea genes, immutable revisions, divergence rules
│   │   │   ├── prompts.py             # CompiledPrompt and provider-neutral request
│   │   │   └── jobs.py                # Job/batch enums and legal transitions
│   │   ├── models.py                  # SQLAlchemy persistence models
│   │   ├── repositories.py            # Focused repository methods; no provider calls
│   │   ├── application/
│   │   │   └── experiment_service.py  # Thin transaction/workflow orchestrator
│   │   ├── providers/
│   │   │   ├── registry.py            # Provider lookup/configuration only
│   │   │   ├── concepts/
│   │   │   │   ├── base.py            # ConceptProvider protocol
│   │   │   │   ├── fake.py            # Deterministic test provider
│   │   │   │   └── openai.py          # Structured-output OpenAI provider
│   │   │   └── images/
│   │   │       ├── base.py            # Completed/Pending/Failed contract
│   │   │       ├── fake.py            # Deterministic PNG provider
│   │   │       └── openai.py          # GPT Image 2 Image API adapter
│   │   ├── services/
│   │   │   ├── creative_engine.py      # Provider-neutral concept generation/mutation
│   │   │   ├── prompt_compiler.py      # IdeaRevision -> provider request
│   │   │   ├── asset_service.py        # Managed files, hash, image validation
│   │   │   ├── quality_checks.py       # Blocking technical checks/advisory labels
│   │   │   ├── job_runner.py           # Executes persisted jobs only
│   │   │   └── export_service.py       # Stable bundle + manifest
│   │   └── worker.py                   # In-process polling loop and recovery entrypoint
│   └── tests/
│       ├── conftest.py
│       ├── factories.py
│       ├── unit/
│       ├── contract/
│       ├── integration/
│       └── e2e/
└── frontend/
    ├── package.json
    ├── eslint.config.js
    ├── vite.config.ts
    ├── tsconfig.json
    ├── playwright.config.ts
    ├── index.html
    └── src/
        ├── main.tsx
        ├── app.tsx                     # Router and app shell
        ├── test/setup.ts               # Vitest jest-dom setup
        ├── api/client.ts               # Typed fetch/SSE boundary
        ├── api/types.ts
        ├── styles.css
        ├── features/experiments/
        │   ├── NewExperimentPage.tsx
        │   └── NewExperimentPage.test.tsx
        ├── features/inspirations/
        │   ├── InspirationLibrary.tsx
        │   └── InspirationLibrary.test.tsx
        ├── features/ideas/
        │   ├── ConceptBoard.tsx
        │   └── ConceptBoard.test.tsx
        ├── features/generation/
        │   ├── BatchPlanner.tsx
        │   ├── GenerationCanvas.tsx
        │   └── GenerationCanvas.test.tsx
        └── features/exports/
            ├── ExportPanel.tsx
            └── ExportPanel.test.tsx
```

Keep these boundaries fixed during MVP implementation. New files require a concrete responsibility not covered above.

### Binding TDD execution rule

Every behavior named in a test matrix below is a separate 2-5 minute red/green cycle:

1. add exactly one failing test;
2. run that test by exact node ID and confirm the stated failure;
3. implement only enough production code for that test;
4. rerun the same node ID and confirm PASS;
5. run the task-local test file before moving to the next behavior.

Do not write all tests in a task first or implement a whole subsystem in one pass. The task-level verification command is the final aggregation check.

Fixture ownership is explicit:

| Task | `tests/conftest.py` additions | `tests/factories.py` additions |
|---|---|---|
| 2 | `engine`, `session_factory` | `valid_png_bytes` |
| 3 | `settings`, `asset_service`, `quality_checks` | image variants |
| 4 | `repo`, `project`, `experiment` | `idea_payload`, `changed_payload` |
| 6 | `fake_image_provider` | `image_request`, `portrait_idea_revision` |
| 8 | `registry`, `runner`, `worker` | `persisted_job` |
| 9 | none; OpenAI mock is local to its test module | `image_response`, `valid_png_base64` |
| 10 | `app`, `client`, manual `worker` override | API payload factories |
| 14 | `export_service`, `curated_experiment` | curated asset graph |

Each task listing that consumes these fixtures implicitly modifies the two shared test-support files according to this table.

## 2. Verification commands

Run from the repository root unless the task says otherwise:

```bash
make backend-test        # all Python tests
make frontend-test       # Vitest
make e2e                 # fake-provider browser path
make lint                # ruff + TypeScript/ESLint
make check               # backend-test + frontend-test + lint
```

Real OpenAI smoke tests are opt-in and must never run in the default suite:

```bash
OPENAI_SMOKE=1 uv run --directory backend pytest tests/contract/test_openai_image_provider_smoke.py -v
```

---

### Task 1: Scaffold the local monolith

**Files:**
- Create: `.gitignore`
- Create: `.env.example`
- Create: `Makefile`
- Create: `README.md`
- Create: `backend/pyproject.toml`
- Create: `backend/app/__init__.py`
- Create: `backend/app/config.py`
- Create: `backend/app/main.py`
- Create: `backend/tests/test_health.py`
- Create: `frontend/package.json`
- Create: `frontend/eslint.config.js`
- Create: `frontend/vite.config.ts`
- Create: `frontend/tsconfig.json`
- Create: `frontend/index.html`
- Create: `frontend/src/main.tsx`
- Create: `frontend/src/app.tsx`
- Create: `frontend/src/test/setup.ts`

- [ ] **Step 1: Confirm dependency installation**

Before running either command below, stop and obtain the repository's required dangerous-operation confirmation because package management changes are explicitly confirmation-gated:

```bash
cd backend && uv sync --all-groups
npm --prefix frontend install
npx --prefix frontend playwright install chromium
```

Create the dependency manifests before asking for that confirmation:

```toml
# backend/pyproject.toml
[project]
name = "wallpaper-maker-backend"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
  "alembic>=1.15,<2", "fastapi>=0.115,<1", "httpx>=0.28,<1",
  "openai>=1.93,<3", "pillow>=11,<13", "pydantic>=2.11,<3",
  "pydantic-settings>=2.9,<3", "python-multipart>=0.0.20,<1",
  "sqlalchemy>=2.0.40,<3", "uvicorn>=0.34,<1",
]

[dependency-groups]
dev = ["pytest>=8.3,<9", "pytest-asyncio>=0.26,<1", "ruff>=0.11,<1"]

[tool.pytest.ini_options]
pythonpath = ["."]
testpaths = ["tests"]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
```

```json
{
  "name": "wallpaper-maker-frontend",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite --host 127.0.0.1",
    "build": "tsc -b && vite build",
    "test": "vitest",
    "lint": "eslint .",
    "typecheck": "tsc -b --pretty false",
    "e2e": "playwright test"
  },
  "dependencies": {
    "@tanstack/react-query": "^5.80.0",
    "react": "^19.1.0",
    "react-dom": "^19.1.0",
    "react-router-dom": "^7.6.0"
  },
  "devDependencies": {
    "@eslint/js": "^9.28.0", "@playwright/test": "^1.52.0",
    "@testing-library/jest-dom": "^6.6.0", "@testing-library/react": "^16.3.0",
    "@testing-library/user-event": "^14.6.0", "@types/node": "^22.15.0",
    "@types/react": "^19.1.0", "@types/react-dom": "^19.1.0",
    "@vitejs/plugin-react": "^4.5.0", "eslint": "^9.28.0",
    "eslint-plugin-react-hooks": "^5.2.0", "eslint-plugin-react-refresh": "^0.4.20",
    "globals": "^16.2.0", "jsdom": "^26.1.0", "typescript": "^5.8.0",
    "typescript-eslint": "^8.33.0", "vite": "^6.3.0", "vitest": "^3.2.0"
  }
}
```

The JSON above is the complete `frontend/package.json`. Create `frontend/eslint.config.js` with the official flat presets for JavaScript, TypeScript, React Hooks, and React Refresh; ignore `dist/` and `playwright-report/`. Create `frontend/src/test/setup.ts` containing `import "@testing-library/jest-dom/vitest";`. Configure Vitest in `vite.config.ts` with `environment: "jsdom"` and `setupFiles: "./src/test/setup.ts"`.

```dotenv
# .env.example
DATA_ROOT=../.data
DATABASE_URL=sqlite:///../.data/wallpaper_maker.db
FRONTEND_ORIGIN=http://localhost:5173
PROVIDER_MODE=fake
WORKER_MODE=background
OPENAI_API_KEY=
OPENAI_CONCEPT_MODEL=gpt-5.4-mini
OPENAI_IMAGE_MODEL=gpt-image-2
```

```gitignore
.env
.data/
.e2e-data/
.venv/
__pycache__/
.pytest_cache/
.ruff_cache/
node_modules/
dist/
playwright-report/
test-results/
.superpowers/
```

```makefile
.PHONY: install backend-test frontend-test lint check e2e
install:
	cd backend && uv sync --all-groups
	npm --prefix frontend install
backend-test:
	cd backend && uv run pytest
frontend-test:
	npm --prefix frontend run test -- --run
lint:
	cd backend && uv run ruff check app tests
	npm --prefix frontend run lint
	npm --prefix frontend run typecheck
check: backend-test frontend-test lint
e2e:
	npm --prefix frontend run e2e
```

- [ ] **Step 2: Write the failing backend health test**

```python
# backend/tests/test_health.py
from fastapi.testclient import TestClient
from app.main import create_app


def test_health_is_loopback_app() -> None:
    client = TestClient(create_app())
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

- [ ] **Step 3: Run the test to verify it fails**

Run: `uv run --directory backend pytest tests/test_health.py -v`  
Expected: FAIL because `app.main` or `create_app` does not exist.

- [ ] **Step 4: Create the minimal FastAPI application**

```python
# backend/app/config.py
from pathlib import Path
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")
    data_root: Path = Path("../.data")
    database_url: str = "sqlite:///../.data/wallpaper_maker.db"
    frontend_origin: str = "http://localhost:5173"
    provider_mode: Literal["fake", "openai"] = "fake"
    worker_mode: Literal["background", "manual"] = "background"
    openai_api_key: str | None = None
    openai_concept_model: str = "gpt-5.4-mini"
    openai_image_model: str = "gpt-image-2"
```

```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    app = FastAPI(title="Wallpaper Maker")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.frontend_origin],
        allow_credentials=False,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=["Content-Type"],
    )

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
```

The README start command must bind explicitly to loopback:

```bash
uv run --directory backend uvicorn app.main:app --host 127.0.0.1 --port 8000
```

- [ ] **Step 5: Create the minimal React shell**

```tsx
// frontend/src/app.tsx
export function App() {
  return (
    <main>
      <h1>Creative Copilot</h1>
      <p>Turn a brief into a traceable image experiment.</p>
    </main>
  );
}
```

- [ ] **Step 6: Run scaffold verification**

Run: `uv run --directory backend pytest tests/test_health.py -v`  
Expected: PASS, 1 test.

Run: `npm --prefix frontend run build`  
Expected: exit 0 and a Vite production build.

---

### Task 2: Add SQLite schema and transaction boundaries

**Files:**
- Create: `backend/app/db.py`
- Create: `backend/app/models.py`
- Create: `backend/alembic.ini`
- Create: `backend/alembic/env.py`
- Create: `backend/alembic/versions/0001_initial.py`
- Create: `backend/tests/conftest.py`
- Create: `backend/tests/factories.py`
- Create: `backend/tests/integration/test_schema.py`

- [ ] **Step 1: Write the failing schema test**

```python
# backend/tests/integration/test_schema.py
from sqlalchemy import inspect


def test_initial_schema_contains_recovery_and_lineage_tables(engine) -> None:
    tables = set(inspect(engine).get_table_names())
    assert {
        "projects", "experiments", "inspirations", "genes", "concept_runs",
        "ideas", "idea_revisions", "prompt_revisions",
        "generation_batches", "generation_jobs", "job_attempts",
        "job_inputs", "job_events", "assets", "evaluations",
        "caption_drafts", "exports",
    } <= tables
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `uv run --directory backend pytest tests/integration/test_schema.py -v`  
Expected: FAIL because the engine/metadata does not exist.

- [ ] **Step 3: Implement DB setup and models**

Use SQLAlchemy declarative models. Required constraints:

```python
UniqueConstraint("request_key", name="uq_generation_jobs_request_key")
UniqueConstraint("job_id", "attempt_no", name="uq_job_attempt_no")
UniqueConstraint("idea_id", "revision_no", name="uq_idea_revision_no")
```

Use explicit foreign keys:

```text
idea_revisions.previous_revision_id -> idea_revisions.id
idea_revisions.branch_parent_revision_id -> idea_revisions.id
idea_revisions.branch_parent_asset_id -> assets.id
prompt_revisions.idea_revision_id -> idea_revisions.id
generation_jobs.idea_revision_id -> idea_revisions.id
generation_jobs.prompt_id -> prompt_revisions.id
job_inputs.job_id -> generation_jobs.id
assets.job_id -> generation_jobs.id
job_events.batch_id -> generation_batches.id
job_events.job_id -> generation_jobs.id
caption_drafts.experiment_id -> experiments.id
```

Required MVP columns omitted from the abbreviated design table but needed by the workflow:

```text
genes(category, name, payload, source)
ideas.curation_state = neutral | favorite | rejected
projects.archived_at, experiments.archived_at = nullable soft-delete timestamps
generation_batches.budget_confirmed
generation_batches.provider_disclosure_confirmed
job_events.id = SQLite autoincrement event cursor
caption_drafts(text, selected, created_at, updated_at)
```

`backend/app/db.py` must expose:

```python
def create_engine_from_settings(settings: Settings) -> Engine: ...
def session_factory(engine: Engine) -> sessionmaker[Session]: ...
@contextmanager
def transaction(factory: sessionmaker[Session]) -> Iterator[Session]: ...
```

Create the shared fixtures so later tests do not invent setup:

```python
# backend/tests/conftest.py
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base


@pytest.fixture
def engine(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def session_factory(engine):
    return sessionmaker(bind=engine, expire_on_commit=False)
```

`backend/tests/factories.py` starts with `valid_png_bytes()` implemented using an in-memory Pillow image. Tasks 4 and 8 extend this same file with `idea_payload()` and `persisted_job()` factories; tests import them explicitly rather than relying on undeclared fixtures.

- [ ] **Step 4: Generate and inspect the initial migration**

Run:

```bash
tmp_db="$(mktemp -d)/migration.db"
DATABASE_URL="sqlite:///$tmp_db" uv run --directory backend alembic upgrade head
DATABASE_URL="sqlite:///$tmp_db" uv run --directory backend alembic downgrade base
DATABASE_URL="sqlite:///$tmp_db" uv run --directory backend alembic upgrade head
```

Expected: upgrade, downgrade, and re-upgrade all exit 0 and create all 17 tables in the isolated database.

- [ ] **Step 5: Run integration tests**

Run: `uv run --directory backend pytest tests/integration/test_schema.py -v`  
Expected: PASS.

---

### Task 3: Implement managed asset storage and blocking validation

**Files:**
- Create: `backend/app/services/asset_service.py`
- Create: `backend/app/services/quality_checks.py`
- Create: `backend/tests/unit/test_asset_service.py`
- Create: `backend/tests/unit/test_quality_checks.py`

- [ ] **Step 1: Write failing traversal and corruption tests**

```python
from tests.factories import valid_png_bytes


def test_import_copies_file_into_managed_root(asset_service, tmp_path):
    source = tmp_path / "source.png"
    source.write_bytes(valid_png_bytes())
    imported = asset_service.import_reference(source)
    assert imported.path.is_relative_to(asset_service.reference_root)
    assert imported.sha256
    assert imported.path.read_bytes() == source.read_bytes()


def test_rejects_corrupt_image(quality_checks, tmp_path):
    path = tmp_path / "fake.png"
    path.write_bytes(b"not an image")
    result = quality_checks.blocking_validate(path)
    assert result.ok is False
    assert result.code == "unreadable_image"


def test_advisories_do_not_block_valid_asset(quality_checks, tmp_path):
    path = tmp_path / "transparent-square.png"
    path.write_bytes(valid_png_bytes(mode="RGBA", size=(512, 512)))
    result = quality_checks.inspect(path, expected_ratio=9 / 16, known_hashes={})
    assert result.blocking.ok is True
    assert {item.code for item in result.advisories} >= {
        "aspect_ratio_mismatch", "has_transparency"
    }


def test_near_duplicate_is_advisory_only(quality_checks, tmp_path):
    first = tmp_path / "first.png"
    second = tmp_path / "second.png"
    first.write_bytes(valid_png_bytes(color="red"))
    second.write_bytes(valid_png_bytes(color="red"))
    known = {quality_checks.perceptual_hash(first): "asset-1"}
    result = quality_checks.inspect(second, expected_ratio=1, known_hashes=known)
    assert result.blocking.ok is True
    assert any(item.code == "near_duplicate" for item in result.advisories)
```

- [ ] **Step 2: Verify tests fail**

Run: `uv run --directory backend pytest tests/unit/test_asset_service.py tests/unit/test_quality_checks.py -v`  
Expected: FAIL because services do not exist.

- [ ] **Step 3: Implement safe managed storage**

`AssetService` must:

- resolve all destinations beneath `data_root/assets`;
- reject paths escaping the root;
- copy imports rather than retaining mutable external paths;
- stream to a `.part` file, `fsync`, validate, then atomically rename;
- calculate SHA-256 during streaming;
- create thumbnails only after blocking validation passes.

Define the finalization boundary now, before JobRunner exists:

```python
def finalize_provider_output(
    self,
    *,
    temp_path: Path,
    mime_type: str,
    provider_metadata: dict[str, object],
    context: FinalizeContext,
) -> AssetRecord: ...
```

It consumes a provider temporary file exactly once, runs blocking validation, hashes and atomically moves it, persists machine advisories, inserts the asset, and deletes the temporary file on validation failure. `FinalizeContext` carries job ID, idea revision ID, prompt revision ID, expected ratio, and optional parent asset ID.

`QualityChecks.blocking_validate()` must use Pillow `Image.verify()`, enforce a configurable byte/pixel limit, and inspect actual content rather than trusting the extension. `inspect()` adds non-blocking aspect-ratio, transparency, and difference-hash duplicate advisories. Persist those advisories to `evaluations` with `source="machine"`; an advisory failure or timeout must not discard the asset.

- [ ] **Step 4: Run tests**

Run: `uv run --directory backend pytest tests/unit/test_asset_service.py tests/unit/test_quality_checks.py -v`  
Expected: PASS.

---

### Task 4: Implement immutable IdeaSpec revisions and divergence allocation

**Files:**
- Create: `backend/app/domain/ideas.py`
- Create: `backend/app/repositories.py`
- Modify: `backend/tests/factories.py`
- Create: `backend/tests/unit/test_ideas.py`
- Create: `backend/tests/integration/test_idea_revisions.py`

- [ ] **Step 1: Write failing domain tests**

```python
def test_default_divergence_allocation_is_4_5_3():
    policy = DivergencePolicy.default()
    assert policy.counts == {
        Divergence.CONSERVATIVE: 4,
        Divergence.ADJACENT: 5,
        Divergence.EXPLORATORY: 3,
    }


def test_edit_and_branch_use_different_lineage_edges(repo, experiment):
    original = repo.create_idea_revision(experiment.id, idea_payload())
    edited = repo.revise(original.id, changed_payload())
    branched = repo.branch(original.id, changed_payload())
    assert edited.idea_id == original.idea_id
    assert edited.previous_revision_id == original.id
    assert edited.branch_parent_revision_id is None
    assert branched.idea_id != original.idea_id
    assert branched.branch_parent_revision_id == original.id


def test_gene_library_and_curation_are_persisted(repo, experiment):
    gene = repo.create_gene(category="style", name="ukiyo-e", payload={"details": "aged paper"})
    revision = repo.create_idea_revision(experiment.id, idea_payload())
    repo.set_idea_curation(revision.idea_id, "favorite")
    assert repo.get_gene(gene.id).name == "ukiyo-e"
    assert repo.get_idea(revision.idea_id).curation_state == "favorite"
```

- [ ] **Step 2: Verify tests fail**

Run: `uv run --directory backend pytest tests/unit/test_ideas.py tests/integration/test_idea_revisions.py -v`  
Expected: FAIL.

- [ ] **Step 3: Implement typed genes and revisions**

Create Pydantic types for the six visual genes and four distribution mechanics. For MVP, gene payloads are typed name/details objects rather than a generic arbitrary dictionary:

```python
class GeneValue(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    details: str = Field(default="", max_length=1000)


class IdeaPayload(BaseModel):
    title: str
    intent: str
    audience: list[str]
    emotion: list[str]
    genes: VisualGenes
    distribution_mechanics: DistributionMechanics
    constraints: list[str] = []
```

Repository edit operations must insert new `idea_revisions`; no update method may modify `payload` on an existing revision. Implement explicit gene-library CRUD and `set_idea_curation(idea_id, neutral|favorite|rejected)`. “Copy” creates a new idea whose `branch_parent_revision_id` points to the copied revision.

- [ ] **Step 4: Run tests**

Run: `uv run --directory backend pytest tests/unit/test_ideas.py tests/integration/test_idea_revisions.py -v`  
Expected: PASS.

---

### Task 5: Add ConceptProvider and deterministic concept generation

**Files:**
- Create: `backend/app/providers/concepts/base.py`
- Create: `backend/app/providers/concepts/fake.py`
- Create: `backend/app/providers/concepts/openai.py`
- Create: `backend/app/services/creative_engine.py`
- Create: `backend/tests/contract/test_concept_provider_contract.py`
- Create: `backend/tests/unit/test_openai_concept_provider.py`
- Create: `backend/tests/integration/test_creative_engine.py`

- [ ] **Step 1: Write the provider contract test**

```python
@pytest.mark.parametrize("provider_factory", [FakeConceptProvider])
def test_provider_returns_exact_4_5_3_schema(provider_factory):
    result = provider_factory().generate(ConceptRequest(brief="Cities as ancient maps"))
    assert len(result.ideas) == 12
    assert Counter(item.divergence for item in result.ideas) == {
        Divergence.CONSERVATIVE: 4,
        Divergence.ADJACENT: 5,
        Divergence.EXPLORATORY: 3,
    }
```

- [ ] **Step 2: Verify it fails**

Run: `uv run --directory backend pytest tests/contract/test_concept_provider_contract.py -v`  
Expected: FAIL.

- [ ] **Step 3: Implement the protocol and fake provider**

```python
class ConceptProvider(Protocol):
    def generate(self, request: ConceptRequest) -> ConceptResult: ...
    def mutate(self, request: MutationRequest) -> ConceptResult: ...
```

The fake provider must be deterministic from `request.brief`; do not call network or randomness.

- [ ] **Step 4: Implement the OpenAI provider behind one method**

Use the OpenAI Responses API structured output with the configured text model. All SDK-specific code stays in this file. The method must:

1. request a Pydantic `IdeaBatch` schema;
2. time out using SDK configuration;
3. validate exactly 12 ideas with 4/5/3 distribution;
4. attempt one schema repair and one full retry;
5. return token/cost metadata when available;
6. redact API errors before persistence.

Mock the OpenAI client in unit tests. Test valid output, invalid JSON/schema, successful repair, exhausted retry, timeout, and moderation/refusal.

`CreativeEngine` owns workflow semantics above the provider:

```python
class CreativeEngine:
    def generate_initial(self, experiment_id: str) -> list[IdeaRevision]: ...
    def mutate(
        self,
        parent_revision_id: str,
        locked_gene_paths: set[str],
        mutation_policy: DivergencePolicy,
    ) -> list[IdeaRevision]: ...
    def branch_from_asset(
        self,
        asset_id: str,
        locked_gene_paths: set[str],
        mutation_policy: DivergencePolicy,
    ) -> list[IdeaRevision]: ...
```

The Task 5 integration test proves locked gene paths remain byte-for-byte equal, new ideas point to `branch_parent_revision_id`, an asset-derived branch sets `idea_revisions.branch_parent_asset_id`, and every provider call persists a `concept_runs` row with state/cost/error metadata. It does not reference batches or jobs yet. Task 10 verifies copying the source asset into `job_inputs`; Task 8 verifies the successful child asset receives `parent_asset_id`.

- [ ] **Step 5: Run concept tests**

Run: `uv run --directory backend pytest tests/contract/test_concept_provider_contract.py tests/unit/test_openai_concept_provider.py tests/integration/test_creative_engine.py -v`  
Expected: PASS.

---

### Task 6: Add PromptCompiler and ImageProvider contract

**Files:**
- Create: `backend/app/domain/prompts.py`
- Create: `backend/app/services/prompt_compiler.py`
- Create: `backend/app/providers/images/base.py`
- Create: `backend/app/providers/images/fake.py`
- Create: `backend/tests/unit/test_prompt_compiler.py`
- Create: `backend/tests/contract/test_image_provider_contract.py`

- [ ] **Step 1: Write failing compiler tests**

```python
def test_compiler_maps_portrait_spec_to_provider_capabilities():
    compiled = PromptCompiler().compile(
        idea_revision=portrait_idea_revision(),
        capabilities=ProviderCapabilities(
            sizes={"1024x1536"}, qualities={"low", "medium", "high"},
            supports_references=True, supports_cancel=False,
            supports_idempotency_key=False,
        ),
    )
    assert compiled.size == "1024x1536"
    assert "9:16" in compiled.prompt
    assert compiled.output_count == 1
```

- [ ] **Step 2: Define the complete result union**

```python
@dataclass(frozen=True)
class Completed:
    raw_result: object

@dataclass(frozen=True)
class Pending:
    provider_job_id: str
    poll_after_seconds: float

@dataclass(frozen=True)
class Failed:
    error_code: str
    safe_message: str
    retryable: bool
    acceptance: Literal["rejected", "accepted", "unknown"]

SubmitResult = Completed | Pending | Failed
PollResult = Pending | Completed | Failed

@dataclass(frozen=True)
class TemporaryOutput:
    path: Path
    mime_type: str
    provider_metadata: dict[str, object]

@dataclass(frozen=True)
class ProviderResult:
    output: TemporaryOutput
    usage: dict[str, int | float | str]

@dataclass(frozen=True)
class KnownEstimate:
    amount_usd: Decimal

@dataclass(frozen=True)
class UnknownEstimate:
    reason: str

class ImageProvider(Protocol):
    def capabilities(self) -> ProviderCapabilities: ...
    def estimate(self, request: ImageRequest) -> KnownEstimate | UnknownEstimate: ...
    def submit(self, request: ImageRequest, idempotency_key: str | None = None) -> SubmitResult: ...
    def poll(self, provider_job_id: str) -> PollResult: ...
    def cancel(self, provider_job_id: str) -> CancelResult: ...
    def normalize(self, raw_result: object) -> ProviderResult: ...
```

`ImageRequest.output_count` is fixed to one and includes `reference_inputs: tuple[ManagedInput, ...]`. The compiler must return a typed capability error when references, size, or quality cannot be represented; it may not silently discard references.

- [ ] **Step 3: Implement the deterministic FakeImageProvider**

Return a valid small PNG in the configured provider temporary directory whose color is derived from `request.request_key`. `normalize()` returns `ProviderResult(output=TemporaryOutput(...))`; the fake provider never writes to the final asset directory. Add modes for synchronous completion, pending-then-completed, retryable failure, rejected failure, and unknown acceptance. The contract test must call and assert all six protocol methods, cover `KnownEstimate` and `UnknownEstimate`, reject `output_count != 1`, verify reference-input propagation, verify unsupported cancellation, and call `normalize()` for both sync and polled results.

- [ ] **Step 4: Run contract tests**

Run: `uv run --directory backend pytest tests/unit/test_prompt_compiler.py tests/contract/test_image_provider_contract.py -v`  
Expected: PASS for every fake mode.

---

### Task 7: Implement batch planning and the persisted job state machine

**Files:**
- Create: `backend/app/domain/jobs.py`
- Create: `backend/tests/unit/test_job_state_machine.py`
- Create: `backend/tests/unit/test_batch_state.py`
- Create: `backend/tests/integration/test_job_persistence.py`

- [ ] **Step 1: Write exhaustive legal-transition tests**

```python
@pytest.mark.parametrize(
    ("source", "target"),
    [
        (JobState.QUEUED, JobState.SUBMITTING),
        (JobState.QUEUED, JobState.CANCELLED),
        (JobState.SUBMITTING, JobState.RUNNING),
        (JobState.SUBMITTING, JobState.SUCCEEDED),
        (JobState.SUBMITTING, JobState.RETRY_WAIT),
        (JobState.SUBMITTING, JobState.FAILED),
        (JobState.SUBMITTING, JobState.UNKNOWN),
        (JobState.RUNNING, JobState.SUCCEEDED),
        (JobState.RUNNING, JobState.RETRY_WAIT),
        (JobState.RUNNING, JobState.FAILED),
        (JobState.RUNNING, JobState.CANCELLED),
        (JobState.RETRY_WAIT, JobState.SUBMITTING),
        (JobState.RETRY_WAIT, JobState.CANCELLED),
        (JobState.FAILED, JobState.RETRY_WAIT),
        (JobState.UNKNOWN, JobState.RUNNING),
        (JobState.UNKNOWN, JobState.SUCCEEDED),
        (JobState.UNKNOWN, JobState.FAILED),
        (JobState.UNKNOWN, JobState.CANCELLED),
        (JobState.UNKNOWN, JobState.RETRY_WAIT),
    ],
)
def test_legal_transitions(source, target):
    assert can_transition(source, target)
```

Also test every unlisted pair is rejected. `SUBMITTING -> CANCELLED` is intentionally illegal: a cancellation request without known remote acceptance becomes `UNKNOWN`; with a provider ID it remains submitting/running until the provider confirms cancellation.

- [ ] **Step 2: Write complete batch aggregation tests**

Cover the ordered rules:

```text
unknown -> attention_required
any active -> running
all succeeded -> succeeded
succeeded + other terminal -> partial
all cancelled -> cancelled
no success + any failed -> failed
```

- [ ] **Step 3: Implement pure state functions**

Keep `can_transition()` and `derive_batch_state()` pure and exhaustive. Persistence code calls them before updates.

- [ ] **Step 4: Add idempotency constraints and tests**

Attempt to insert duplicate `request_key` and duplicate `(job_id, attempt_no)`; assert integrity errors and transaction rollback.

- [ ] **Step 5: Run state tests**

Run: `uv run --directory backend pytest tests/unit/test_job_state_machine.py tests/unit/test_batch_state.py tests/integration/test_job_persistence.py -v`  
Expected: PASS.

---

### Task 8: Implement JobRunner, retries, recovery, and cancellation

**Files:**
- Create: `backend/app/services/job_runner.py`
- Create: `backend/app/worker.py`
- Create: `backend/app/providers/registry.py`
- Modify: `backend/app/config.py`
- Modify: `backend/tests/factories.py`
- Create: `backend/tests/integration/test_job_runner.py`
- Create: `backend/tests/integration/test_job_recovery.py`

- [ ] **Step 1: Write the synchronous-success test**

Assert `queued -> submitting -> succeeded`, one attempt, one asset, and no polling. Spy on `AssetService.finalize_provider_output()` and assert it is called exactly once with the `TemporaryOutput` fields. For an asset-derived branch, assert `FinalizeContext.parent_asset_id` is copied to the new `assets.parent_asset_id`.

- [ ] **Step 2: Write retry and unknown-acceptance tests**

```python
def test_unknown_acceptance_is_never_automatically_resubmitted(runner, fake_provider):
    fake_provider.mode = "unknown_acceptance"
    job = persisted_job()
    runner.run_once(job.id)
    assert reload_job(job.id).state == JobState.UNKNOWN
    runner.recover()
    assert fake_provider.submit_calls == 1
```

Cover 429/timeout -> `retry_wait`, `Retry-After`, max attempts, and non-retryable rejection -> `failed`.

- [ ] **Step 3: Write the crash-window test**

Simulate provider acceptance followed by failure before `provider_job_id` persistence. On restart, assert `unknown` and no second submit.

- [ ] **Step 4: Write cancellation-race tests**

Cover queued local cancellation, confirmed remote cancellation, unsupported cancellation continuing to poll, completion winning a race, and submitting-without-provider-ID becoming unknown.

Add unknown-resolution tests for `provider_running`, `provider_succeeded`, `provider_failed`, `provider_cancelled`, and `not_accepted`. Only `not_accepted` may transition to `retry_wait` and create a new attempt.

- [ ] **Step 5: Implement JobRunner minimally**

`JobRunner` receives repositories, registry, `AssetService`, clock, and sleeper. It must not construct experiments or compile prompts. Persist state before every provider call and after every result. Use injected clock/sleeper so tests never sleep.

Implement `ProviderRegistry` here. It registers `fake` unconditionally and `openai` only when configured; lookup returns capabilities but performs no workflow actions.

Implement `Worker` with an `asyncio.Event` wake-up, `run()`, `drain_once()`, `recover()`, and `stop()`. `drain_once()` processes the currently runnable queue exactly once and returns the processed count. `recover()` runs once before the loop; `stop()` wakes the loop and awaits graceful completion. Task 10 wires it to FastAPI lifespan. Integration tests use `drain_once()` rather than timing sleeps. Add configuration tests proving `provider_mode` accepts `fake|openai` and `worker_mode` accepts `background|manual`; reject other values with Pydantic `Literal` validation.

- [ ] **Step 6: Run recovery suite**

Run: `uv run --directory backend pytest tests/integration/test_job_runner.py tests/integration/test_job_recovery.py -v`  
Expected: PASS.

---

### Task 9: Implement the real GPT Image 2 provider

**Files:**
- Create: `backend/app/providers/images/openai.py`
- Create: `backend/tests/unit/test_openai_image_provider.py`
- Create: `backend/tests/contract/test_openai_image_provider_smoke.py`

- [ ] **Step 1: Write mocked SDK tests**

Test request mapping and base64 decoding:

```python
def test_submit_maps_single_portrait_request(openai_client_mock, provider):
    openai_client_mock.images.generate.return_value = image_response(valid_png_base64())
    result = provider.submit(image_request(size="1024x1536", quality="low"))
    assert isinstance(result, Completed)
    openai_client_mock.images.generate.assert_called_once_with(
        model="gpt-image-2",
        prompt=ANY,
        size="1024x1536",
        quality="low",
        n=1,
        output_format="png",
    )
```

Test authentication failure, `moderation_blocked`, 429, timeout, malformed base64, and zero returned images. Map each to the approved `Failed` semantics. Add a reference-image test asserting `client.images.edit(model="gpt-image-2", image=[...], prompt=..., n=1)` receives managed file handles. Add tests for `estimate()` returning `UnknownEstimate` when exact current pricing is not configured, `poll()` returning an unsupported-operation failure for this sync adapter, `cancel()` returning unsupported, and `normalize()` producing exactly one `TemporaryOutput`. JobRunner/AssetService integration was already verified in Task 8; Task 9 tests only OpenAI conformance to the established contract.

- [ ] **Step 2: Implement the synchronous adapter**

Use the Image API, not the Responses image tool, because MVP sends one prompt for one output. Call `client.images.generate(model="gpt-image-2", ..., n=1)` for text-only requests and `client.images.edit(...)` when managed reference images are present. The OpenAI adapter only streams decoded `data[0].b64_json` to a unique file beneath the configured provider temporary directory and returns `TemporaryOutput(path, mime_type, provider_metadata)` from `normalize()`. It does not validate, hash, move, or insert an asset. `JobRunner` passes that descriptor to `AssetService.finalize_provider_output()`, which performs blocking validation, SHA-256, atomic move, advisory checks, and database insertion exactly once. Advertise `execution_mode="sync"`, `supports_cancel=False`, and `supports_idempotency_key=False` unless the official SDK/API adds verified support during implementation.

- [ ] **Step 3: Add opt-in smoke test**

Skip unless `OPENAI_SMOKE=1` and `OPENAI_API_KEY` exist. Request a low-quality small portrait, validate it with Pillow, then delete the temporary output.

- [ ] **Step 4: Run mocked tests only**

Run: `uv run --directory backend pytest tests/unit/test_openai_image_provider.py -v`  
Expected: PASS with no network call.

---

### Task 10: Implement ExperimentService and HTTP/SSE API

**Files:**
- Create: `backend/app/application/experiment_service.py`
- Create: `backend/app/api/schemas.py`
- Create: `backend/app/api/dependencies.py`
- Create: `backend/app/api/router.py`
- Modify: `backend/app/main.py`
- Create: `backend/tests/e2e/test_api_workflow.py`
- Create: `backend/tests/integration/test_origin_policy.py`
- Create: `backend/tests/integration/test_sse_reconnect.py`
- Create: `backend/tests/integration/test_inspiration_workflow.py`

- [ ] **Step 1: Write the end-to-end API test with fake providers**

```python
def test_brief_to_exportable_assets(client, worker):
    project = client.post("/api/projects", json={"name": "Launch"}).json()
    experiment = client.post(
        f"/api/projects/{project['id']}/experiments",
        json={"brief": "Cities as antique navigation charts", "aspect_ratio": "9:16"},
    ).json()
    ideas = client.post(f"/api/experiments/{experiment['id']}/concepts").json()
    assert len(ideas) == 12
    batch = client.post(
        f"/api/experiments/{experiment['id']}/batches",
        json={"idea_revision_ids": [ideas[0]["revision_id"]], "variants": 2, "provider": "fake"},
    ).json()
    client.post(f"/api/batches/{batch['id']}/run")
    worker.drain_once()
    assets = client.get(f"/api/batches/{batch['id']}/assets").json()
    assert len(assets) == 2
```

Add a server-side budget test: batch creation with `UnknownEstimate` or an over-budget estimate returns 409 until both `budget_confirmed=true` and, when local images will leave the machine, `provider_disclosure_confirmed=true` are persisted. This prevents bypassing the React confirmation. Add a lineage assertion: creating a batch from an asset-derived idea copies `idea_revisions.branch_parent_asset_id` into each child job's `job_inputs` with role `branch_parent`.

- [ ] **Step 2: Implement thin endpoints**

Required endpoints:

```text
POST   /api/projects
GET    /api/projects
PATCH  /api/projects/{id}
DELETE /api/projects/{id}
POST   /api/genes
GET    /api/genes
PATCH  /api/genes/{id}
DELETE /api/genes/{id}
POST   /api/projects/{id}/experiments
GET    /api/projects/{id}/experiments
GET    /api/experiments/{id}
PATCH  /api/experiments/{id}
DELETE /api/experiments/{id}
POST   /api/experiments/{id}/inspirations
GET    /api/experiments/{id}/inspirations
PATCH  /api/inspirations/{id}
DELETE /api/inspirations/{id}
POST   /api/experiments/{id}/concepts
GET    /api/experiments/{id}/ideas
GET    /api/idea-revisions/{id}
POST   /api/idea-revisions/{id}/revise
POST   /api/idea-revisions/{id}/branch
POST   /api/idea-revisions/{id}/mutations
PATCH  /api/ideas/{id}/curation
POST   /api/assets/{id}/branches
POST   /api/experiments/{id}/batches
POST   /api/batches/{id}/run
POST   /api/jobs/{id}/retry
POST   /api/jobs/{id}/cancel
POST   /api/jobs/{id}/resolve
GET    /api/batches/{id}
GET    /api/batches/{id}/assets
GET    /api/batches/{id}/events
POST   /api/assets/{id}/evaluate
GET    /api/experiments/{id}/captions
POST   /api/experiments/{id}/captions
PATCH  /api/captions/{id}
POST   /api/experiments/{id}/exports
```

Routers validate HTTP and delegate to `ExperimentService`; they do not call providers or write files directly. `POST /jobs/{id}/resolve` accepts only `provider_running`, `provider_succeeded`, `provider_failed`, `provider_cancelled`, or `not_accepted`; only `not_accepted` can create a new attempt. Asset-derived branches call `CreativeEngine.branch_from_asset()` and later batch creation writes both the source asset and selected inspirations to `job_inputs`.

Project/experiment `PATCH` changes user-editable metadata only. `DELETE` is a protected archive operation that sets `archived_at`; it never cascades into experiments, revisions, jobs, assets, or exports. List endpoints hide archived rows by default and accept `include_archived=true`. Add API tests for rename, archive, hidden-by-default behavior, restoration through `PATCH archived_at=null`, and preservation of existing lineage.

MVP inspiration types are exactly:

- `local_image`: copied and hashed by `AssetService`;
- `text`: stored text note;
- `link_reference`: URL plus user notes, metadata only.

MVP does not download remote URLs. List/edit/delete endpoints and the frontend must cover all three types. Before batch creation, selected `local_image` references are checked against provider capabilities and displayed in the provider-disclosure confirmation.

- [ ] **Step 3: Implement SSE status events**

Every persisted job transition inserts `job_events(id AUTOINCREMENT, batch_id, job_id, state, payload, created_at)` in the same transaction. SSE emits those IDs. Write an integration test that disconnects after event N, changes state, reconnects with `Last-Event-ID: N`, and receives only later events; repeat after creating a new app instance on the same SQLite file. Event delivery is an optimization, not the source of truth.

Wire FastAPI lifespan here: construct the registry and worker, call `worker.recover()`, start `worker.run()` as a background task, and on shutdown call `worker.stop()` and await the task. `/batches/{id}/run` only wakes the worker. Tests inject a manual worker and call `drain_once()` deterministically.

- [ ] **Step 4: Test local-origin policy**

Add `TrustedOriginMiddleware` before CORS. For unsafe methods with an `Origin` header, return 403 unless it exactly matches the configured frontend Origin. Requests without `Origin` are allowed for loopback CLI clients; the documented server command binds only to loopback. Test that an untrusted-origin POST returns 403 and does not create a database row, while the trusted Origin and a no-Origin TestClient request succeed.

- [ ] **Step 5: Run API suite**

Run: `uv run --directory backend pytest tests/e2e/test_api_workflow.py tests/integration/test_origin_policy.py tests/integration/test_sse_reconnect.py tests/integration/test_inspiration_workflow.py -v`  
Expected: PASS.

---

### Task 11: Build the React shell and typed API client

**Files:**
- Create: `frontend/src/api/types.ts`
- Create: `frontend/src/api/client.ts`
- Modify: `frontend/src/app.tsx`
- Create: `frontend/src/styles.css`
- Create: `frontend/src/app.test.tsx`

- [ ] **Step 1: Write the failing navigation test**

```tsx
it("shows the five-step workflow", () => {
  render(<App />);
  expect(screen.getByText("1. Brief")).toBeInTheDocument();
  expect(screen.getByText("2. Concepts")).toBeInTheDocument();
  expect(screen.getByText("3. Batch")).toBeInTheDocument();
  expect(screen.getByText("4. Canvas")).toBeInTheDocument();
  expect(screen.getByText("5. Export")).toBeInTheDocument();
});
```

- [ ] **Step 2: Implement app shell and fetch boundary**

`api/client.ts` owns base URL, JSON error parsing, typed request helpers, and SSE connection. Feature components must not call `fetch` directly.

- [ ] **Step 3: Run frontend tests**

Run: `npm --prefix frontend test -- --run src/app.test.tsx`  
Expected: PASS.

---

### Task 12: Build Brief and Concept Board UI

**Files:**
- Create: `frontend/src/features/experiments/NewExperimentPage.tsx`
- Create: `frontend/src/features/experiments/NewExperimentPage.test.tsx`
- Create: `frontend/src/features/ideas/ConceptBoard.tsx`
- Create: `frontend/src/features/ideas/ConceptBoard.test.tsx`
- Create: `frontend/src/features/inspirations/InspirationLibrary.tsx`
- Create: `frontend/src/features/inspirations/InspirationLibrary.test.tsx`
- Modify: `frontend/src/app.tsx`

- [ ] **Step 1: Test Brief validation**

Require non-empty Brief, aspect ratio, target audience, desired emotion, and optional soft budget. Candidate count is not editable and displays “12 concepts: 4 conservative, 5 adjacent, 3 exploratory.”

- [ ] **Step 2: Test Concept Board behavior**

Render 12 cards grouped by divergence. Test select, favorite, edit-to-new-revision, lock gene, branch, and loading/error/refusal states.

Use mocked `api/client.ts` methods and assert favorite/reject sends `PATCH /ideas/{id}/curation`; locked-gene mutation sends the exact gene paths to `/idea-revisions/{id}/mutations`; copying sends a branch request and renders the returned new `idea_id`.

- [ ] **Step 3: Test the Inspiration Library**

Test adding, listing, editing, and deleting `text`, `link_reference`, and `local_image`. For local images, assert the UI shows “This file will be copied into managed local storage” and selected provider disclosure before generation. Do not fetch or preview remote link contents.

- [ ] **Step 4: Implement accessible forms and cards**

Use semantic form controls and buttons. Do not encode divergence only by color. Keep each card focused on title, intent, genes, mechanics, and lineage badge.

- [ ] **Step 5: Run feature tests**

Run: `npm --prefix frontend test -- --run src/features/experiments src/features/ideas src/features/inspirations`  
Expected: PASS.

---

### Task 13: Build Batch Planner and Generation Canvas

**Files:**
- Create: `frontend/src/features/generation/BatchPlanner.tsx`
- Create: `frontend/src/features/generation/GenerationCanvas.tsx`
- Create: `frontend/src/features/generation/GenerationCanvas.test.tsx`
- Modify: `frontend/src/app.tsx`

- [ ] **Step 1: Test soft-budget confirmation**

When cost is unknown or estimated above the soft budget, Run stays disabled until the user explicitly acknowledges the warning.

- [ ] **Step 2: Test state rendering exhaustively**

Render badges/actions for queued, submitting, running, retry_wait, unknown, succeeded, failed, and cancelled. `unknown` displays “Attention required” and never shows automatic retry. Its resolution dialog exposes the five server-supported resolutions, requires confirmation, and refreshes state after `POST /jobs/{id}/resolve`.

- [ ] **Step 3: Test curation actions**

Cover favorite, reject, compare, retry failed job, request cancellation, add evaluation, and branch from a winning asset. Successful assets remain visible when sibling jobs fail.

- [ ] **Step 4: Implement SSE plus polling fallback**

Apply SSE snapshots by ID; on disconnect, fetch batch state with bounded polling until SSE reconnects. Never derive authoritative job state solely in the browser.

- [ ] **Step 5: Run generation UI tests**

Run: `npm --prefix frontend test -- --run src/features/generation`  
Expected: PASS.

---

### Task 14: Implement export bundles

**Files:**
- Create: `backend/app/services/export_service.py`
- Create: `backend/tests/integration/test_export_service.py`
- Create: `frontend/src/features/exports/ExportPanel.tsx`
- Create: `frontend/src/features/exports/ExportPanel.test.tsx`

- [ ] **Step 1: Write the failing manifest test**

```python
def test_export_manifest_is_reproducible(export_service, curated_experiment):
    result = export_service.export(curated_experiment.id)
    manifest = json.loads((result.path / "manifest.json").read_text())
    assert manifest["schema_version"] == 1
    assert manifest["experiment_id"] == curated_experiment.id
    assert manifest["assets"][0]["idea_revision_id"]
    assert manifest["assets"][0]["prompt_revision_id"]
    assert manifest["assets"][0]["sha256"]
    assert manifest["assets"][0]["idea_spec"]
    assert manifest["assets"][0]["model_parameters"]
    assert manifest["assets"][0]["job_inputs"]
    assert manifest["assets"][0]["parent_asset_chain"]
    assert manifest["experiment"]["brief"]
    assert manifest["captions"]
    assert "api_key" not in json.dumps(manifest).lower()
```

- [ ] **Step 2: Implement stable export layout**

```text
exports/<experiment-slug>-<timestamp>/
├── images/
│   ├── originals/
│   └── x-portrait-1080x1920/
├── prompts.md
├── captions.md
└── manifest.json
```

Use a temporary directory and atomic rename. Reject export destinations outside the configured export root. Never export API keys, raw provider exceptions, or mutable external paths. Platform derivatives use Pillow `ImageOps.contain` on a 1080x1920 canvas with user-selected background; do not crop or invent pixels. Caption drafts are user-editable rows from `caption_drafts`; `ExperimentService` seeds deterministic drafts from the selected idea title and participation hook, then the user edits/selects them before export.

The manifest includes immutable IdeaSpec payload, compiled prompt, model parameters, input hashes, evaluation labels, source/parent asset chain, original and derived file hashes, experiment Brief, and selected captions.

- [ ] **Step 3: Implement ExportPanel**

Allow selecting curated assets, reviewing captions/prompts, triggering export, and opening the resulting local path. Do not add X publishing.

- [ ] **Step 4: Run export tests**

Run: `uv run --directory backend pytest tests/integration/test_export_service.py -v`  
Expected: PASS.

Run: `npm --prefix frontend test -- --run src/features/exports`  
Expected: PASS.

---

### Task 15: Add browser E2E, security regression tests, and operating docs

**Files:**
- Create: `frontend/playwright.config.ts`
- Create: `frontend/e2e/creative-workflow.spec.ts`
- Create: `backend/tests/integration/test_security_boundaries.py`
- Modify: `README.md`
- Modify: `.env.example`
- Modify: `Makefile`

- [ ] **Step 1: Write the fake-provider browser journey**

Playwright flow:

1. create project and experiment;
2. submit Brief;
3. verify 12 concepts grouped 4/5/3;
4. select one concept and request two variants;
5. watch jobs complete through SSE;
6. favorite one result and branch it;
7. export and verify success UI.

- [ ] **Step 2: Add security regression tests**

Test path traversal, symlink escape, oversized upload, MIME spoofing, decompression bomb handling, unapproved Origin with zero DB mutation, secret redaction, and export manifest sanitization. Remote URL download is explicitly outside MVP; `link_reference` is metadata only.

Create `frontend/playwright.config.ts` as a reproducible two-server harness. At config load, use Node `mkdtempSync(join(tmpdir(), "wallpaper-maker-e2e-"))`. Configure the backend webServer with `cwd: "../backend"`, command `uv run alembic upgrade head && uv run uvicorn app.main:app --host 127.0.0.1 --port 8000`, and environment values `DATA_ROOT=<temp>`, `DATABASE_URL=sqlite:///<temp>/e2e.db`, `PROVIDER_MODE=fake`, `WORKER_MODE=background`, and `FRONTEND_ORIGIN=http://127.0.0.1:4173`. Configure the frontend webServer with `cwd: "."`, command `npm run dev -- --port 4173 --strictPort`, and `VITE_API_BASE_URL=http://127.0.0.1:8000`. Set `use.baseURL` to `http://127.0.0.1:4173` and `reuseExistingServer: false` for both; Playwright owns and terminates both processes.

- [ ] **Step 3: Document local operation**

README must include:

- prerequisites and package-install confirmation requirement;
- local setup and migrations;
- loopback-only start commands;
- Fake Provider demo mode;
- OpenAI key setup without committing `.env`;
- real API cost warning and opt-in smoke test;
- backup/restore of `.data`;
- known MVP limitations: no trend scraping, prediction, publishing, crop/upscale, or multi-user support.
- inspiration boundary: local images and text are managed locally; link references are never downloaded in MVP.

- [ ] **Step 4: Run full verification**

Run: `make check`  
Expected: all Python tests, Vitest tests, Ruff, and TypeScript checks pass with zero failures.

Run: `make e2e`  
Expected: Playwright fake-provider workflow passes.

- [ ] **Step 5: Manually verify the real-provider gate**

With no `OPENAI_API_KEY`, OpenAI provider actions must be disabled with a clear setup message while Fake Provider remains usable. Do not run a paid request without explicit confirmation.

---

## 3. Definition of done

- All 15 tasks are checked.
- `make check` and `make e2e` pass from a clean local environment.
- Alembic can create the database from scratch.
- Fake providers complete the entire browser workflow without network.
- OpenAI ConceptProvider and GPT Image 2 adapter pass mocked contract tests.
- An opt-in paid smoke test can generate and validate one low-quality image.
- Crash-window, unknown acceptance, cancellation race, partial batch, immutable revision, and path-security tests pass.
- The user can create, curate, branch, and export an experiment without any X automation.

## 4. Current official API assumptions to re-verify at implementation time

- OpenAI's Image API is the direct API for one-prompt image generation/editing workflows.
- `gpt-image-2` is the current GPT Image model and supports generation plus reference-image edits.
- Python generation uses `client.images.generate(...)`; the response includes base64 image data.
- `size`, `quality`, output format, and compression are configurable; exact capability mapping must be read from current official docs during Task 9.
- Keep model names configurable in environment settings so a future model change does not alter domain code.

Official sources:

- https://developers.openai.com/api/docs/guides/image-generation
- https://developers.openai.com/api/docs/models/gpt-image-2
