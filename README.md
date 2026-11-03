# Learn FastAPI ⚡

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![FastAPI Version](https://img.shields.io/badge/FastAPI-0.162+-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![CI](https://github.com/TheLearningHubOrg/learn-fastapi/actions/workflows/ci.yml/badge.svg)](https://github.com/TheLearningHubOrg/learn-fastapi/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/TheLearningHubOrg/learn-fastapi)](https://github.com/TheLearningHubOrg/learn-fastapi/releases)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB.svg?logo=python)](https://www.python.org/)
[![Pydantic](https://img.shields.io/badge/Validation-Pydantic%20v2-E92063.svg?logo=pydantic)](https://docs.pydantic.dev/)

**From your first path operation to staff-level FastAPI: ASGI internals, Pydantic v2, dependency injection, async data access, security and production deployment.**  
Covers the ASGI request lifecycle, typed request and response models, the dependency graph, SQLAlchemy 2.0 async sessions, OAuth2 and API keys, streaming, OpenTelemetry and container deployment.

[Getting Started](#1-stage-1-asgi-foundations-setup--the-request-lifecycle) • [Pydantic & Parameters](#2-stage-2-path-operations-parameters--pydantic-v2) • [Dependency Injection](#3-stage-3-dependency-injection-configuration--app-structure) • [Databases](#4-stage-4-async-databases-with-sqlalchemy-20) • [Security](#5-stage-5-security-authentication--authorization) • [Production](#6-stage-6-background-work-real-time--deployment) • [Interview Prep](#7-stage-7-staff-fastapi-backend-engineer-interview-handbook--cheatsheet)

<br/>

<a href="https://www.buymeacoffee.com/manthanank">
  <img src="public/bmc-button.svg" alt="Buy Me A Coffee" width="180">
</a>

</div>

---

All examples in this guide are **Python**, the language FastAPI is written in and the only language it runs. The starter project at the repository root ([`app/`](./app), [`tests/`](./tests)) targets Python 3.12+ and uses pytest, which is what the FastAPI ecosystem uses for tests. Shell snippets show the commands you type; everything else is code you can paste into the starter.

## 🗺️ 7-Stage Pedagogical Roadmap

```mermaid
flowchart LR
    S1["Stage 1: ASGI & Setup"] --> S2["Stage 2: Parameters & Pydantic v2"]
    S2 --> S3["Stage 3: Dependency Injection"]
    S3 --> S4["Stage 4: Async Databases"]
    S4 --> S5["Stage 5: Security"]
    S5 --> S6["Stage 6: Background Work & Deployment"]
    S6 --> M["Masterclasses"]
    M --> S7["Stage 7: Staff Interview Handbook"]
```

| Stage | Focus Domain | Core Concepts & Engineering Outcomes |
| :--- | :--- | :--- |
| **Stage 1** | **ASGI Foundations, Setup & the Request Lifecycle** | The ASGI `scope`/`receive`/`send` contract, `async def` vs `def` and AnyIO's thread pool, `fastapi dev` / `fastapi run` / `uvicorn`, the `lifespan` context manager and lifespan state, pure ASGI middleware, `/docs` and `/openapi.json`. Outcome: run, read and extend the starter service. |
| **Stage 2** | **Path Operations, Parameters & Pydantic v2** | `APIRouter`, `Path`/`Query`/`Header`/`Cookie` with `Annotated`, query parameter models, `BaseModel` with `ConfigDict(extra="forbid")`, `StringConstraints`, `field_validator`, `model_validator`, `computed_field`, `model_dump(exclude_unset=True)`, the 422 error format. Outcome: a validated CRUD API with separate create, update and read schemas. |
| **Stage 3** | **Dependency Injection, Configuration & App Structure** | `Depends` graphs and per-request caching, `Annotated` dependency aliases, class dependencies, `yield` dependencies and `scope="function"`, `Security(APIKeyHeader)`, `pydantic-settings`, the app factory, domain exception handlers, `dependency_overrides` in tests. Outcome: a testable service where every collaborator is replaceable. |
| **Stage 4** | **Async Databases with SQLAlchemy 2.0** | `create_async_engine`, pool sizing, `async_sessionmaker`, `Mapped[...]`/`mapped_column`, `selectinload`, repository pattern, Alembic migrations. Outcome: replace the in-memory store with PostgreSQL. |
| **Stage 5** | **Security, Authentication & Authorization** | `OAuth2PasswordBearer`, Argon2 hashing with `pwdlib`, JWT issue and verify with PyJWT, scopes and roles, CORS. Outcome: a login flow and role-protected routes. |
| **Stage 6** | **Background Work, Real-Time & Deployment** | `BackgroundTasks` vs a task queue, WebSockets, multi-stage Docker images, uvicorn workers, proxy headers. Outcome: a container that passes a health-checked CI smoke test. |
| **Masterclasses** | **Internals and newest features** | Deep dives that follow Stage 6 and end with a full blueprint build. |
| **Stage 7** | **Staff Interview Handbook** | Staff-level interview Q&As, scenario questions, one-page cheatsheet. |

---

## 🆕 FastAPI Versions, What's New & Migration

FastAPI is still on `0.x` version numbers, but it is used in production widely and the maintainers treat the minor number as the breaking-change signal: read the release notes for every minor bump. There are no maintenance branches; fixes ship in new releases only, so staying close to the latest release is the supported path.

### V.1 Release Timeline

```mermaid
timeline
    title FastAPI releases that matter for this guide
    section 2023-2024
      0.100 (Jul 2023) : Pydantic v2 support
      0.115 (Sep 2024) : Pydantic models for Query, Header and Cookie parameters
    section Late 2025
      0.118 (Sep 2025) : yield-dependency exit code runs after the response is sent
      0.121 (Nov 2025) : Depends scope "function" or "request"
      0.126-0.128 (Dec 2025) : Pydantic v1 and pydantic.v1 support removed
    section Early 2026
      0.129 (Feb 2026) : Python 3.9 dropped
      0.130 (Feb 2026) : JSON responses serialized by Pydantic in Rust
      0.132 (Feb 2026) : strict_content_type on by default
      0.134-0.135 (Feb-Mar 2026) : JSON Lines and Server-Sent Events with yield
    section Mid to late 2026
      0.137 (Jun 2026) : routers kept as a tree instead of copied routes
      0.138 (Jun 2026) : app.frontend() serves a built SPA
      0.142 (Sep 2026) : native OpenTelemetry tracing, metrics and logs
      0.151 (Oct 2026) : JSON null distinguished from an omitted body value
      0.162 (Oct 2026) : current stable at the time of writing
```

### V.2 Compatibility Matrix

| FastAPI | Released | Python | Pydantic | Starlette | Notes |
| --- | --- | --- | --- | --- | --- |
| 0.162 (current stable) | Oct 2026 | 3.10 - 3.14 (3.14t free-threaded since 0.136) | >= 2.9, tested with 2.14 | >= 0.46; pip picks 1.x on Python 3.11+ | Starlette 1.x needs Python 3.11+, so a 3.10 environment resolves an older Starlette. |
| 0.129 - 0.161 | Feb - Oct 2026 | 3.10+ | v2 only | 0.4x to 1.x | `strict_content_type`, streaming with `yield` and native telemetry arrive in this range. |
| 0.126 - 0.128 | Dec 2025 | 3.9+ | v2 only (`pydantic>=2.7`); `pydantic.v1` imports removed in 0.128 | 0.40 - 0.50 | Last line that installs on Python 3.9. |
| 0.125 | Dec 2025 | 3.9+ | v1 or v2 | 0.40 - 0.50 | Python 3.8 dropped. |
| 0.115 - 0.124 | Sep 2024 - Dec 2025 | 3.8+ | v1 (>= 1.7.4) or v2 | up to 0.50 | Last line that installs on Python 3.8. |
| Starter project | this repo | 3.12 - 3.14 | 2.14.2 | 1.10.0 | Pinned in [`requirements.txt`](./requirements.txt); 3.12 because `class Page[T]` uses PEP 695 syntax. |

### V.3 What's New in 0.162

The changes below landed between 0.115 and 0.162. Each one changes how you should write new code.

#### JSON responses serialized in Rust when you declare a return type (0.130)

When a path operation has a Pydantic return type or `response_model`, FastAPI now hands serialization to Pydantic's Rust core instead of running `jsonable_encoder` in Python and then `json.dumps`. The release notes report about a 2x gain for JSON responses. You only get it when the type is declared.

```python
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Price(BaseModel):
    id: int
    price: Decimal


# Before: untyped dict, serialized by the Python fallback path (jsonable_encoder)
@app.get("/v1/prices/{item_id}")
async def get_price_v1(item_id: int):
    return {"id": item_id, "price": Decimal("9.99")}


# After: a declared return type turns on Rust serialization and documents the schema
@app.get("/v2/prices/{item_id}")
async def get_price_v2(item_id: int) -> Price:
    return Price(id=item_id, price=Decimal("9.99"))
```

`ORJSONResponse` and `UJSONResponse` were deprecated in 0.131 for the same reason: the default path is now faster than the old workaround.

#### Strict Content-Type checking (0.132)

A body without a `Content-Type` header is no longer parsed as JSON. Browsers can send "simple" cross-origin requests without a CORS preflight when the content type is missing or `text/plain`; refusing to parse those closes a CSRF hole that mattered most for APIs running on `localhost`.

```python
# Before: this request was parsed as JSON and reached the handler
#   curl -X POST localhost:8000/items -H "Content-Type:" -d '{"title": "x"}'

# After: the same request gets 422 ("Input should be a valid dictionary ...").
# Opt out only for legacy clients you control:
from fastapi import FastAPI

app = FastAPI(strict_content_type=False)
```

The starter has a test for this behaviour: `test_json_body_without_content_type_is_not_parsed` in [`tests/test_validation.py`](./tests/test_validation.py).

#### Streaming JSON Lines and Server-Sent Events with `yield` (0.134, 0.135)

A path operation written as a generator now streams. Without a response class it sends JSON Lines (`application/jsonl`, one JSON document per line); with `response_class=EventSourceResponse` it sends `text/event-stream`. Each yielded item goes through the same Rust serializer.

```python
from collections.abc import AsyncIterator

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent
from pydantic import BaseModel

app = FastAPI()


class Tick(BaseModel):
    n: int


@app.get("/ticks")  # body: {"n":0}\n{"n":1}\n{"n":2}\n
async def ticks() -> AsyncIterator[Tick]:
    for n in range(3):
        yield Tick(n=n)


@app.get("/events", response_class=EventSourceResponse)
async def events() -> AsyncIterator[ServerSentEvent]:
    for n in range(2):
        # wire format: "event: tick\ndata: {"n": 0}\nid: 0\n\n"
        yield ServerSentEvent(data={"n": n}, event="tick", id=str(n))
```

Before these releases you built a `StreamingResponse` from a hand-written generator and encoded every line yourself.

#### Dependency `scope` (0.121) and the yield-dependency exit point (0.118)

Since 0.118 the code after `yield` in a dependency runs **after** the response is sent, so a `StreamingResponse` can still use a database session. 0.121 added `Depends(..., scope="function")` for the opposite need: release the resource as soon as the path function returns.

```python
import threading
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI()
jobs_lock = threading.Lock()


def hold_jobs_lock() -> Iterator[None]:
    with jobs_lock:
        yield
    # with scope="function" the lock is released before the response is sent;
    # with the default scope it would stay held until the client has the response


@app.post("/jobs")
def start_job(_: Annotated[None, Depends(hold_jobs_lock, scope="function")]) -> dict[str, str]:
    return {"status": "queued"}
```

Measured order with one dependency of each scope: `fn-start, req-start, handler, fn-end, req-end`.

#### Query, Header and Cookie parameter models (0.115, extended in 0.157 and 0.159)

Group related query parameters in one Pydantic model. 0.157 lets you combine several models in one operation and 0.159 makes a whole model optional.

```python
class Filters(BaseModel):
    model_config = ConfigDict(extra="forbid")  # unknown query keys -> 422

    tag: str | None = None
    sort: Literal["new", "price"] = "new"
    limit: int = Field(20, ge=1, le=100)


@app.get("/search")
async def search(filters: Annotated[Filters, Query()]) -> Filters:
    return filters
```

#### JSON `null` is no longer the same as "omitted" (0.151)

For individual `Body` parameters, an explicit `null` is validated as `None`, and defaults apply only when the key is missing. A non-nullable field with a default now rejects `null`. Clients that sent `null` to mean "use the default" must leave the key out.

#### Native OpenTelemetry (0.142, opt-in exporters since 0.143)

`fastapi` now depends on `opentelemetry-api` and creates request spans, metrics and error logs using whatever global providers your process configured. Export stays off unless you configure providers or set `FASTAPI_OTEL_AUTO_CONFIGURE=true` (with the `fastapi[standard]` extra for the SDK and OTLP exporter).

```python
# Before: a third-party instrumentation package wrapped the app
# FastAPIInstrumentor.instrument_app(app)

# After: built in; tune or disable per app
from fastapi import FastAPI

app = FastAPI(telemetry={"operation_spans": False})  # keep request spans, skip per-dependency spans
```

#### `app.frontend()` for single-page apps (0.138)

`app.frontend("/", directory="dist")` serves a built SPA with history-API fallback to `index.html`, and 0.139 lets it run dependencies (for example cookie authentication) before the files are served. It replaces hand-written catch-all routes around `StaticFiles`.

### V.4 Migration Guide (0.115 → 0.162)

Upgrade in small steps and let the test suite and deprecation warnings guide you.

```bash
# 1. Find what you run today
python -m pip show fastapi starlette pydantic | grep -E "^(Name|Version)"

# 2. If any model still imports pydantic.v1 or uses v1 APIs, migrate those first.
#    bump-pydantic is the Pydantic team's codemod for v1 -> v2.
pip install bump-pydantic && bump-pydantic app/

# 3. Upgrade and pin the new versions
pip install -U "fastapi==0.162.*" "pydantic==2.14.*" "pydantic-settings" "uvicorn[standard]"
pip freeze | grep -iE "^(fastapi|starlette|pydantic|uvicorn)" 

# 4. Swap httpx for httpx2 in test dependencies (Starlette's TestClient warns on httpx)
pip uninstall -y httpx && pip install httpx2

# 5. Run tests with FastAPI and Starlette deprecations turned into errors
pytest -q -W error::DeprecationWarning -W "error::fastapi.exceptions.FastAPIDeprecationWarning"
```

Then work through the code changes:

| Find | Replace with |
| --- | --- |
| `@app.on_event("startup")` / `("shutdown")` | One `lifespan` async context manager ([1.7](#17-lifespan-startup-shutdown-and-shared-state)). |
| `ORJSONResponse` / `UJSONResponse` as `default_response_class` | Remove it and declare return types so Pydantic serializes in Rust. |
| `FastAPI(root_path="/api")` | `fastapi run --root-path /api` or `uvicorn ... --root-path /api`. |
| Code that loops over `app.router.routes` to read or patch routes | `fastapi.routing.iter_route_contexts()`; `routes` is now a tree, not a flat list. |
| Clients that send `"field": null` to request a default | Omit the key. |
| Requests without `Content-Type` | Send `Content-Type: application/json`, or set `strict_content_type=False` for that app only. |
| `gunicorn -k uvicorn.workers.UvicornWorker` | `uvicorn --workers N`, or the separate `uvicorn-worker` package if you keep gunicorn. |

### V.5 Deprecations & Breaking Changes

| Version | Deprecated / removed | Replacement | What breaks and how to fix it |
| --- | --- | --- | --- |
| 0.118 | yield-dependency exit code before the response | Exit runs after the response; use `scope="function"` (0.121) to end earlier | Code that relied on a commit happening before the client got the response. Commit inside the path function, or use `scope="function"`. |
| 0.126 / 0.128 | Pydantic v1, then `pydantic.v1` imports | Pydantic v2 models | `ImportError` or schema errors on startup. Run `bump-pydantic`, then fix `class Config` → `model_config`, `.dict()` → `.model_dump()`, `orm_mode` → `from_attributes`. |
| 0.129 | Python 3.9 | Python 3.10+ | pip keeps resolving 0.128.x on 3.9. Upgrade the interpreter. |
| 0.129 | `fastapi-slim` package | `fastapi` or `fastapi[standard]` | No new `fastapi-slim` releases. Change the dependency name. |
| 0.131 | `ORJSONResponse`, `UJSONResponse` | Declared return types | Deprecation warning. Delete the custom response class. |
| 0.132 | Parsing JSON bodies without `Content-Type` | `strict_content_type=False` opt-out | 422 for clients that omit the header. Fix the client. |
| 0.137 | `router.routes` as a flat list of `APIRoute` | `iter_route_contexts()` | Plugins that walk or mutate `routes` see intermediate objects. Update the plugin. |
| 0.145 | `openapi_prefix` and `**extra` in `FastAPI()` | `root_path` on the server | `TypeError` for unexpected keyword arguments. |
| 0.146 | `FastAPI(root_path=...)` | `--root-path` on the server command | Deprecation warning; behaviour unchanged for now. |
| 0.150 | Empty browser file inputs counted as files | Treated as missing | Required `UploadFile` fields now return 422 when nothing was selected. |
| 0.151 | `null` treated as "use the default" | `null` validated as `None` | Non-nullable fields with defaults reject `null`. Omit the key instead. |
| 0.155 | `**extra` keyword arguments on `Query()`, `Body()` and friends | Explicit parameters such as `json_schema_extra` | `TypeError` on unknown keyword arguments. |
| Starlette 1.0 | Features deprecated during 0.x | Their documented replacements | `on_startup`/`on_shutdown` lists and generator lifespans are on the way out; FastAPI keeps a compatibility `on_event`, but new code uses `lifespan`. |
| Uvicorn | `uvicorn.workers` module | `uvicorn-worker` package or `uvicorn --workers` | Deprecation warning at import. |

---

## 📋 Table of Contents

- [1. Stage 1: ASGI Foundations, Setup & the Request Lifecycle](#1-stage-1-asgi-foundations-setup--the-request-lifecycle)
  - [1.1 What FastAPI Is: Starlette + Pydantic + OpenAPI](#11-what-fastapi-is-starlette--pydantic--openapi)
  - [1.2 WSGI vs. ASGI & the Event Loop](#12-wsgi-vs-asgi--the-event-loop)
  - [1.3 Installation & First Run](#13-installation--first-run)
  - [1.4 Line-by-Line Breakdown of the Starter Project](#14-line-by-line-breakdown-of-the-starter-project)
  - [1.5 `async def` vs. `def`: the Event Loop and the Thread Pool](#15-async-def-vs-def-the-event-loop-and-the-thread-pool)
  - [1.6 The Request Lifecycle and Middleware](#16-the-request-lifecycle-and-middleware)
  - [1.7 Lifespan: Startup, Shutdown and Shared State](#17-lifespan-startup-shutdown-and-shared-state)
  - [1.8 Automatic OpenAPI & Interactive Docs](#18-automatic-openapi--interactive-docs)
  - [1.9 Pitfalls](#19-pitfalls)
  - [1.10 Best Practices](#110-best-practices)
  - [1.11 Hands-on Exercise](#111-hands-on-exercise)
- [2. Stage 2: Path Operations, Parameters & Pydantic v2](#2-stage-2-path-operations-parameters--pydantic-v2)
  - [2.1 Path Operations and Routers](#21-path-operations-and-routers)
  - [2.2 Path, Query, Header and Cookie Parameters](#22-path-query-header-and-cookie-parameters)
  - [2.3 How Pydantic v2 Validates: the Rust Core](#23-how-pydantic-v2-validates-the-rust-core)
  - [2.4 Request and Response Schemas](#24-request-and-response-schemas)
  - [2.5 Constrained and Reusable Types with `Annotated`](#25-constrained-and-reusable-types-with-annotated)
  - [2.6 Field and Model Validators](#26-field-and-model-validators)
  - [2.7 Serialization: `model_dump`, `exclude_unset` and Computed Fields](#27-serialization-model_dump-exclude_unset-and-computed-fields)
  - [2.8 Validation Errors and Error Responses](#28-validation-errors-and-error-responses)
  - [2.9 Request Bodies: Multiple Bodies, `null` and Content-Type](#29-request-bodies-multiple-bodies-null-and-content-type)
  - [2.10 Pitfalls](#210-pitfalls)
  - [2.11 Best Practices](#211-best-practices)
  - [2.12 Hands-on Exercise](#212-hands-on-exercise)
- [3. Stage 3: Dependency Injection, Configuration & App Structure](#3-stage-3-dependency-injection-configuration--app-structure)
  - [3.1 The Dependency Injection Model](#31-the-dependency-injection-model)
  - [3.2 `Annotated` Aliases and Where Dependencies Attach](#32-annotated-aliases-and-where-dependencies-attach)
  - [3.3 Class-Based and Parameterized Dependencies](#33-class-based-and-parameterized-dependencies)
  - [3.4 `yield` Dependencies: Setup, Teardown and Scope](#34-yield-dependencies-setup-teardown-and-scope)
  - [3.5 Security Dependencies](#35-security-dependencies)
  - [3.6 Configuration with `pydantic-settings`](#36-configuration-with-pydantic-settings)
  - [3.7 Application Structure: Factory, Routers, Layers](#37-application-structure-factory-routers-layers)
  - [3.8 Testing with `TestClient` and `dependency_overrides`](#38-testing-with-testclient-and-dependency_overrides)
  - [3.9 Pitfalls](#39-pitfalls)
  - [3.10 Best Practices](#310-best-practices)
  - [3.11 Hands-on Exercise](#311-hands-on-exercise)
- [4. Stage 4: Async Databases with SQLAlchemy 2.0](#4-stage-4-async-databases-with-sqlalchemy-20)
  - [4.1 PostgreSQL Engine with `asyncpg` & Connection Pooling](#41-postgresql-engine-with-asyncpg--connection-pooling)
  - [4.2 Declarative Mapping with `Mapped` Column Types](#42-declarative-mapping-with-mapped-column-types)
- [5. Stage 5: Security, Authentication & Authorization](#5-stage-5-security-authentication--authorization)
  - [5.1 OAuth2 Password Flow with Bearer Tokens & Argon2](#51-oauth2-password-flow-with-bearer-tokens--argon2)
  - [5.2 JWT Token Generation & Verification](#52-jwt-token-generation--verification)
- [6. Stage 6: Background Work, Real-Time & Deployment](#6-stage-6-background-work-real-time--deployment)
  - [6.1 Multi-Stage Docker Build for Production](#61-multi-stage-docker-build-for-production)
- [7. Stage 7: Staff FastAPI Backend Engineer Interview Handbook & Cheatsheet](#7-stage-7-staff-fastapi-backend-engineer-interview-handbook--cheatsheet)
  - [7.1 Core Concepts (Q1)](#71-core-concepts-q1)
  - [7.2 Internals & Performance (Q2-Q3)](#72-internals--performance-q2-q3)
  - [7.3 Architecture & Design (Q4)](#73-architecture--design-q4)
  - [7.4 Staff Cheatsheet](#74-staff-cheatsheet)
- [🧪 Example Projects](#-example-projects)
- [📝 Cheat Sheets](#-cheat-sheets)
- [📚 Resources](#-resources)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)
- [🙏 Acknowledgments](#-acknowledgments)
- [🌐 Connect with me](#-connect-with-me)
- [☕ Support](#-support)

---

## 1. Stage 1: ASGI Foundations, Setup & the Request Lifecycle

This stage explains what FastAPI is made of, how a request travels from the socket to your function and back, and how to run the starter project. You need Python basics (functions, classes, type hints) and a rough idea of `async`/`await`. Afterwards you can run the service locally and in Docker, explain every line of [`app/main.py`](./app/main.py), and choose correctly between `async def` and `def` handlers.

```mermaid
flowchart LR
    Client["HTTP client"] --> Server["Uvicorn: parses HTTP, owns the event loop"]
    Server -->|"ASGI call(scope, receive, send)"| MW["Middleware stack"]
    MW --> Router["Starlette router: match path and method"]
    Router --> Solve["FastAPI: solve dependencies, validate input"]
    Solve --> Handler["Your path operation"]
    Handler --> Serialize["Pydantic: validate and serialize output"]
    Serialize --> MW
    MW --> Server
    Server --> Client
```

### 1.1 What FastAPI Is: Starlette + Pydantic + OpenAPI

FastAPI is a thin layer that joins three things:

1. **Starlette**, an ASGI toolkit that provides routing, requests and responses, middleware, WebSockets, background tasks and the test client. `fastapi.Request`, `fastapi.Response` and `fastapi.status` are Starlette objects re-exported.
2. **Pydantic v2**, which validates input and serializes output. Its core is written in Rust (`pydantic-core`).
3. **Type hints read at import time.** When you decorate a function, FastAPI inspects its signature once, works out where each parameter comes from (path, query, header, cookie, body or a dependency), and builds both a validator and an OpenAPI description from the same information.

```mermaid
flowchart TB
    subgraph You["Your code"]
        Sig["def get_item(item_id: int, repo: RepositoryDep) -> ItemRead"]
    end
    subgraph FastAPI["FastAPI layer"]
        Inspect["Signature inspection at import time"]
        DI["Dependency solver"]
        OA["OpenAPI generator"]
    end
    subgraph Libs["Libraries underneath"]
        Star["Starlette: routing, middleware, Request/Response"]
        Pyd["Pydantic v2: validation and serialization in Rust"]
    end
    Sig --> Inspect
    Inspect --> DI
    Inspect --> OA
    DI --> Pyd
    DI --> Star
```

The consequence is that the type hint is the contract. `item_id: int` is not a comment: a request for `/items/abc` never reaches your function, the client gets a 422 with `"type": "int_parsing"`.

How FastAPI compares with the frameworks people usually weigh it against:

| Concern | FastAPI | Flask | Django + DRF |
| --- | --- | --- | --- |
| Server interface | ASGI (async native, sync handlers run in a thread pool) | WSGI (async views run one event loop per request) | WSGI or ASGI; ORM is sync-first with async wrappers |
| Validation | Pydantic models from type hints | Extensions (marshmallow, pydantic) | DRF serializers |
| API docs | OpenAPI 3.1 generated from code, Swagger UI at `/docs` | Extensions | Extensions (drf-spectacular) |
| Dependency injection | Built in (`Depends`) | None; `g` and app context | None; class-based views and mixins |
| Batteries | Bring your own ORM, auth, admin | Bring your own | ORM, admin, auth, migrations included |
| Best fit | JSON APIs, ML model serving, I/O-heavy services | Small apps, server-rendered pages | Data-heavy products that want the admin and ORM |

### 1.2 WSGI vs. ASGI & the Event Loop

WSGI (PEP 3333) is a synchronous contract: the server calls `app(environ, start_response)` and the calling thread is busy until the response is complete. Concurrency comes from running more threads or processes, and a thread waiting 200 ms for PostgreSQL does nothing else in that time.

ASGI is the asynchronous successor. The server calls `await app(scope, receive, send)`. While your code awaits I/O, the single event-loop thread runs other requests.

```mermaid
flowchart TD
    subgraph WSGI ["WSGI (Flask, classic Django)"]
        Req1["Request 1"] --> Thread1["Thread 1: blocked during DB I/O"]
        Req2["Request 2"] --> Thread2["Thread 2: blocked during API I/O"]
        Req3["Request 3"] --> Queue["Waits for a free thread"]
    end

    subgraph ASGI ["ASGI (FastAPI, Starlette)"]
        AReq1["Request 1"] --> Loop["One event loop thread per process"]
        AReq2["Request 2"] --> Loop
        AReq3["Request 3"] --> Loop
        Loop -->|"await: yields control"| DB["PostgreSQL / Redis / HTTP APIs"]
    end
```

An ASGI application is any async callable with that signature. This file runs on its own with `uvicorn raw_asgi:app` and shows what FastAPI hides from you:

```python
# raw_asgi.py
import json


async def app(scope, receive, send):
    if scope["type"] == "lifespan":
        while True:
            message = await receive()
            if message["type"] == "lifespan.startup":
                await send({"type": "lifespan.startup.complete"})
            elif message["type"] == "lifespan.shutdown":
                await send({"type": "lifespan.shutdown.complete"})
                return

    if scope["type"] == "http":
        body = json.dumps({"path": scope["path"], "method": scope["method"]}).encode()
        await send({
            "type": "http.response.start",
            "status": 200,
            "headers": [(b"content-type", b"application/json")],
        })
        await send({"type": "http.response.body", "body": body})
```

| Piece | Role | What happens at runtime |
| :--- | :--- | :--- |
| `scope` | Connection metadata | A dict with `type` (`"http"`, `"websocket"`, `"lifespan"`), `path`, `method`, `headers` as a list of byte pairs, `query_string`, `client`, `server`, and `state`. Created once per request. |
| `receive` | Inbound event channel | `await receive()` returns `http.request` messages carrying body chunks (with `more_body`), or `http.disconnect` when the client goes away. |
| `send` | Outbound event channel | You send exactly one `http.response.start` (status and headers), then one or more `http.response.body` messages. |
| `lifespan` scope | Process start and stop | Sent once per worker process. This is how `lifespan=` in FastAPI runs your startup and shutdown code. |

```mermaid
sequenceDiagram
    participant C as Client
    participant U as Uvicorn
    participant A as ASGI app
    C->>U: POST /api/v1/items (headers + body)
    U->>A: await app(scope, receive, send)
    A->>U: await receive()
    U-->>A: http.request (body, more_body false)
    A->>U: send http.response.start (status 201, headers)
    A->>U: send http.response.body (bytes)
    U-->>C: HTTP/1.1 201 Created
```

### 1.3 Installation & First Run

FastAPI 0.162 supports Python 3.10 to 3.14. The starter needs 3.12+ because [`app/schemas.py`](./app/schemas.py) uses the PEP 695 generic syntax `class Page[T](BaseModel)`.

```bash
git clone https://github.com/TheLearningHubOrg/learn-fastapi.git
cd learn-fastapi

python -m venv .venv
source .venv/bin/activate            # Windows PowerShell: .venv\Scripts\Activate.ps1

pip install -r requirements-dev.txt  # runtime pins plus pytest, httpx2 and ruff
pytest -q                            # 27 passed

uvicorn app.main:app --reload        # development server on http://127.0.0.1:8000
```

Open `http://127.0.0.1:8000/docs` for Swagger UI. Write endpoints need the API key, which defaults to `change-me` (set `APP_API_KEY` to change it):

```bash
curl -s localhost:8000/health
# {"status":"ok","version":"1.0.0","environment":"development","uptime_seconds":3.512}

curl -s -X POST localhost:8000/api/v1/items \
  -H "Content-Type: application/json" -H "X-API-Key: change-me" \
  -d '{"title": "Async Python", "price": "30.00", "tags": ["async"], "discount_percent": 10}'
# {"id":3,"title":"Async Python",...,"price":"30.00","final_price":"27.00"}
```

There are three ways to start the server. They all end up running Uvicorn:

| Command | Comes from | Use it for |
| --- | --- | --- |
| `uvicorn app.main:app --reload` | `uvicorn` (pinned in this repo) | Development with auto-reload; the same binary runs production without `--reload`. |
| `fastapi dev app/main.py` | `fastapi-cli`, installed by `pip install "fastapi[standard]"` | Development; finds the `app` object for you and enables reload. Sets `FASTAPI_ENV=development`. |
| `fastapi run app/main.py` | `fastapi-cli` | Production defaults: no reload, listens on `0.0.0.0:8000`. |

`fastapi[standard]` also pulls in `httpx`, `jinja2`, `python-multipart`, `email-validator`, `pydantic-settings`, `pydantic-extra-types`, the OpenTelemetry SDK and the FastAPI Cloud CLI. The starter installs plain `fastapi` and lists only what it uses, which keeps the Docker image small. Note that `python-multipart` is required as soon as you use `Form()` or `UploadFile`.

To run the same image CI builds:

```bash
docker build -t learn-fastapi .
docker run --rm -p 8000:8000 -e APP_API_KEY=s3cret learn-fastapi
curl -s localhost:8000/health   # environment is "production"; /docs returns 404
```

### 1.4 Line-by-Line Breakdown of the Starter Project

```text
learn-fastapi/
├── app/
│   ├── main.py            # create_app() factory, lifespan, module-level `app`
│   ├── config.py          # Settings (pydantic-settings), APP_* environment variables
│   ├── schemas.py         # Pydantic models: ItemCreate, ItemUpdate, ItemRead, Page[T]
│   ├── repository.py      # Item dataclass and an async in-memory repository
│   ├── dependencies.py    # Depends() providers: settings, repository, pagination, API key, audit
│   ├── errors.py          # DomainError hierarchy and its exception handler
│   ├── middleware.py      # pure ASGI middleware: X-Request-ID and Server-Timing
│   └── routers/
│       ├── system.py      # GET /health, GET /runtime
│       └── items.py       # CRUD on /api/v1/items
├── tests/                 # pytest + TestClient, one fresh app per test
├── requirements.txt       # runtime pins (what the Docker image installs)
├── requirements-dev.txt   # runtime + test and lint tools
├── pyproject.toml         # project metadata, pytest and ruff configuration
└── Dockerfile             # multi-stage, non-root, uvicorn on port 8000
```

The entry point, [`app/main.py`](./app/main.py):

```python
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[dict[str, Any]]:
    settings: Settings = app.state.settings
    repository = ItemRepository()
    if settings.seed_demo_data:
        await repository.seed_demo()
    logger.info("startup complete (%s)", settings.environment)
    # Everything yielded here is copied into request.state for each request.
    yield {"repository": repository, "started_at": time.monotonic()}
    logger.info("shutdown complete")


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    app = FastAPI(
        title=settings.name,
        version=settings.version,
        lifespan=lifespan,
        # Hide the interactive docs in production; keep the schema for clients.
        docs_url=None if settings.environment == "production" else "/docs",
        redoc_url=None,
    )
    app.state.settings = settings

    # Middleware added last runs first: RequestContext wraps CORS wraps the app.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=["Content-Type", "X-API-Key", "X-Request-ID"],
        expose_headers=["X-Request-ID", "Location"],
    )
    app.add_middleware(RequestContextMiddleware)
    app.add_exception_handler(DomainError, domain_error_handler)

    app.include_router(system.router)
    app.include_router(items.router, prefix=settings.api_prefix)
    return app


app = create_app()
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `@asynccontextmanager async def lifespan` | Startup and shutdown hook | Uvicorn sends `lifespan.startup`; code before `yield` runs once per worker process before the first request is accepted. Code after `yield` runs on SIGTERM / Ctrl+C. |
| `yield {"repository": ..., "started_at": ...}` | Lifespan state | Starlette stores the dict and gives every request a shallow copy as `request.state`. The repository object is shared, the dict is not. |
| `create_app(settings=None)` | Application factory | Tests call `create_app(Settings(...))` to get an isolated app; production imports the module-level `app`. |
| `app.state.settings = settings` | App-wide storage | Available as `request.app.state.settings` in dependencies, which is how tests inject custom settings without patching globals. |
| `docs_url=None if ... "production"` | Docs toggle | Swagger UI is not mounted in production; `/openapi.json` stays for client generation. |
| `app.add_middleware(...)` | Middleware registration | Builds the stack lazily on the first request. The last one added is the outermost. |
| `add_exception_handler(DomainError, ...)` | Error mapping | Any `DomainError` raised in a handler or dependency becomes JSON with its `status_code` and `code`. |
| `include_router(items.router, prefix="/api/v1")` | Route registration | Mounts the router's operations under the prefix; the router keeps its own `prefix="/items"`, so paths become `/api/v1/items...`. |
| `app = create_app()` | Import target | `uvicorn app.main:app` imports this module and reads the `app` attribute. |

### 1.5 `async def` vs. `def`: the Event Loop and the Thread Pool

FastAPI accepts both kinds of path operation and dependency and treats them differently:

- `async def` runs **on the event loop thread**. Every `await` is a point where other requests can run. Anything that blocks without awaiting (a sync database driver, `requests.get`, `time.sleep`, heavy CPU work) freezes every request in that worker process.
- `def` is sent to a **worker thread** with `anyio.to_thread.run_sync`. The loop stays free, but AnyIO's default limiter allows 40 threads per process. The 41st concurrent sync call waits for a slot.

The starter proves it. [`app/routers/system.py`](./app/routers/system.py) has a plain `def` endpoint:

```python
@router.get("/runtime")
def runtime() -> RuntimeInfo:
    # A plain `def` handler: FastAPI runs it in a worker thread from AnyIO's
    # pool, so blocking calls here do not stall the event loop.
    return RuntimeInfo(
        python=platform.python_version(),
        handler_thread=threading.current_thread().name,
    )
```

```bash
curl -s localhost:8000/runtime
# {"python":"3.13.14","handler_thread":"AnyIO worker thread"}
```

```mermaid
flowchart TD
    Req["Incoming request"] --> Kind{"Handler declared as?"}
    Kind -->|"async def"| Loop["Run on the event loop thread"]
    Kind -->|"def"| Pool["anyio.to_thread.run_sync: worker thread"]
    Loop --> Await{"Awaits non-blocking I/O?"}
    Await -->|"yes"| Good["Other requests run during the wait"]
    Await -->|"no, calls blocking code"| Bad["Whole worker process stalls"]
    Pool --> Limit{"Fewer than 40 sync calls in flight?"}
    Limit -->|"yes"| Run["Runs immediately"]
    Limit -->|"no"| Wait["Queues for a thread token"]
```

What to do with code that blocks, by case:

```python
import asyncio
import time

import httpx
from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool

app = FastAPI()
client = httpx.AsyncClient(timeout=5)


@app.get("/bad")
async def bad() -> dict[str, str]:
    time.sleep(1)  # blocks the event loop: every other request waits 1 s
    return {"ok": "no"}


@app.get("/async-io")
async def async_io() -> dict[str, int]:
    response = await client.get("https://example.org")  # yields while waiting
    return {"status": response.status_code}


@app.get("/sync-library")
async def sync_library() -> dict[str, str]:
    # A blocking SDK inside an async handler: push that one call to a thread.
    result = await run_in_threadpool(legacy_sdk_call, "arg")
    return {"result": result}


@app.get("/sleep")
async def sleep() -> dict[str, str]:
    await asyncio.sleep(1)  # non-blocking: the loop serves others meanwhile
    return {"ok": "yes"}


def legacy_sdk_call(arg: str) -> str:
    time.sleep(0.2)
    return arg.upper()
```

| You have | Declare the handler as | Why |
| --- | --- | --- |
| Only awaitable I/O (asyncpg, httpx.AsyncClient, redis.asyncio) | `async def` | No thread hop, highest concurrency. |
| Only blocking I/O (psycopg2, `requests`, boto3) | `def` | FastAPI moves it to a thread for you. |
| Mostly async plus one blocking call | `async def` + `await run_in_threadpool(fn, ...)` | Keeps the async path, isolates the blocking part. |
| CPU-heavy work over ~50 ms (image resize, model inference without a native async API) | A process pool, a task queue, or a separate service | Threads do not run Python bytecode in parallel on the default GIL build. |

Ruff's `ASYNC` rules, enabled in [`pyproject.toml`](./pyproject.toml), flag `time.sleep`, `open()` and blocking HTTP calls inside `async def`.

### 1.6 The Request Lifecycle and Middleware

Every request goes through the same layers. Knowing the order tells you where an error is caught, which headers a middleware can see, and why an exception handler did not fire.

```mermaid
flowchart TD
    A["ServerErrorMiddleware: last-chance 500 handler"] --> B["User middleware, outermost first"]
    B --> C["ExceptionMiddleware: HTTPException and add_exception_handler handlers"]
    C --> D["Router: match path, then method (404 / 405)"]
    D --> E["Solve dependencies, validate path, query, header, cookie, body"]
    E -->|"invalid"| V["RequestValidationError -> 422"]
    E --> F["Run path operation"]
    F --> G["Validate and serialize the return value"]
    G --> H["Response sent"]
    H --> I["yield-dependency teardown (scope request), BackgroundTasks"]
```

`app.add_middleware` inserts at the front of the list, so the **last middleware added is the outermost**. In the starter, `RequestContextMiddleware` is added after `CORSMiddleware`, so it sees every request first and every response last, including CORS preflight responses.

The starter's middleware is written against raw ASGI rather than `BaseHTTPMiddleware`:

```python
class RequestContextMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        incoming = dict(scope["headers"]).get(b"x-request-id", b"").decode("latin-1")
        # Never echo arbitrary client input into a response header.
        request_id = incoming if _SAFE_ID.match(incoming) else uuid.uuid4().hex
        started = time.perf_counter()

        async def send_with_headers(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                headers["x-request-id"] = request_id
                elapsed_ms = (time.perf_counter() - started) * 1000
                headers["server-timing"] = f"app;dur={elapsed_ms:.1f}"
            await send(message)

        await self.app(scope, receive, send_with_headers)
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `scope["type"] != "http"` | Pass-through | Lifespan and WebSocket scopes go straight to the inner app untouched. |
| `dict(scope["headers"])` | Header lookup | ASGI headers are lowercase byte pairs; HTTP header names are case-insensitive, servers lowercase them. |
| `_SAFE_ID.match(incoming)` | Input hygiene | Only `[A-Za-z0-9-]{1,64}` is echoed. Anything else is replaced, so a client cannot inject odd bytes into logs or response headers. |
| `send_with_headers` | Wrapping `send` | The middleware intercepts `http.response.start` and adds headers before the status line goes out. Body chunks pass through unbuffered. |
| `MutableHeaders(scope=message)` | Header editing | Edits the `headers` list inside the message in place. |

`@app.middleware("http")` (built on `BaseHTTPMiddleware`) is shorter, and fine for logging, but it wraps the response in a stream and runs the downstream app in a separate task. That costs throughput and has historically caused surprises with `contextvars` and streaming. Use pure ASGI for anything on the hot path.

```python
# The decorator style, for comparison
@app.middleware("http")
async def add_timing(request: Request, call_next):
    started = time.perf_counter()
    response = await call_next(request)
    response.headers["server-timing"] = f"app;dur={(time.perf_counter() - started) * 1000:.1f}"
    return response
```

### 1.7 Lifespan: Startup, Shutdown and Shared State

Long-lived resources (connection pools, HTTP clients, ML models, caches) belong in the lifespan. One async context manager replaces the old `@app.on_event("startup")` / `("shutdown")` pair, which is deprecated.

```python
import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import TypedDict

import httpx
from fastapi import FastAPI, Request

logger = logging.getLogger("app")


class State(TypedDict):
    http: httpx.AsyncClient


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[State]:
    async with httpx.AsyncClient(timeout=5) as http:   # opened once per worker
        logger.info("startup: HTTP client ready")
        yield {"http": http}
    logger.info("shutdown: HTTP client closed")          # runs after the last request


app = FastAPI(lifespan=lifespan)


@app.get("/upstream")
async def upstream(request: Request) -> dict[str, int]:
    response = await request.state.http.get("https://example.org")
    return {"status": response.status_code}
```

```mermaid
sequenceDiagram
    participant U as Uvicorn worker
    participant L as lifespan()
    participant R as Requests
    U->>L: lifespan.startup
    L->>L: open pools and clients (code before yield)
    L-->>U: startup.complete, state dict
    U->>R: serve requests (request.state = copy of state)
    U->>L: lifespan.shutdown (SIGTERM)
    L->>L: close pools (code after yield)
    L-->>U: shutdown.complete
```

Rules that follow from the design:

- **Per process, not per app.** With `--workers 4`, the lifespan runs four times and you get four pools. Size pools with that in mind (Stage 4).
- **A failure before `yield` aborts startup.** Uvicorn logs the exception and exits; the container restarts. That is what you want when the database is unreachable at boot.
- **Lifespan state vs. `app.state`.** Lifespan state is created by the server per run and copied into each request; `app.state` is a plain attribute bag on the application object. The starter uses `app.state` for configuration known before startup and lifespan state for resources created during startup.
- **Tests must enter the lifespan.** `TestClient(app)` alone does not run it; `with TestClient(app) as client:` does. Forgetting this gives `AttributeError: 'State' object has no attribute 'repository'`.

### 1.8 Automatic OpenAPI & Interactive Docs

FastAPI builds an OpenAPI 3.1.0 document from your routes, parameters, models and declared responses. It is served at `/openapi.json`, with Swagger UI at `/docs` and ReDoc at `/redoc` unless you turn them off.

```python
router = APIRouter(
    prefix="/items",
    tags=["items"],                                    # groups operations in /docs
    responses={404: {"model": ErrorResponse, "description": "Item not found"}},
)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    dependencies=WriteGuard,
    responses={409: {"model": ErrorResponse, "description": "Duplicate title"}},
)
async def create_item(payload: ItemCreate, repo: RepositoryDep, audit: AuditDep) -> ItemRead: ...
```

What ends up in the schema and where it comes from:

| In the code | In OpenAPI |
| --- | --- |
| Return annotation `-> ItemRead` or `response_model=` | `responses.200.content.application/json.schema` |
| `status_code=201` | The success response is listed under `201` |
| `responses={409: {"model": ErrorResponse}}` | Extra documented responses |
| `Path(ge=1, description=...)`, `Query(min_length=2)` | Parameter schema with `minimum`, `minLength`, description |
| `Security(APIKeyHeader(name="X-API-Key"))` | `components.securitySchemes` and an "Authorize" button in Swagger UI |
| Generic `Page[ItemRead]` | A component named `Page_ItemRead_` |
| Model docstrings and `Field(description=...)` | Schema descriptions |

Practical uses of the schema:

```bash
# Snapshot the contract in CI and fail on unreviewed changes
python -c "import json; from app.main import app; print(json.dumps(app.openapi(), indent=2, sort_keys=True))" > openapi.json
git diff --exit-code openapi.json

# Generate a typed TypeScript client for a frontend
npx @hey-api/openapi-ts -i http://localhost:8000/openapi.json -o src/client
```

Generated docs are part of your attack surface. The starter hides Swagger UI in production but keeps `/openapi.json`; if your API is private, set `openapi_url=None` as well, or protect it with a dependency on a custom route.

### 1.9 Pitfalls

| Pitfall | Symptom | Fix |
| --- | --- | --- |
| Blocking call (`time.sleep`, `requests.get`, a sync DB driver) inside `async def` | p99 latency jumps for every endpoint under load; one slow request stalls unrelated ones | Use an async client, declare the handler `def`, or wrap the call with `run_in_threadpool`. Enable Ruff `ASYNC` rules. |
| Many slow `def` handlers at once | Requests queue although CPU is idle; the 41st concurrent sync call waits | Make the I/O async, or raise the limiter in the lifespan: `anyio.to_thread.current_default_thread_limiter().total_tokens = 100`. |
| `uvicorn main:app` run from the wrong directory | `ERROR: Error loading ASGI app. Could not import module "main".` | Use the dotted path from the project root: `uvicorn app.main:app`. |
| Binding to `127.0.0.1` inside a container | Container runs, `curl` from the host gets `Connection reset` / empty reply | Pass `--host 0.0.0.0` (the Dockerfile does). |
| `--reload` in production | High CPU from file watching; restarts when log files change | Only use `--reload` / `fastapi dev` locally. |
| Using `@app.on_event("startup")` in new code | `DeprecationWarning: on_event is deprecated, use lifespan event handlers instead.` | Move the code into a `lifespan` context manager. |
| Test without entering the lifespan | `AttributeError: 'State' object has no attribute 'repository'` | `with TestClient(app) as client:` |
| `@app.middleware("http")` that reads `await request.body()` | Downstream handler hangs or sees an empty body in some versions; streaming responses get buffered | Write pure ASGI middleware, or read the body in a dependency instead. |
| Middleware order assumed top-down | CORS headers missing on errors, request ID missing on preflight responses | Remember: last `add_middleware` call is outermost. Add CORS before the middleware that must wrap it. |

### 1.10 Best Practices

- **Use an app factory (`create_app`)**: tests get isolated apps and settings without monkeypatching module globals.
- **Default to `async def`, but only with async libraries**: the gain comes from awaiting, not from the keyword.
- **Put pools and clients in the lifespan**: one per worker, closed cleanly on shutdown, never created per request.
- **Keep middleware pure ASGI on hot paths**: no buffering, no extra task per request.
- **Treat `/openapi.json` as a contract**: snapshot it in CI so breaking changes are reviewed.
- **Pin dependencies exactly**: FastAPI's minor releases can change behaviour (see [V.5](#v5-deprecations--breaking-changes)).
- **Never run `--reload` or `fastapi dev` in a container you deploy**: use `uvicorn app.main:app --host 0.0.0.0` or `fastapi run`.

### 1.11 Hands-on Exercise

Delete the body of `RequestContextMiddleware.__call__` in [`app/middleware.py`](./app/middleware.py) and write it again from the description in [1.6](#16-the-request-lifecycle-and-middleware): echo a safe `X-Request-ID` or generate a 32-character hex one, and add `Server-Timing: app;dur=<ms>`.

Expected result:

```bash
pytest -q tests/test_system.py
# 6 passed

curl -si localhost:8000/health -H "X-Request-ID: trace-123" | grep -iE "x-request-id|server-timing"
# x-request-id: trace-123
# server-timing: app;dur=0.4
```

Stretch: add a `GET /slow-sync` (`def`, `time.sleep(1)`) and a `GET /slow-async` (`async def`, `time.sleep(1)`), fire 20 concurrent requests at each with `xargs -P 20 -n 1 curl -s -o /dev/null`, and explain the difference in total time. The reference solution is the file in the repo and the assertions in [`tests/test_system.py`](./tests/test_system.py).

[Back to top ⤴️](#-table-of-contents)

---

## 2. Stage 2: Path Operations, Parameters & Pydantic v2

This stage covers everything between the raw HTTP request and the typed arguments your function receives, and between the object you return and the JSON the client sees. It assumes Stage 1. At the end you can design create, update and read schemas, constrain every input, produce consistent error bodies and explain what Pydantic does at each step.

```mermaid
flowchart LR
    Raw["Raw request: path, query string, headers, cookies, body bytes"] --> Split["FastAPI splits inputs by parameter source"]
    Split --> V["Pydantic validators (Rust core)"]
    V -->|"errors"| E422["422 with a list of errors"]
    V -->|"typed values"| H["Path operation"]
    H --> Out["Return value"]
    Out --> RM["Validate against return type / response_model"]
    RM --> JSON["Serialize to JSON in Rust"]
```

### 2.1 Path Operations and Routers

A *path operation* is a function bound to one HTTP method and path. Decorators exist for `get`, `post`, `put`, `patch`, `delete`, `head`, `options` and `trace`, plus `api_route(methods=[...])`.

Group operations with `APIRouter` and mount them with `include_router`. A router can set its own `prefix`, `tags`, `dependencies` and documented `responses`, and those combine with whatever the app adds when it includes the router.

```python
# app/routers/items.py
router = APIRouter(
    prefix="/items",
    tags=["items"],
    responses={404: {"model": ErrorResponse, "description": "Item not found"}},
)

ItemId = Annotated[int, Path(ge=1, description="Numeric item id")]
WriteGuard = [Depends(require_api_key)]


@router.get("")
async def list_items(repo: RepositoryDep, page: PaginationDep) -> Page[ItemRead]: ...


@router.get("/{item_id}")
async def get_item(item_id: ItemId, repo: RepositoryDep) -> ItemRead:
    return ItemRead.model_validate(await repo.get(item_id))


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=WriteGuard)
async def delete_item(item_id: ItemId, repo: RepositoryDep, audit: AuditDep) -> None:
    await repo.delete(item_id)
    audit.append(f"deleted item {item_id}")


# app/main.py
app.include_router(items.router, prefix=settings.api_prefix)   # -> /api/v1/items
```

```mermaid
flowchart TD
    App["FastAPI app"] -->|"include_router(prefix=/api/v1)"| Items["items.router (prefix=/items, tags=items)"]
    App --> System["system.router (tags=system)"]
    Items --> L["GET /api/v1/items"]
    Items --> G["GET /api/v1/items/{item_id}"]
    Items --> P["POST /api/v1/items + require_api_key"]
    Items --> D["DELETE /api/v1/items/{item_id} + require_api_key"]
    System --> H["GET /health"]
    System --> R["GET /runtime"]
```

Status codes and return types:

| Situation | Write | Result |
| --- | --- | --- |
| Normal read | `-> ItemRead` | 200, body validated and serialized from `ItemRead` |
| Creation | `status_code=201` and set `Location` | 201 |
| No body | `status_code=204`, `-> None` | 204 with an empty body |
| Return a different status at runtime | Declare `response: Response` and set `response.status_code` | Same model, different code |
| Full control (files, redirects, custom headers) | `return Response(...)` / `RedirectResponse(...)` | Bypasses `response_model` validation |

Routes are matched in registration order, first match wins. A fixed path must be declared before a parameterized one that would also match it:

```python
@app.get("/users/{user_id}")
async def by_id(user_id: int) -> dict[str, int]: ...


@app.get("/users/me")  # never reached: /users/{user_id} matches first and "me" fails int parsing -> 422
async def me() -> dict[str, bool]: ...
```

Since 0.137 the router keeps included routers as a tree instead of copying every route into the app. Code that iterated `app.router.routes` to find operations should use `fastapi.routing.iter_route_contexts()`.

### 2.2 Path, Query, Header and Cookie Parameters

FastAPI decides where each parameter comes from by looking at its name, type and marker:

```mermaid
flowchart TD
    P["Function parameter"] --> Dep{"Annotated with Depends / Security?"}
    Dep -->|"yes"| D["Dependency: resolved, not read from the request"]
    Dep -->|"no"| Special{"Type is Request, Response, BackgroundTasks, WebSocket?"}
    Special -->|"yes"| S["Injected framework object"]
    Special -->|"no"| Marker{"Explicit Path / Query / Header / Cookie / Body / Form / File?"}
    Marker -->|"yes"| M["That source"]
    Marker -->|"no"| InPath{"Name appears in the path template?"}
    InPath -->|"yes"| PP["Path parameter"]
    InPath -->|"no"| Model{"Pydantic model, dataclass or other complex type?"}
    Model -->|"yes"| Body["JSON body"]
    Model -->|"no"| Q["Query parameter"]
```

Use `Annotated` for every parameter. It keeps the default value a real Python default, lets you reuse the type (`ItemId` above), and is the style FastAPI's docs use.

```python
from typing import Annotated, Literal

from fastapi import Cookie, FastAPI, Header, Path, Query

app = FastAPI()


@app.get("/stores/{store_id}/products")
async def list_products(
    store_id: Annotated[int, Path(ge=1)],
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    tags: Annotated[list[str], Query()] = [],           # ?tags=a&tags=b -> ["a", "b"]
    sort: Annotated[Literal["new", "price"], Query()] = "new",
    x_tenant: Annotated[str | None, Header()] = None,    # reads the "x-tenant" header
    session: Annotated[str | None, Cookie()] = None,
) -> dict[str, object]:
    return {"store": store_id, "q": q, "tags": tags, "sort": sort, "tenant": x_tenant, "session": session}
```

| Declaration | Request | Value |
| --- | --- | --- |
| `store_id: Annotated[int, Path(ge=1)]` | `/stores/0/products` | 422, `greater_than_equal` |
| `tags: Annotated[list[str], Query()] = []` | `?tags=a&tags=b` | `["a", "b"]`. Without `Query()`, a `list` would be read from the body. |
| `x_tenant: Annotated[str \| None, Header()]` | `X-Tenant: t1` | `"t1"`. Underscores become hyphens; use `convert_underscores=False` to stop that. |
| `sort: Literal["new", "price"]` | `?sort=old` | 422, `literal_error`, and an `enum` in OpenAPI |
| `q: ... = None` | no `q` | `None`. A parameter without a default is required. |
| `Query(alias="page-size")` | `?page-size=10` | Lets the URL use a name that is not a Python identifier. |

When several query parameters always travel together, group them in a model. Since 0.157 you can combine several such models in one operation:

```python
from pydantic import BaseModel, ConfigDict, Field


class Filters(BaseModel):
    model_config = ConfigDict(extra="forbid")   # ?bogus=1 -> 422 instead of being ignored

    tag: str | None = None
    sort: Literal["new", "price"] = "new"
    limit: int = Field(20, ge=1, le=100)


@app.get("/search")
async def search(filters: Annotated[Filters, Query()]) -> Filters:
    return filters
# GET /search?tag=a&limit=5 -> {"tag": "a", "sort": "new", "limit": 5}
```

The starter uses a class dependency (`Pagination`) instead of a query model for `limit`/`offset` because it also needs a setting (`max_page_size`). Stage 3 covers that.

### 2.3 How Pydantic v2 Validates: the Rust Core

Pydantic v2 split the library in two. `pydantic` (Python) reads your class, type hints and `Field()` metadata and compiles them, once, into a *core schema*. `pydantic-core` (Rust, via PyO3) turns that schema into a tree of validators and serializers and does all the per-request work. The Pydantic team reports v2 as several times to tens of times faster than v1, depending on the model.

```mermaid
flowchart LR
    Class["class ItemCreate(BaseModel)"] -->|"class creation"| CS["Core schema (dict tree)"]
    CS --> SV["SchemaValidator (Rust)"]
    CS --> SS["SchemaSerializer (Rust)"]
    Bytes["JSON bytes"] -->|"model_validate_json"| SV
    Dict["dict / object"] -->|"model_validate"| SV
    SV --> Inst["Model instance"]
    Inst -->|"model_dump / model_dump_json"| SS
    SS --> Out["dict or JSON bytes"]
```

What this means in practice:

- **Model creation is the expensive step.** Building the schema for a large model takes milliseconds. Define models at module level, not inside functions or per request.
- **Parse JSON straight into the model.** `Model.model_validate_json(raw)` parses and validates in one Rust pass; `Model.model_validate(json.loads(raw))` builds a Python dict first.
- **Validators written in Python cost Python time.** `@field_validator` functions are called from Rust, but the body runs in the interpreter. Prefer declarative constraints (`Field(gt=0)`, `StringConstraints`) where they fit.

**Lax vs. strict mode.** By default Pydantic coerces obvious representations: `"5"` becomes `5`, `"yes"` becomes `True`, `5.0` becomes `5`, but `5.5` is rejected for an `int` (`int_from_float`). Strict mode accepts only the exact type.

```python
from pydantic import BaseModel, ConfigDict, ValidationError


class Lax(BaseModel):
    n: int
    flag: bool


class Strict(BaseModel):
    model_config = ConfigDict(strict=True)
    n: int


print(Lax.model_validate({"n": "5", "flag": "yes"}))   # n=5 flag=True
try:
    Strict.model_validate({"n": "5"})
except ValidationError as exc:
    print(exc.errors()[0]["type"])                       # int_type
print(Strict.model_validate_json('{"n": 5}'))           # n=5
```

| Input for `n: int` | Lax (default) | Strict |
| --- | --- | --- |
| `5` | `5` | `5` |
| `"5"` | `5` | `int_type` error (from Python); JSON string `"5"` also rejected |
| `5.0` | `5` | error |
| `5.5` | `int_from_float` error | error |
| `True` | `1` | error |

Query strings and headers are always strings, so FastAPI validates them in lax mode; making a query parameter strict would reject every number. Strict mode is useful for JSON bodies that come from other services you control.

### 2.4 Request and Response Schemas

Use different models for different directions. The client should not send `id` or `created_at`; the server should not leak internal fields. The starter's [`app/schemas.py`](./app/schemas.py) defines three item models:

```python
class ItemCreate(BaseModel):
    """Body of POST /items. Unknown fields are rejected, not silently dropped."""

    model_config = ConfigDict(extra="forbid")

    title: Title
    description: str | None = Field(default=None, max_length=500)
    price: Price
    tags: list[Tag] = Field(default_factory=list, max_length=5)
    discount_percent: Discount = 0

    @field_validator("tags")
    @classmethod
    def dedupe_tags(cls, tags: list[str]) -> list[str]:
        # dict.fromkeys keeps the first occurrence and the original order.
        return list(dict.fromkeys(tags))


class ItemUpdate(BaseModel):
    """Body of PATCH /items/{id}. Every field is optional; at least one is required."""

    model_config = ConfigDict(extra="forbid")

    title: Title | None = None
    description: str | None = Field(default=None, max_length=500)
    price: Price | None = None
    tags: list[Tag] | None = Field(default=None, max_length=5)
    discount_percent: Discount | None = None

    @model_validator(mode="after")
    def require_one_field(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("send at least one field to update")
        return self


class ItemRead(BaseModel):
    """Response shape. from_attributes lets it read the domain dataclass directly."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    price: Decimal
    tags: list[str]
    discount_percent: int
    created_at: datetime
    updated_at: datetime

    @computed_field  # type: ignore[prop-decorator]
    @property
    def final_price(self) -> Decimal:
        factor = Decimal(100 - self.discount_percent) / Decimal(100)
        return (self.price * factor).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
```

| Model | Direction | Key settings | Why |
| --- | --- | --- | --- |
| `ItemCreate` | Request body (POST) | `extra="forbid"`, required `title` and `price` | A typo like `"pirce"` is a 422, not a silently missing field. |
| `ItemUpdate` | Request body (PATCH) | All fields optional, `model_fields_set` check | Distinguishes "not sent" from "sent as null". |
| `ItemRead` | Response | `from_attributes=True`, `computed_field` | Reads the `Item` dataclass; adds derived `final_price`. |
| `Item` (dataclass in `repository.py`) | Storage | Plain dataclass with `slots=True` | The storage layer is not tied to the HTTP contract. |

**The return type filters output.** FastAPI validates what you return against the declared type, so fields not on the response model are dropped. That is a security feature: even if you return the database object, `hashed_password` does not leave the server.

```python
class UserPublic(BaseModel):
    id: int
    email: str


class UserInDB(UserPublic):
    hashed_password: str


@app.get("/me")
async def me() -> UserPublic:
    return UserInDB(id=1, email="a@b.c", hashed_password="secret")
# -> {"id": 1, "email": "a@b.c"}
```

The user model from the original version of this guide, updated for current Pydantic. `EmailStr` needs the `email-validator` package (`pip install "pydantic[email]"`):

```python
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserBase(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=100)
    is_active: bool = True


class UserCreate(UserBase):
    password: str = Field(min_length=12, max_length=128)

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, v: str) -> str:
        if not any(c.isupper() for c in v):
            raise ValueError("password must contain an uppercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("password must contain a digit")
        return v


class UserResponse(UserBase):
    id: UUID
    created_at: datetime

    # Read attributes from ORM objects (SQLAlchemy rows) instead of dict keys.
    model_config = ConfigDict(from_attributes=True)
```

`class Config: orm_mode = True` is the Pydantic v1 spelling and no longer works with current FastAPI.

### 2.5 Constrained and Reusable Types with `Annotated`

Constraints that you repeat belong in a named type. Pydantic reads metadata from `Annotated[...]`, and type checkers still see the base type.

```python
_TAG = re.compile(r"[a-z0-9-]{1,20}")


def _check_tag(value: str) -> str:
    if not _TAG.fullmatch(value):
        raise ValueError("tags use lowercase letters, digits and '-', max 20 characters")
    return value


Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
# StringConstraints checks `pattern` before it applies `to_lower`, so "Async"
# would fail a lowercase pattern. Normalise first, then validate afterwards.
Tag = Annotated[
    str,
    StringConstraints(strip_whitespace=True, to_lower=True),
    AfterValidator(_check_tag),
]
Price = Annotated[Decimal, Field(gt=0, max_digits=8, decimal_places=2)]
Discount = Annotated[int, Field(ge=0, le=90)]
```

The comment on `Tag` records a real bug found while writing the starter: with `StringConstraints(to_lower=True, pattern=r"^[a-z0-9-]{1,20}$")`, the input `"Async"` fails with `string_pattern_mismatch` because the pattern is tested on the original string. Putting the check in an `AfterValidator` makes the order explicit.

Where each kind of validator runs:

```mermaid
flowchart LR
    In["Raw input"] --> B["BeforeValidator / mode=before: sees raw value"]
    B --> Core["Type coercion + Field / StringConstraints constraints"]
    Core --> A["AfterValidator / field_validator: sees typed value"]
    A --> MV["model_validator mode=after: sees the whole model"]
    MV --> Inst["Instance"]
```

| Tool | Runs | Use for |
| --- | --- | --- |
| `Field(gt=0, max_length=5, ...)` | In Rust, during type validation | Numeric bounds, length, decimal places, defaults, aliases, docs. |
| `StringConstraints(...)` | In Rust | Strip, lowercase, uppercase, length, pattern. |
| `BeforeValidator(fn)` | Before type coercion | Accepting alternative input formats (`"a,b,c"` → list). |
| `AfterValidator(fn)` | After coercion | Rules that need the typed value. |
| `PlainValidator(fn)` | Instead of Pydantic's validation | Full control; you own all checks. |
| `WrapValidator(fn)` | Around Pydantic's validation | Fallbacks and error rewriting. |

Why `Decimal` for money: `0.1 + 0.2 == 0.30000000000000004` in floats. With `Decimal` and `decimal_places=2`, `"1.001"` is rejected (`decimal_max_places`) and arithmetic stays exact.

### 2.6 Field and Model Validators

`@field_validator` checks one field (or several listed fields); `@model_validator` checks the whole object, which is the only place to express rules that span fields.

```python
from datetime import date
from typing import Self

from pydantic import BaseModel, field_validator, model_validator
from pydantic_core import PydanticCustomError


class Booking(BaseModel):
    sku: str
    start: date
    end: date

    @field_validator("sku")
    @classmethod
    def sku_format(cls, value: str) -> str:
        if not value.startswith("SKU-"):
            # A custom error type that clients can branch on.
            raise PydanticCustomError("sku_format", "SKU must start with SKU- (got {value})", {"value": value})
        return value

    @model_validator(mode="after")
    def end_after_start(self) -> Self:
        if self.end <= self.start:
            raise ValueError("end must be after start")
        return self
```

| Raise | Error `type` in the 422 body | Message |
| --- | --- | --- |
| `ValueError("x")` | `value_error` | `"Value error, x"` |
| `AssertionError` from `assert` | `assertion_error` | Avoid: `python -O` strips asserts. |
| `PydanticCustomError("sku_format", "...")` | `sku_format` | Your template, formatted with the context dict. |

The starter's `ItemUpdate.require_one_field` is a `mode="after"` model validator. `model_fields_set` contains only the names the client actually sent, so `{}` is rejected:

```json
{"detail": [{"type": "value_error", "loc": ["body"], "msg": "Value error, send at least one field to update", "input": {}, "ctx": {"error": {}}}]}
```

### 2.7 Serialization: `model_dump`, `exclude_unset` and Computed Fields

Pydantic has two output modes. `mode="python"` keeps Python objects; `mode="json"` (and `model_dump_json`) produces JSON-safe values.

```python
from datetime import UTC, datetime
from decimal import Decimal

from pydantic import BaseModel


class M(BaseModel):
    p: Decimal
    t: datetime


m = M(p=Decimal("1.10"), t=datetime(2026, 1, 1, tzinfo=UTC))
m.model_dump()             # {'p': Decimal('1.10'), 't': datetime.datetime(2026, 1, 1, 0, 0, tzinfo=...utc)}
m.model_dump(mode="json")  # {'p': '1.10', 't': '2026-01-01T00:00:00Z'}
m.model_dump_json()        # '{"p":"1.10","t":"2026-01-01T00:00:00Z"}'
```

Two consequences show up in the starter's tests:

- `Decimal` is serialized as a **string** (`"price": "49.99"`), which keeps precision across languages. If clients need numbers, annotate with `Annotated[Decimal, PlainSerializer(float, return_type=float)]` and accept the precision loss knowingly.
- Timezone-aware UTC datetimes come out with a `Z` suffix. Naive datetimes come out without an offset, and clients will guess the zone. Always create them with `datetime.now(UTC)`; `datetime.utcnow()` is deprecated since Python 3.12 and returns a naive value.

**PATCH needs `exclude_unset`.** The repository applies only what the client sent:

```python
async def update(self, item_id: int, patch: ItemUpdate) -> Item:
    async with self._lock:
        item = await self.get(item_id)
        # exclude_unset: only fields the client actually sent are applied.
        changes = patch.model_dump(exclude_unset=True)
        if "title" in changes and changes["title"] != item.title:
            self._ensure_unique_title(changes["title"])
        for name, value in changes.items():
            setattr(item, name, value)
        item.updated_at = _now()
        return item
```

| Dump option | Drops | Use for |
| --- | --- | --- |
| `exclude_unset=True` | Fields the client did not send | PATCH semantics |
| `exclude_defaults=True` | Fields equal to their default | Compact payloads |
| `exclude_none=True` | Fields whose value is `None` | APIs where `null` and "absent" mean the same thing |
| `by_alias=True` | Uses `alias` / `serialization_alias` names | camelCase JSON with snake_case Python |
| `include` / `exclude` | Named fields | One-off projections |

`@computed_field` adds a read-only value to both the output and the OpenAPI schema. `final_price` in `ItemRead` is computed from `price` and `discount_percent` every time the model is serialized; clients cannot send it.

Since FastAPI 0.130, declaring the return type is also the fast path: the response is serialized by Pydantic in Rust. Returning a bare `dict` from an untyped function goes through the slower Python encoder and documents nothing.

### 2.8 Validation Errors and Error Responses

When input fails validation FastAPI raises `RequestValidationError` and returns 422 with every error, not just the first:

```bash
curl -s -X POST localhost:8000/api/v1/items -H "Content-Type: application/json" -H "X-API-Key: change-me" \
  -d '{"title": "", "price": "0", "colour": 1}'
```

```json
{
  "detail": [
    {"type": "string_too_short", "loc": ["body", "title"], "msg": "String should have at least 1 character", "input": "", "ctx": {"min_length": 1}},
    {"type": "greater_than", "loc": ["body", "price"], "msg": "Input should be greater than 0", "input": "0", "ctx": {"gt": 0}},
    {"type": "extra_forbidden", "loc": ["body", "colour"], "msg": "Extra inputs are not permitted", "input": 1}
  ]
}
```

| Key | Meaning | Stable? |
| --- | --- | --- |
| `type` | Machine-readable error code (`missing`, `int_parsing`, `greater_than`, your custom types) | Yes, branch on this |
| `loc` | Where: first element is the source (`body`, `query`, `path`, `header`, `cookie`), then field names and list indexes | Yes |
| `msg` | Human-readable English | No, may change between Pydantic releases |
| `input` | The value that failed | Remove it if inputs can contain secrets |
| `ctx` | Constraint values | Yes |

The starter maps business errors separately from validation errors. Repository code raises `DomainError` subclasses, and one handler formats them:

```python
class DomainError(Exception):
    status_code = status.HTTP_400_BAD_REQUEST
    code = "domain_error"

    def __init__(self, detail: str) -> None:
        super().__init__(detail)
        self.detail = detail


class ItemNotFoundError(DomainError):
    status_code = status.HTTP_404_NOT_FOUND
    code = "item_not_found"


class DuplicateTitleError(DomainError):
    status_code = status.HTTP_409_CONFLICT
    code = "duplicate_title"


async def domain_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, DomainError)
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail, "code": exc.code})
```

To change the 422 format for the whole app (for example to match an existing API style), override the handler. Keep the `type` codes so clients can still branch:

```python
from fastapi.exceptions import RequestValidationError


@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    errors = [
        {"field": ".".join(str(p) for p in err["loc"][1:]), "type": err["type"], "message": err["msg"]}
        for err in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"errors": errors})
```

| Raise | When | Result |
| --- | --- | --- |
| `HTTPException(status_code, detail, headers)` | HTTP-level decisions in the web layer (auth failures, rate limits) | `{"detail": ...}` with that status |
| A domain exception + `add_exception_handler` | Business rules raised from services or repositories | Your format; the domain code stays free of HTTP imports |
| Nothing; let validation fail | Bad input shape | 422 |
| An unhandled exception | Bugs | 500 from `ServerErrorMiddleware`; full traceback in logs, generic body to the client |

### 2.9 Request Bodies: Multiple Bodies, `null` and Content-Type

A single Pydantic model parameter is the whole body. With two or more body parameters, or `Body(embed=True)`, FastAPI expects an object keyed by parameter name:

```python
@app.post("/orders")
async def create_order(order: OrderIn, note: Annotated[str, Body(max_length=200)]) -> OrderOut: ...
# body: {"order": {...}, "note": "leave at door"}
```

Three body rules changed recently and catch upgraders:

1. **Content-Type is required for JSON** (0.132). A body with no `Content-Type` is not parsed as JSON. The starter's test sends one without the header and gets 422 `model_attributes_type`.
2. **`null` is not "omitted"** (0.151). For individual `Body` parameters, `null` validates as `None`; a non-nullable field with a default rejects it. For fields inside a Pydantic model, `{"note": null}` gives `None` and `{}` gives the default, as it always did.
3. **Empty file inputs are missing** (0.150). A browser form with no file selected no longer produces a zero-byte `UploadFile`.

```mermaid
sequenceDiagram
    participant C as Client
    participant F as FastAPI
    participant P as Pydantic
    C->>F: POST /items, Content-Type: application/json
    F->>F: Content-Type present and JSON? (strict_content_type)
    F->>P: validate body bytes against ItemCreate
    P-->>F: ItemCreate instance or list of errors
    F-->>C: 422 with all errors (if any)
    F->>F: call create_item(payload=ItemCreate)
```

### 2.10 Pitfalls

| Pitfall | Symptom | Fix |
| --- | --- | --- |
| `/users/me` declared after `/users/{user_id}` | `GET /users/me` returns 422 `int_parsing` | Declare fixed paths first. |
| `list[str]` query parameter without `Query()` | FastAPI expects the list in the JSON body; the query string is ignored | `tags: Annotated[list[str], Query()] = []` |
| Pattern plus `to_lower` in one `StringConstraints` | `"Async"` fails `string_pattern_mismatch` | Lowercase in `StringConstraints`, check the pattern in an `AfterValidator`. |
| No `extra="forbid"` on request models | Misspelled fields are silently ignored and defaults are used | `model_config = ConfigDict(extra="forbid")` |
| PATCH implemented with `model_dump()` | Fields the client did not send are reset to `None` | `model_dump(exclude_unset=True)` |
| `float` for money | `0.1 * 3` gives `0.30000000000000004` | `Decimal` with `max_digits` / `decimal_places`. |
| Expecting `Decimal` as a JSON number | Client receives `"price": "49.99"` | Document it, or add a `PlainSerializer(float)`. |
| `datetime.utcnow()` | `DeprecationWarning` on Python 3.12+, and no `Z` in output | `datetime.now(UTC)` |
| Pydantic v1 syntax (`class Config`, `orm_mode`, `.dict()`, `@validator`) | `PydanticDeprecatedSince20` warnings or `ImportError` for `pydantic.v1` on FastAPI 0.128+ | `model_config = ConfigDict(...)`, `from_attributes`, `.model_dump()`, `@field_validator`. |
| Returning the ORM object with no return type | Internal fields (password hashes) leak to the client | Always declare `-> PublicModel` or `response_model=`. |
| Client posts without `Content-Type` | 422 `model_attributes_type` although the JSON is valid | Send `Content-Type: application/json`. |

### 2.11 Best Practices

- **Separate Create, Update and Read models**: each direction has different required fields and different leaks to prevent.
- **Forbid extra fields on input models**: errors are cheaper than silently ignored typos.
- **Name your constrained types** (`Title`, `Price`, `ItemId`): one definition, consistent rules and docs.
- **Declare return types on every path operation**: you get output filtering, Rust serialization and documented responses.
- **Use `Decimal` for money and aware UTC datetimes for time**: both serialize unambiguously.
- **Branch on `type` and `loc`, never on `msg`**: messages are for humans and can change.
- **Keep HTTP concerns out of the domain**: raise domain exceptions, map them once in a handler.

### 2.12 Hands-on Exercise

Add `GET /api/v1/items/{item_id}/price` that takes a query parameter `quantity` (integer, 1 to 1000, default 1) and returns `{"item_id": 2, "quantity": 3, "unit_price": "19.50", "total": "58.50"}`, computed from `final_price`.

Expected behaviour:

```bash
curl -s "localhost:8000/api/v1/items/2/price?quantity=3"
# {"item_id":2,"quantity":3,"unit_price":"19.50","total":"58.50"}
curl -s -o /dev/null -w "%{http_code}\n" "localhost:8000/api/v1/items/2/price?quantity=0"
# 422
```

Use a response model with `Decimal` fields, `Annotated[int, Query(ge=1, le=1000)]`, and `ItemRead.model_validate(...)` to reuse `final_price`. The patterns you need are all in [`app/routers/items.py`](./app/routers/items.py) and [`app/schemas.py`](./app/schemas.py); model your tests on [`tests/test_validation.py`](./tests/test_validation.py).

[Back to top ⤴️](#-table-of-contents)

---

## 3. Stage 3: Dependency Injection, Configuration & App Structure

FastAPI's dependency system is the tool you use to share code between endpoints, manage per-request resources, enforce security and make the app testable. This stage builds on Stages 1 and 2. At the end you can design a dependency graph, write `yield` dependencies that clean up correctly, load typed configuration, and replace any collaborator in a test with one line.

```mermaid
flowchart TD
    Op["POST /api/v1/items (create_item)"] --> Guard["require_api_key (router dependency)"]
    Op --> Repo["RepositoryDep -> get_repository(request)"]
    Op --> Audit["AuditDep -> get_audit_trail() (yield)"]
    Guard --> Settings["SettingsDep -> get_app_settings(request)"]
    Guard --> Header["Security(APIKeyHeader X-API-Key)"]
    Repo --> State["request.state.repository (lifespan state)"]
    Settings --> AppState["request.app.state.settings"]
```

### 3.1 The Dependency Injection Model

A *dependency* is any callable (function, async function, class, or object with `__call__`) whose parameters FastAPI can resolve. You declare it with `Depends(callable)`; FastAPI calls it for you on each request and passes the return value in.

Dependencies can have their own dependencies, so the declarations form a graph. FastAPI walks that graph once at import time to collect every parameter it will need (they all appear in OpenAPI), and on each request it resolves the graph depth-first:

1. Resolve sub-dependencies first.
2. Extract and validate the request parameters each callable declares.
3. Call the dependency. `def` dependencies run in the thread pool, `async def` on the loop, exactly like path operations.
4. Cache the result for the rest of the request, keyed by the callable (and security scopes).

```mermaid
sequenceDiagram
    participant F as FastAPI
    participant S as get_app_settings
    participant K as require_api_key
    participant R as get_repository
    participant H as create_item
    F->>S: call (request)
    S-->>F: Settings (cached for this request)
    F->>K: call (settings, X-API-Key header)
    K-->>F: None, or raise HTTPException 401
    F->>R: call (request)
    R-->>F: ItemRepository
    F->>H: call (payload, repo, audit, request, response)
    H-->>F: ItemRead
```

**Per-request caching.** If two dependencies both depend on `get_app_settings`, it runs once per request and both receive the same object. Use `Depends(fn, use_cache=False)` when you really need a fresh call each time (rare: a random nonce, a timestamp).

```python
calls: list[str] = []


def common() -> str:
    calls.append("common")
    return "value"


def a(c: Annotated[str, Depends(common)]) -> str: return c
def b(c: Annotated[str, Depends(common)]) -> str: return c


@app.get("/cache")
def cache(x: Annotated[str, Depends(a)], y: Annotated[str, Depends(b)]) -> int:
    return len(calls)   # 1: common ran once although two dependencies need it
```

Why use DI instead of importing a global:

| Concern | Global import (`from app.db import repo`) | `Depends(get_repository)` |
| --- | --- | --- |
| Testing | Monkeypatch module attributes, easy to leak between tests | `app.dependency_overrides[get_repository] = Stub` |
| Per-request resources | No hook for cleanup | `yield` dependency with teardown |
| Validation and docs | Manual | Parameters the dependency declares are validated and documented |
| Reuse across endpoints | Copy-paste the setup code | Declare once, use as a type alias |
| Startup ordering | Import-time side effects | Resolved at request time from lifespan state |

### 3.2 `Annotated` Aliases and Where Dependencies Attach

Write each dependency once as an `Annotated` alias and use it as a type. That is how [`app/dependencies.py`](./app/dependencies.py) is organised:

```python
def get_app_settings(request: Request) -> Settings:
    # create_app() stores the Settings it was built with, so tests that build
    # an app with custom settings see those settings here.
    return request.app.state.settings


SettingsDep = Annotated[Settings, Depends(get_app_settings)]


def get_repository(request: Request) -> ItemRepository:
    # The lifespan yields {"repository": ...}; Starlette copies that state
    # into every request's scope, so request.state.repository is the same object.
    return request.state.repository


RepositoryDep = Annotated[ItemRepository, Depends(get_repository)]
```

```python
# Any endpoint can now ask for them by type
@router.get("/{item_id}")
async def get_item(item_id: ItemId, repo: RepositoryDep) -> ItemRead: ...
```

Dependencies can attach at four levels. Those whose return value you do not need go in a `dependencies=[...]` list:

| Level | Syntax | Runs for | Typical use |
| --- | --- | --- | --- |
| Parameter | `repo: RepositoryDep` | That operation; value is passed in | Resources the handler uses |
| Operation | `@router.post("", dependencies=[Depends(require_api_key)])` | That operation; value discarded | Guards, rate limits |
| Router | `APIRouter(dependencies=[Depends(require_admin)])` | Every operation on the router | Section-wide auth |
| App | `FastAPI(dependencies=[Depends(log_tenant)])` | Every operation | Global checks |

The starter uses the operation level for writes so reads stay public:

```python
WriteGuard = [Depends(require_api_key)]


@router.patch("/{item_id}", dependencies=WriteGuard)
async def update_item(item_id: ItemId, patch: ItemUpdate, repo: RepositoryDep, audit: AuditDep) -> ItemRead: ...
```

### 3.3 Class-Based and Parameterized Dependencies

A class is a callable, so `Depends(Pagination)` calls `Pagination(...)` and FastAPI reads the parameters of `__init__`. With `Annotated[Pagination, Depends()]` you do not even repeat the class name:

```python
class Pagination:
    """Class dependency: FastAPI reads __init__ parameters as query parameters."""

    def __init__(
        self,
        settings: SettingsDep,
        limit: Annotated[int, Query(ge=1, description="Page size")] = 20,
        offset: Annotated[int, Query(ge=0, description="Rows to skip")] = 0,
    ) -> None:
        self.limit = min(limit, settings.max_page_size)
        self.offset = offset


PaginationDep = Annotated[Pagination, Depends()]
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `settings: SettingsDep` | Sub-dependency | Resolved first (and cached), so the class can read `max_page_size`. |
| `limit: Annotated[int, Query(ge=1)] = 20` | Query parameter | `?limit=0` is a 422; missing means 20. Documented in OpenAPI on every endpoint that uses `PaginationDep`. |
| `min(limit, settings.max_page_size)` | Policy | `?limit=5000` silently becomes 100. The test `test_page_size_is_capped_by_settings` checks it. |
| `Depends()` with no argument | Shortcut | Uses the annotated type (`Pagination`) as the callable. |

When a dependency needs configuration at declaration time, make an object with `__call__`. The instance holds the configuration, and FastAPI resolves the parameters of `__call__` on each request:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException


class RequireRole:
    def __init__(self, role: str) -> None:
        self.role = role

    def __call__(self, x_role: Annotated[str | None, Header()] = None) -> None:
        if x_role != self.role:
            raise HTTPException(status_code=403, detail="forbidden")


app = FastAPI()


@app.get("/admin/reports", dependencies=[Depends(RequireRole("admin"))])
def reports() -> dict[str, str]:
    return {"status": "ok"}
# no header -> 403, X-Role: admin -> 200
```

(Trusting a client-sent role header is only for the demo. Stage 5 derives roles from a verified token.)

### 3.4 `yield` Dependencies: Setup, Teardown and Scope

A generator dependency runs the code before `yield` as setup, hands the yielded value to the endpoint, and runs the code after `yield` as teardown. This is the per-request counterpart of the lifespan.

The starter's audit trail collects events during the request and writes them once the response is out:

```python
async def get_audit_trail() -> AsyncIterator[list[str]]:
    """Yield dependency: setup before ``yield``, teardown after the response is sent."""
    events: list[str] = []
    yield events
    # Default scope ("request"): this runs after the response has gone out,
    # so slow work here does not add latency for the client.
    for event in events:
        logger.info("audit: %s", event)


AuditDep = Annotated[list[str], Depends(get_audit_trail)]
```

`test_yield_dependency_teardown_logs_audit` in [`tests/test_items.py`](./tests/test_items.py) asserts the log lines `audit: created item 3` and `audit: deleted item 3`.

The database session pattern from the original guide is the classic example. Here it is with its two bugs fixed: the redundant `finally: close()` (the `async with` already closes) and the commit placement, which is discussed under the table.

```python
from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import async_session_factory


async def get_db_session() -> AsyncIterator[AsyncSession]:
    async with async_session_factory() as session:   # closes the session on exit
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise                                      # always re-raise
```

**When does teardown run?** Since 0.118, with the default `scope="request"`, the code after `yield` runs **after the response has been sent**. That lets a `StreamingResponse` keep using the session, but it also means the commit above happens after the client already has a 200. If the commit fails, the client has been told it succeeded. Two fixes:

```python
# Option 1: end the dependency when the path function returns, before the response
SessionDep = Annotated[AsyncSession, Depends(get_db_session, scope="function")]

# Option 2: commit explicitly inside the endpoint and keep teardown for rollback/close only
@router.post("")
async def create(payload: ItemCreate, session: SessionDep) -> ItemRead:
    row = ItemRow(**payload.model_dump())
    session.add(row)
    await session.commit()          # failure here becomes a 500 the client sees
    return ItemRead.model_validate(row)
```

```mermaid
sequenceDiagram
    participant F as FastAPI
    participant DF as dep scope=function
    participant DR as dep scope=request (default)
    participant H as Path operation
    participant C as Client
    F->>DF: run until yield
    F->>DR: run until yield
    F->>H: call
    H-->>F: return value
    F->>DF: resume after yield (teardown)
    F->>C: send response
    F->>DR: resume after yield (teardown)
```

Measured order with one dependency of each kind: `fn-start, req-start, handler, fn-end, req-end`.

**Exceptions and `yield`.** If the endpoint raises, the exception is thrown into the generator at the `yield` line. You can catch it to roll back, but you must re-raise:

| Dependency code after `yield` | Endpoint raises `HTTPException(418)` | Endpoint raises `ValueError` |
| --- | --- | --- |
| No `try` | Client gets 418 | Client gets 500 |
| `except HTTPException: ...; raise` | Client gets 418, your except block ran | 500 |
| `except ValueError: pass` (swallowed) | 418 | Client gets 500 anyway; FastAPI refuses to pretend the request succeeded |
| `raise HTTPException(...)` in the teardown (scope request) | Too late: the response is already sent | Too late |

### 3.5 Security Dependencies

`fastapi.security` contains dependency classes that both extract credentials and describe them in OpenAPI, so Swagger UI shows an "Authorize" button. `Security()` is `Depends()` plus OAuth2 scopes; for schemes without scopes either works, but `Security` documents intent.

```python
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def require_api_key(
    settings: SettingsDep,
    api_key: Annotated[str | None, Security(api_key_header)],
) -> None:
    expected = settings.api_key.get_secret_value()
    # compare_digest takes the same time whether the first or last byte differs.
    if api_key is None or not secrets.compare_digest(api_key, expected):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="missing or invalid API key",
            headers={"WWW-Authenticate": "ApiKey"},
        )
```

| Line / API | Role | What happens at runtime |
| :--- | :--- | :--- |
| `APIKeyHeader(name="X-API-Key", auto_error=False)` | Credential extractor | Returns the header value, or `None` when it is missing. With `auto_error=True` (default) it raises 401 `Not authenticated` itself; since 0.122 the built-in classes use 401 rather than 403 for missing credentials. |
| `settings.api_key.get_secret_value()` | Secret access | `SecretStr` prints as `'**********'` in logs and reprs; you must ask for the value explicitly. |
| `secrets.compare_digest` | Constant-time comparison | `==` returns at the first differing byte, which leaks timing information to an attacker who measures many requests. |
| `headers={"WWW-Authenticate": "ApiKey"}` | RFC 9110 compliance | A 401 should tell the client which scheme to use. |

Available schemes and when to use them:

| Class | Reads | Use for |
| --- | --- | --- |
| `APIKeyHeader`, `APIKeyQuery`, `APIKeyCookie` | A named header, query parameter or cookie | Service-to-service keys; prefer the header (query strings end up in logs). |
| `HTTPBearer` | `Authorization: Bearer <token>` | Tokens issued elsewhere (an identity provider). |
| `HTTPBasic` | `Authorization: Basic ...` | Internal tools behind TLS. |
| `OAuth2PasswordBearer` | Bearer token, plus a token URL for Swagger UI | First-party login flows (Stage 5). |
| `OpenIdConnect` | Bearer token, with an OIDC discovery URL in OpenAPI | SSO with an external identity provider. |

Since 0.144 these classes also work as dependencies on WebSocket routes.

### 3.6 Configuration with `pydantic-settings`

Configuration is input too, so validate it. [`app/config.py`](./app/config.py):

```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="APP_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    name: str = "Learn FastAPI Starter"
    version: str = "1.0.0"
    environment: Literal["development", "test", "production"] = "development"
    api_prefix: str = "/api/v1"
    # SecretStr keeps the key out of repr(), logs and tracebacks.
    api_key: SecretStr = SecretStr("change-me")
    cors_origins: list[str] = ["http://localhost:5173"]
    max_page_size: int = Field(default=100, ge=1, le=1000)
    seed_demo_data: bool = True


@lru_cache
def get_settings() -> Settings:
    """Build the settings once per process; later calls return the cached object."""
    return Settings()
```

Values are read in priority order: arguments passed to `Settings(...)`, then environment variables, then the `.env` file, then field defaults. Complex types such as `list[str]` are parsed from JSON in the environment:

```bash
APP_ENVIRONMENT=production \
APP_API_KEY=s3cret \
APP_CORS_ORIGINS='["https://app.example.com"]' \
APP_MAX_PAGE_SIZE=50 \
uvicorn app.main:app

APP_ENVIRONMENT=staging uvicorn app.main:app
# pydantic_core._pydantic_core.ValidationError: 1 validation error for Settings
# environment
#   Input should be 'development', 'test' or 'production' [type=literal_error, ...]
```

The process refuses to start with bad configuration, which beats discovering it on the first request. A starting point lives in [`.env.example`](./.env.example).

```mermaid
flowchart LR
    Args["Settings(...) arguments"] --> M["Merged values"]
    Env["APP_* environment variables"] --> M
    File[".env file"] --> M
    Def["Field defaults"] --> M
    M --> V{"Pydantic validation"}
    V -->|"ok"| S["Settings object"]
    V -->|"error"| X["Startup fails with ValidationError"]
```

Two ways to give endpoints access to settings:

| Approach | Code | Trade-off |
| --- | --- | --- |
| Cached global | `Depends(get_settings)` with `@lru_cache` | Simple. Tests change it with `app.dependency_overrides[get_settings] = lambda: Settings(...)` and must call `get_settings.cache_clear()` if they construct apps that call it directly. |
| Settings on the app (starter) | `create_app(settings)` stores `app.state.settings`, dependency reads `request.app.state.settings` | Each app instance carries its own settings, so tests pass `Settings(...)` to the factory and nothing global changes. |

For nested configuration, `env_nested_delimiter="__"` lets `APP_DB__POOL_SIZE=10` fill `settings.db.pool_size`. Secrets mounted as files (Docker and Kubernetes secrets) are read with `secrets_dir="/run/secrets"`.

### 3.7 Application Structure: Factory, Routers, Layers

The starter separates code by responsibility:

```mermaid
flowchart TD
    subgraph HTTP["HTTP layer"]
        R["routers/items.py: parse, call, map to ItemRead"]
        D["dependencies.py: settings, repo, auth, pagination"]
        MW["middleware.py, errors.py handler"]
    end
    subgraph Domain["Domain and data"]
        Repo["repository.py: ItemRepository, Item dataclass"]
        Err["errors.py: DomainError subclasses"]
    end
    subgraph Contract["Contracts"]
        Sch["schemas.py: ItemCreate, ItemUpdate, ItemRead, Page"]
    end
    R --> D
    R --> Sch
    D --> Repo
    Repo --> Err
    Repo --> Sch
```

- **Routers** know about HTTP: status codes, headers, `Location`, response models. They contain no business rules.
- **The repository** knows about storage and business invariants (unique titles), raises domain errors, and imports nothing from `fastapi`.
- **Schemas** are the public contract; the repository accepts `ItemCreate` / `ItemUpdate` so it does not re-validate.

As the app grows, choose a layout:

| Layout | Shape | Works when |
| --- | --- | --- |
| By layer (starter) | `routers/`, `schemas.py`, `repository.py` | One bounded area, a few routers, a small team. |
| By feature | `items/{router,schemas,service,repository}.py`, `users/...` | Several areas that change independently; each team owns a folder. |
| Separate services | One FastAPI app per area | Different scaling, deploy cadence or data stores. Costs network calls and contracts. |

The starter also builds the `Location` header from the route name, so it stays correct if the prefix changes:

```python
response.headers["Location"] = str(request.url_for("get_item", item_id=item.id))
```

### 3.8 Testing with `TestClient` and `dependency_overrides`

The test suite in [`tests/`](./tests) shows three techniques.

**1. A fresh app per test.** [`tests/conftest.py`](./tests/conftest.py) builds a new app from test settings, so each test gets its own repository:

```python
@pytest.fixture
def settings() -> Settings:
    # _env_file=None: tests must not depend on a developer's local .env file.
    return Settings(_env_file=None, environment="test", api_key=SecretStr(API_KEY))


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    # A fresh app per test means a fresh repository: no state leaks between tests.
    return create_app(settings)


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    # The `with` block runs the lifespan; without it request.state is empty.
    with TestClient(app) as test_client:
        yield test_client
```

**2. Override a dependency.** `dependency_overrides` maps the original callable to a replacement. The replacement's own parameters are resolved as usual, so it can be a class:

```python
class StubRepository:
    async def list(self, *, offset: int, limit: int, tag: str | None = None, q: str | None = None):
        now = datetime(2026, 1, 1, tzinfo=UTC)
        item = Item(id=99, title="Stubbed", price=Decimal("1.00"), created_at=now, updated_at=now)
        return [item], 1


def test_dependency_override_replaces_repository(app: FastAPI) -> None:
    app.dependency_overrides[get_repository] = StubRepository
    try:
        with TestClient(app) as client:
            body = client.get("/api/v1/items").json()
    finally:
        app.dependency_overrides.clear()
    assert body["items"][0]["title"] == "Stubbed"
```

**3. Async tests.** When the test itself must `await` (an async fixture, an async database), use `httpx2.AsyncClient` with `ASGITransport`. It does not run the lifespan, so provide lifespan resources by override:

```python
@pytest.mark.anyio
async def test_async_client_with_overridden_repository(app: FastAPI) -> None:
    repo = ItemRepository()
    await repo.seed_demo()
    app.dependency_overrides[get_repository] = lambda: repo

    transport = httpx2.ASGITransport(app=app)
    async with httpx2.AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/v1/items", params={"tag": "book"})

    assert response.json()["total"] == 2
```

| Client | Runs lifespan | Sync or async test | Notes |
| --- | --- | --- | --- |
| `TestClient(app)` | No | Sync | Requests run in a background event loop thread. |
| `with TestClient(app) as c:` | Yes | Sync | The usual choice. Returns after teardown of `yield` dependencies, so their side effects can be asserted. |
| `httpx2.AsyncClient(transport=ASGITransport(app))` | No | Async (`pytest.mark.anyio`) | Shares the test's event loop, so async fixtures and the app can share connections. |

Starlette's test client now prefers `httpx2`; with plain `httpx` installed it emits `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated`. The starter's [`requirements-dev.txt`](./requirements-dev.txt) installs `httpx2`.

### 3.9 Pitfalls

| Pitfall | Symptom | Fix |
| --- | --- | --- |
| Calling the dependency: `Depends(get_db())` | `TypeError` at import time, or one shared object for all requests | Pass the callable: `Depends(get_db)`. |
| Swallowing exceptions after `yield` | Client gets 500 although your `except` "handled" it | Re-raise in every `except` block of a yield dependency. |
| Committing after `yield` with the default scope | Client receives 200, then the commit fails and the data is gone | Commit inside the endpoint, or use `Depends(..., scope="function")`. |
| Raising `HTTPException` in teardown code | Has no effect; the response was already sent | Validate before `yield`, or use `scope="function"`. |
| Override keyed by the wrong object | Override ignored; real dependency still runs | Use the exact function object passed to `Depends`, not an `Annotated` alias or a wrapper. |
| Overrides left in place | Later tests see stubs | `app.dependency_overrides.clear()` in `finally`, or build a fresh app per test. |
| Comparing secrets with `==` | Timing side channel | `secrets.compare_digest`. |
| `Settings()` reading a developer's `.env` in tests | Tests pass locally, fail in CI, or the reverse | `Settings(_env_file=None, ...)` in fixtures. |
| `@lru_cache` on a settings function, then changing env vars in a test | Old values persist | `get_settings.cache_clear()`, or keep settings on `app.state` like the starter. |
| `ASGITransport` with lifespan-provided state | `AttributeError: 'State' object has no attribute ...` | Override the dependency, or use `with TestClient(app)`. |

### 3.10 Best Practices

- **Define each dependency once as an `Annotated` alias**: endpoints read like a list of what they need.
- **Put guards in `dependencies=[...]`**: the handler signature lists only values it uses.
- **Keep dependencies small and single-purpose**: they are cached per request, so composing many is cheap.
- **Use `yield` for anything that must be released**: sessions, locks, temp files; always re-raise.
- **Decide commit timing explicitly**: the default teardown runs after the response.
- **Validate configuration at startup with `pydantic-settings`**: a typo in an env var should stop the deploy, not a request.
- **Build apps with a factory and test with a fresh instance**: no shared state, no global monkeypatching.

### 3.11 Hands-on Exercise

Add a `RateLimit` class dependency to the write endpoints: at most `N` writes per API key per minute, where `N` comes from a new setting `APP_WRITES_PER_MINUTE` (default 30). Over the limit, respond `429` with a `Retry-After` header.

Requirements:

- A callable class `RateLimit(per_minute: int)` with `__call__(self, request: Request, settings: SettingsDep)`, storing counters in a dict on `request.app.state`.
- Wire it next to `require_api_key` in `WriteGuard` in [`app/routers/items.py`](./app/routers/items.py).
- A test that builds an app with `Settings(writes_per_minute=2)`, sends three POSTs and expects `201, 201, 429`.

Expected:

```bash
pytest -q -k rate_limit
# 1 passed
```

The pieces you need are `Pagination` and `require_api_key` in [`app/dependencies.py`](./app/dependencies.py), and the app-per-test fixtures in [`tests/conftest.py`](./tests/conftest.py). A production version stores counters in Redis; Stage 6 returns to that.

[Back to top ⤴️](#-table-of-contents)

---

## 4. Stage 4: Async Databases with SQLAlchemy 2.0

This stage replaces the in-memory repository with PostgreSQL through SQLAlchemy 2.0's asyncio extension and the `asyncpg` driver. It assumes Stage 3, because the session is provided by a `yield` dependency.

### 4.1 PostgreSQL Engine with `asyncpg` & Connection Pooling

One engine per process, created in the lifespan, owns the connection pool. Sessions are cheap and short-lived; create one per request from a session factory.

```python
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

# Read the URL from settings (APP_DATABASE_URL), never hard-code credentials.
DATABASE_URL = "postgresql+asyncpg://app:app@localhost:5432/app"

engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    pool_size=10,        # connections kept open per process
    max_overflow=5,      # extra connections allowed under burst
    pool_pre_ping=True,  # test a connection before use; drops ones the server closed
    pool_recycle=1800,   # replace connections older than 30 minutes
)

async_session_factory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,  # objects stay readable after commit (needed for response models)
    autoflush=False,
)


class Base(DeclarativeBase):
    pass
```

| Setting | Effect | Sizing rule |
| --- | --- | --- |
| `pool_size` | Steady connections per worker process | `pool_size × workers × replicas` must stay below the database's `max_connections` (see Q4). |
| `max_overflow` | Temporary extra connections | Keep small; overflow connections are closed when returned. |
| `pool_pre_ping` | Cheap liveness check on checkout | On by default in this guide; avoids errors after database restarts or idle timeouts. |
| `expire_on_commit=False` | Keeps attribute values after commit | Without it, reading `row.title` after commit triggers a lazy load, which fails in async code with `MissingGreenlet`. |

### 4.2 Declarative Mapping with `Mapped` Column Types

SQLAlchemy 2.0 reads column types from `Mapped[...]` annotations, so the model is also correctly typed for mypy and pyright.

```python
import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class UserModel(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(100))
    is_active: Mapped[bool] = mapped_column(default=True)
    # Let the database set the timestamp, timezone-aware. datetime.utcnow is deprecated.
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
```

`Mapped[str]` means `NOT NULL`; `Mapped[str | None]` means nullable, so `nullable=False` is no longer needed. Pair this model with `UserResponse` from [2.4](#24-request-and-response-schemas), whose `from_attributes=True` reads it directly.

[Back to top ⤴️](#-table-of-contents)

---

## 5. Stage 5: Security, Authentication & Authorization

This stage adds user login on top of the API-key guard from [3.5](#35-security-dependencies): password hashing, token issuing and verification, and role checks.

### 5.1 OAuth2 Password Flow with Bearer Tokens & Argon2

`passlib`, used in older tutorials, is no longer maintained and breaks with current `bcrypt` releases. FastAPI's own security tutorial moved to `pwdlib` with Argon2. Install with `pip install "pwdlib[argon2]" pyjwt`.

```python
from datetime import UTC, datetime, timedelta

import jwt
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()   # Argon2id with current parameters
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")

# Load from settings as a SecretStr; rotate it with a key ID ("kid") when needed.
SECRET_KEY = "load-me-from-APP_JWT_SECRET"
ALGORITHM = "HS256"


def verify_password(plain_password: str, hashed: str) -> bool:
    return password_hash.verify(plain_password, hashed)


def get_password_hash(password: str) -> str:
    return password_hash.hash(password)
```

### 5.2 JWT Token Generation & Verification

```python
def create_access_token(subject: str, expires_in: timedelta = timedelta(minutes=30)) -> str:
    now = datetime.now(UTC)
    claims = {"sub": subject, "iat": now, "exp": now + expires_in}
    return jwt.encode(claims, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> str:
    # algorithms must be a fixed list: never trust the "alg" header from the token.
    claims = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return claims["sub"]
```

`jwt.decode` checks the signature and `exp` and raises `jwt.ExpiredSignatureError` or `jwt.InvalidTokenError`; map both to a 401 with `WWW-Authenticate: Bearer`.

[Back to top ⤴️](#-table-of-contents)

---

## 6. Stage 6: Background Work, Real-Time & Deployment

This stage takes the service to production: work that runs after the response, real-time channels, and the container image.

### 6.1 Multi-Stage Docker Build for Production

The repository's [`Dockerfile`](./Dockerfile) builds a virtualenv in one stage and copies it into a slim runtime stage that runs as a non-root user:

```dockerfile
FROM python:3.13-slim AS build
ENV PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt

FROM python:3.13-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PATH="/opt/venv/bin:$PATH" APP_ENVIRONMENT=production
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY --from=build /opt/venv /opt/venv
COPY --chown=appuser:appuser app ./app
USER appuser
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--no-server-header"]
```

Compared with the version this guide used to show: the `AS` keyword is uppercase (BuildKit warns about `as`), the virtualenv replaces `pip install --user` into `/root/.local` (which the non-root user could not read), and only `app/` is copied. `asyncpg` ships wheels, so `gcc` and `libpq-dev` are not needed in the build stage unless you add a dependency without wheels.

`--proxy-headers` makes Uvicorn trust `X-Forwarded-For` and `X-Forwarded-Proto`, but only from the addresses in `--forwarded-allow-ips` (default `127.0.0.1`). Behind a load balancer in another network namespace, set that to the balancer's address range.

[Back to top ⤴️](#-table-of-contents)

---

## 7. Stage 7: Staff FastAPI Backend Engineer Interview Handbook & Cheatsheet

### 7.1 Core Concepts (Q1)

#### Q1. What happens if you call a blocking library (`time.sleep`, `requests.get`) inside an `async def` route handler?

It blocks the operating-system thread that runs the event loop. Every other request on that worker process is stalled until the call returns, because the loop cannot switch tasks without an `await`. Under load this shows up as latency spikes on unrelated endpoints and, eventually, timeouts.

If you must call synchronous code, declare the handler as plain `def` (FastAPI runs it in AnyIO's thread pool, 40 threads by default) or keep the handler async and wrap the one call in `await run_in_threadpool(fn, ...)` / `anyio.to_thread.run_sync(fn)`. Ruff's `ASYNC` rules catch the common cases in review. See [1.5](#15-async-def-vs-def-the-event-loop-and-the-thread-pool).

### 7.2 Internals & Performance (Q2-Q3)

#### Q2. Why is Pydantic v2 so much faster than Pydantic v1?

Pydantic v2 moved validation and serialization into `pydantic-core`, written in Rust. A model class is compiled once into a core schema; each request then runs a tree of native validators instead of interpreted Python for every field. Parsing JSON with `model_validate_json` skips building an intermediate Python dict.

FastAPI 0.130 extended this to responses: with a declared return type, output is serialized by the same Rust core. Custom `@field_validator` functions still run in Python, so heavy validation logic remains a cost you control. See [2.3](#23-how-pydantic-v2-validates-the-rust-core).

#### Q3. Why is `selectinload` usually preferred over `joinedload` for collections in async SQLAlchemy 2.0?

`joinedload` fetches the parent and its children in one `LEFT OUTER JOIN`. For one-to-many collections this repeats every parent column once per child row, so a page of 50 orders with 20 lines each transfers 1,000 wide rows, and you need `.unique()` on the result to de-duplicate parents.

`selectinload` runs a second query, `SELECT ... WHERE parent_id IN (...)`, with the primary keys from the first. Two narrow queries are usually cheaper than one wide one, and both are explicit, which matters in async code where an accidental lazy load raises `MissingGreenlet` instead of silently issuing a query. `joinedload` remains the better choice for many-to-one relationships (an order's customer), where the join does not multiply rows.

### 7.3 Architecture & Design (Q4)

#### Q4. How do you manage database connection pools when scaling FastAPI across Uvicorn workers and replicas?

Pools are per process. If each worker opens a pool of 20, and you run 8 workers per container across 5 pods, PostgreSQL sees up to 20 × 8 × 5 = 800 connections before overflow, which exceeds the default `max_connections` of 100 by far.

Size from the database down: decide the connection budget, divide by the number of processes, and set `pool_size` (often 5 to 10) and a small `max_overflow`. When the process count is large or elastic, put PgBouncer in transaction-pooling mode between the app and PostgreSQL; with asyncpg behind PgBouncer, disable the prepared-statement cache (`connect_args={"statement_cache_size": 0}`) because prepared statements do not survive transaction pooling.

### 7.4 Staff Cheatsheet

| Need | FastAPI answer | Gotcha |
| --- | --- | --- |
| Production server | `uvicorn app.main:app --host 0.0.0.0 --workers 4` or `fastapi run` | `gunicorn -k uvicorn.workers.UvicornWorker` needs the separate `uvicorn-worker` package now. |
| Database driver | `postgresql+asyncpg://user:pass@host/db` | Disable asyncpg's statement cache behind PgBouncer. |
| Migrations | `alembic revision --autogenerate -m "create users"` | Review autogenerated diffs; renames show as drop + add. |
| Password hashing | `PasswordHash.recommended()` from `pwdlib` | `passlib` is unmaintained. |
| Dependency injection | `db: Annotated[AsyncSession, Depends(get_db_session)]` | Default teardown runs after the response. |
| Background queue | Celery, arq or Dramatiq workers with Redis | `BackgroundTasks` runs in the same process and is lost on restart. |
| Request IDs and timing | Pure ASGI middleware | `BaseHTTPMiddleware` costs throughput on hot paths. |

[Back to top ⤴️](#-table-of-contents)

---

## 🧪 Example Projects

| Project | Builds on | What you practise | Stretch goal |
| --- | --- | --- | --- |
| [Starter project](./app) (in this repo) | [Stage 1](#1-stage-1-asgi-foundations-setup--the-request-lifecycle), [Stage 2](#2-stage-2-path-operations-parameters--pydantic-v2), [Stage 3](#3-stage-3-dependency-injection-configuration--app-structure) | App factory, lifespan state, Pydantic schemas, class and yield dependencies, API-key guard, 27 tests | Do the three stage exercises: middleware, price endpoint, rate limiter. |
| URL shortener | Stages 2-4 | Path parameters, redirects with `RedirectResponse`, unique constraints, PostgreSQL | Click analytics written in a `yield` dependency after the response. |
| Expense tracker API | Stages 2-5 | `Decimal` money, PATCH with `exclude_unset`, per-user data with JWT auth | CSV export as a JSON Lines or streaming endpoint. |
| Webhook relay | Stages 1, 3, 6 | Raw body access, HMAC signature verification, background delivery with retries | Dead-letter queue and replay endpoint. |
| Live order board | Stages 3, 6 | WebSockets, connection manager, broadcast | Redis pub/sub so several workers share broadcasts. |
| ML model service | Stages 1, 2, 6 | Model loaded once in the lifespan, CPU-bound work kept off the event loop | Batch requests and stream predictions with SSE. |
| Multi-tenant SaaS backend | Stages 3-5 | Tenant resolved by a router-level dependency, row-level filtering | PostgreSQL row-level security with a per-request `SET` in a yield dependency. |

## 📝 Cheat Sheets

### CLI / Commands

```bash
# Environment
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

# Run
uvicorn app.main:app --reload                       # development
uvicorn app.main:app --host 0.0.0.0 --port 8000     # production, one process
uvicorn app.main:app --host 0.0.0.0 --workers 4     # production, four processes
fastapi dev app/main.py                             # needs fastapi[standard]
fastapi run app/main.py --root-path /api            # behind a path-prefix proxy

# Test and lint
pytest -q                                           # all tests
pytest -q -k items -x                               # matching tests, stop at first failure
pytest -q -W error::DeprecationWarning              # treat deprecations as failures
ruff check . && ruff format --check app tests

# Inspect the API contract
curl -s localhost:8000/openapi.json | python -m json.tool | less
python -c "import json; from app.main import app; print(json.dumps(app.openapi()))" > openapi.json

# Container
docker build -t learn-fastapi .
docker run --rm -p 8000:8000 -e APP_API_KEY=s3cret learn-fastapi
```

### Syntax / API Quick Reference

| Task | Code |
| --- | --- |
| Path parameter with bounds | `item_id: Annotated[int, Path(ge=1)]` |
| Optional query parameter | `q: Annotated[str \| None, Query(max_length=50)] = None` |
| Repeated query parameter | `tags: Annotated[list[str], Query()] = []` |
| Query parameter model | `filters: Annotated[Filters, Query()]` |
| Header | `x_tenant: Annotated[str \| None, Header()] = None` |
| JSON body | `payload: ItemCreate` |
| Extra body field | `note: Annotated[str, Body()]` |
| Response model | `async def f() -> ItemRead:` |
| Status code | `@router.post("", status_code=201)` |
| Dependency alias | `RepoDep = Annotated[Repo, Depends(get_repo)]` |
| Guard without a value | `@router.get("", dependencies=[Depends(require_key)])` |
| Teardown before response | `Depends(get_session, scope="function")` |
| Override in tests | `app.dependency_overrides[get_repo] = FakeRepo` |
| Lifespan | `FastAPI(lifespan=lifespan)` with `@asynccontextmanager` |
| Run blocking code | `await run_in_threadpool(fn, arg)` |
| Stream JSON Lines | `async def f() -> AsyncIterator[Model]: yield ...` |
| Server-Sent Events | `@app.get("/e", response_class=EventSourceResponse)` + `yield ServerSentEvent(...)` |
| PATCH semantics | `patch.model_dump(exclude_unset=True)` |
| Strict input model | `model_config = ConfigDict(extra="forbid")` |
| Derived output field | `@computed_field` on a `@property` |

## 📚 Resources

- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/)
- [FastAPI source repository](https://github.com/fastapi/fastapi)
- [Starlette documentation](https://www.starlette.io/)
- [Pydantic documentation](https://docs.pydantic.dev/latest/)
- [pydantic-settings documentation](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Uvicorn documentation](https://www.uvicorn.org/)
- [ASGI specification](https://asgi.readthedocs.io/en/latest/specs/main.html)
- [SQLAlchemy 2.0 asyncio documentation](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)

## 🤝 Contributing

Contributions are welcome. Read the [contributing guide](https://github.com/TheLearningHubOrg/.github/blob/main/CONTRIBUTING.md) and the [code of conduct](https://github.com/TheLearningHubOrg/.github/blob/main/CODE_OF_CONDUCT.md) before you open a pull request. Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/), which drive the automated changelog.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) and its maintainers
- [Starlette](https://www.starlette.io/), [Pydantic](https://docs.pydantic.dev/) and [Uvicorn](https://www.uvicorn.org/), which the starter runs on
- [pytest](https://docs.pytest.org/), [HTTPX](https://www.python-httpx.org/) and [Ruff](https://docs.astral.sh/ruff/), which test and lint it

## 🌐 Connect with me

- [Twitter](https://twitter.com/manthan_ank)
- [LinkedIn](https://www.linkedin.com/in/manthanank)
- [Facebook](https://www.facebook.com/manthanank/)
- [Instagram](https://www.instagram.com/manthan_ank/)
- [YouTube](https://www.youtube.com/@manthanank)
- [GitHub](https://github.com/manthanank)

## ☕ Support

If you like this learning repository and find it useful, consider buying me a coffee or sponsoring me through GitHub Sponsors. Your support helps me keep these guides up to date. Thank you!

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-donate-FFDD00?logo=buymeacoffee&logoColor=000)](https://www.buymeacoffee.com/manthanank)

[![Sponsor Me](https://img.shields.io/badge/Sponsor-GitHub-green?logo=github)](https://github.com/sponsors/manthanank)

---

Show your support by 🌟 the repository.
