# Q04 — MacBook ARM64 Toolchain Qualification Record (Developer B)

- **Work package:** `Q04` (Phase 1 — Qualification, authorized independently while Phase 0 formal closure remains pending)
- **Date:** 2026-12-08
- **Base revision:** `upstream/main` (`8e91af9b4ca7d21386df639bfb838d6ca2829d0e`)
- **Branch:** `chore/Q04-mac-toolchain-qualification`
- **Verdict:** **PARTIALLY QUALIFIED** (local Python 3.12, Node 22, PostgreSQL 16, Docker ARM64, contract validation, and synthetic mock tests verified; pinned lockfiles/version agreement with Developer A, Spectral contract error / `npm audit` findings, live S3 container smoke check, and owner CI billing/settings confirmation remain open)

## 1. Host & Runtime Inventory (Global Defaults Preserved)

| Component | Baseline Target | Verified Local Environment | Isolation Method | Status |
|---|---|---|---|---|
| OS & CPU | Native Apple Silicon ARM64 | `macOS 26.6.2` (`Build 25G83`), Darwin `25.6.0`, Apple M4 (`arm64`), Rosetta 2 installed | Native `arm64` | PASS |
| Shell & Git | POSIX `sh` / `zsh`, Git | `/bin/zsh` (`zsh 5.9`), `git 2.50.1 (Apple Git-155)`; `pwsh` and `gh` not installed | `origin` = `MohdGhouse04/LIBOTIX.git`, `upstream` = `SSOHEB/LIBOTIX.git` | PASS |
| Python | `3.12.x` | `Python 3.12.4` (`/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12`, `arm64`); Miniconda `3.13.12` untouched | Project-local `.venv/` (gitignored) | PASS |
| Node.js | `22.x` | `Node v22.23.5` / `npm 10.9.9` (`node-v22.23.5-darwin-arm64.tar.gz`, SHA-256 `e7131995759b61a0170b646010d2ad35a5d37b4cb0d471f3e8317eac6f742f3d`); global Node `v26.13.1` untouched | Project-local `.local/node22/` (gitignored) | PASS (with `EBADENGINE` note below) |
| PostgreSQL (`CT-04`) | `16.x` | `PostgreSQL 16.16 (Homebrew)` on `aarch64-apple-darwin25.6.0`, `127.0.0.1:5432` | Isolated DB `libotix_dev` | PASS |
| Docker (`CT-04`/`CT-05` dev) | Docker Desktop ARM64 | Docker Engine `29.9.3`, Docker Compose `v5.7.0`, Buildx `v0.38.1`, `OSType=linux`, `Arch=aarch64`, `Driver=overlayfs` | `desktop-linux` context | PASS (dev only; **not** `CT-06` sandbox qualification) |
| Artifact Store (`CT-05`) | S3-compatible dev store | `chrislusf/seaweedfs:latest` manifest lists `linux/arm64`; no local S3 CLI (`weed`/`mc`/`aws`) or live S3 container test run yet | Pending live container smoke test | PARTIAL |

## 2. Installed Python `.venv` Dependencies

Installed into `.venv/` (`Python 3.12.4`, `pip 26.3`) from `reference/api/requirements-dev.txt` plus Phase 4 control-plane/lint/type/audit packages:

- **Core / API / Test:** `fastapi==0.165.2`, `starlette==1.10.0`, `uvicorn==0.56.0`, `pydantic==2.14.4`, `pydantic-settings==2.16.4`, `httpx==0.29.0`, `PyYAML==6.0.4`, `jsonschema==4.26.0`, `pytest==9.2.0`, `pytest-asyncio==1.5.0`, `openapi-spec-validator==0.9.0`, `opentelemetry-api==1.46.1`
- **PostgreSQL (`CT-04`):** `SQLAlchemy==2.1.10`, `alembic==1.20.1`, `psycopg==3.3.9`, `psycopg-binary==3.3.9`
- **Lint / Type / Security:** `ruff==0.17.6`, `pyright==1.1.414`, `pip-audit==2.10.1` (`No known vulnerabilities found`)

## 3. Commands Executed & Observed Results

| Check / Area | Command (cwd: repo root) | Exit | Result & Observations |
|---|---|---:|---|
| Structural contract validation | `.venv/bin/python reference/api/tests/validate_contracts.py` | `0` | **PASS**: 64 `openapi.yaml` + 5 `supervisor.openapi.yaml` ops (69 unique HTTP ops), 45 FR/AT mappings, auth matrix parity, 9 event schemas + AsyncAPI parity, `ai-gateway.json` (15 defs), `domain-contracts.json` (90 defs), negative checks, 1,215 example validations |
| OpenAPI 3.1 spec validation | `.venv/bin/openapi-spec-validator reference/api/contracts/openapi.yaml` & `supervisor.openapi.yaml` | `0` | **PASS**: Both specs `OK` |
| Synthetic mock tests | `.venv/bin/python -m pytest -v reference/api/tests/test_mock.py` | `0` | **PASS**: `6 passed` in `0.35s` (synthetic-only; `StarletteDeprecationWarning` on `httpx` and `pytest-asyncio` unset loop-scope warning) |
| Shell wrapper (`.venv` active) | `source .venv/bin/activate && sh scripts/verify.sh` | `0` | **PASS**: Both contract validation and 6 mock tests pass under POSIX `sh` when `.venv` is activated |
| Shell wrapper (unactivated) | `bash scripts/verify.sh` (without `.venv`) | `1` | **FAIL** on Miniconda `base` (`3.13.12` lacks `pytest`); stock macOS without Miniconda lacks `python` symlink (`python3` only) |
| Python lint (`ruff`) | `.venv/bin/ruff check reference/api` | `1` | Tool works (`ruff 0.17.6`); flags 7 pre-existing style/lint issues (`I001`, `BLE001`, `FURB167`, `F401`) in existing `reference/api` scripts (not modified in Q04) |
| Python types (`pyright`) | `.venv/bin/pyright reference/api/mock/app.py reference/api/tests/validate_contracts.py reference/api/tests/test_mock.py` | `1` | Tool works (`pyright 1.1.414`); flags 2 `reportOptionalSubscript` errors in `reference/api/mock/app.py:77` (`validate_contracts.py` & `test_mock.py`: 0 errors) |
| Python CVE scan | `.venv/bin/pip-audit --path .venv/lib/python3.12/site-packages --skip-editable` | `0` | **PASS**: `No known vulnerabilities found` |
| Node 22 `npm install` | `PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api install` | `0` | Installed in `reference/api/node_modules/` (lockfile not committed pending audit review); `npm warn EBADENGINE`: `@asyncapi/bundler@1.0.1` declares `node >= 24` under `v22.23.5` |
| Spectral lint (`npm run lint`) | `PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api run lint` | `1` | **FAIL**: 73 problems (`1 error, 72 warnings`). Error: `array-items` at `reference/api/contracts/openapi.yaml:6185:35` (`ExperimentArm.allOf[0].else.properties.registered_predicates` has `maxItems: 0` without `items`) |
| AsyncAPI validate | `PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api run async:validate` | `0` | **PASS**: 0 errors, 0 warnings, 1 info (`asyncapi-latest-version` 3.0.0 vs 3.1.0) |
| OpenAPI TS types | `PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api run types` | `0` | **PASS**: `openapi-typescript 7.13.0` generated types in `79.5ms` (generated file cleaned up) |
| Node dependency audit | `PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api audit --audit-level=moderate` | `1` | Reports `87 vulnerabilities (4 low, 53 moderate, 20 high, 10 critical)` in `@stoplight/*`/`@asyncapi/cli` devDependencies (`package-lock.json` withheld for review) |
| PostgreSQL 16 connectivity & TX | `.venv/bin/python` via `SQLAlchemy 2.1.10` + `psycopg 3.3.9` on `127.0.0.1:5432/libotix_dev` | `0` | **PASS**: `PostgreSQL 16.16`; verified commit, exception rollback, and concurrent `SELECT ... FOR UPDATE SKIP LOCKED` across two sessions (`c1=1, c2=2, count=2`); temporary table dropped |
| Docker ARM64 containers | `docker run --rm --platform linux/arm64 alpine:3.21 uname -a` & `postgres:16 postgres --version` | `0` | **PASS**: `aarch64 Linux` (`7.0.14-linuxkit`), `PostgreSQL 16.16 (Debian 16.16-1.pgdg13+1)` (`arm64` digest `sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a`) |
| GitHub repo visibility | `curl -sS https://api.github.com/repos/{SSOHEB,MohdGhouse04}/LIBOTIX` | `0` | Both repos `HTTP 200`, `private: False`, `visibility: 'public'`, `default_branch: 'main'` |

## 4. Cross-Platform Compatibility & CI Entitlement

- **MacBook (`arm64`) vs Windows (`scripts/verify.sh` vs `scripts/verify.ps1`):**
  - `scripts/verify.sh` works on macOS under POSIX `sh` and `bash` **only when `.venv` is activated** (so `python` resolves to `.venv/bin/python`). Without `.venv` active, macOS either lacks `python` (`python3` only) or picks up a global Python lacking `pytest`.
  - `scripts/verify.ps1` requires PowerShell (`pwsh` is not installed on B’s Mac).
  - Neither wrapper yet invokes `ruff`, `pyright`, `openapi-spec-validator`, or `reference/api` npm scripts.
- **CI vs Local Version Alignment:**
  - `reference/api/ci/contract-checks.yml` targets `ubuntu-latest` (`x86_64`), `python-version: '3.12'`, and `node-version: '22'`.
  - Docker containers for OCI Always Free Ampere A1 (`arm64`) match B’s `arm64` Mac natively; multi-arch (`linux/amd64` + `linux/arm64`) digests are needed for Windows/CI `x86_64` parity.
- **GitHub Actions Free Entitlement:**
  - Public visibility is verified for both `SSOHEB/LIBOTIX` and `MohdGhouse04/LIBOTIX`, which makes standard `ubuntu-latest` runners eligible for GitHub’s free public-repo tier.
  - **Owner verification still required:** billing settings, `$0` spending limit confirmation, Actions enablement, and branch protection on `SSOHEB/LIBOTIX` are not accessible via unauthenticated API.

## 5. Offline Reproduction Steps (Developer B Mac)

```sh
cd /Users/mohdghouse/LIBOTIX
# 1. Python 3.12 isolated environment
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r reference/api/requirements-dev.txt openapi-spec-validator sqlalchemy alembic "psycopg[binary]" pytest-asyncio ruff pyright pip-audit

# 2. Run repository contract & synthetic mock checks
sh scripts/verify.sh
openapi-spec-validator reference/api/contracts/openapi.yaml
openapi-spec-validator reference/api/contracts/supervisor.openapi.yaml

# 3. Project-local Node 22 contract checks (using SHA-256 verified .local/node22)
PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api run async:validate
PATH="$PWD/.local/node22/bin:$PATH" npm --prefix reference/api run types
# Note: `npm run lint` currently fails on openapi.yaml:6185:35 (`array-items`)
```

## 6. Open Decisions Needed with Developer A & Owner to Close Q04

1. Agree exact pinned Python lockfile (`requirements-dev.txt` / `pyproject.toml`) and CI/local Python `3.12` target.
2. Decide disposition of `reference/api/package.json` tooling (`@asyncapi/bundler` `node >= 24` warning under Node `22`, `npm audit` 87 advisories, and `openapi.yaml:6185:35` Spectral `array-items` error) before committing `reference/api/package-lock.json`.
3. Run live `CT-05` local S3 container smoke test (`chrislusf/seaweedfs` `linux/arm64`) once S3 adapter/image pin is agreed.
4. Owner confirmation of GitHub Actions settings / `$0` spend cap on `SSOHEB/LIBOTIX` and formal Phase 0 closure (`B01`–`B04`).
