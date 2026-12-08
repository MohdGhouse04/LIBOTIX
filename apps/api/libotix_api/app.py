"""Application factory for LIBOTIX CT-02 Application API."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import APIConfig
from .errors import RequestContextMiddleware, register_exception_handlers
from .health import ReadinessSnapshot, readiness_snapshot
from .logging import get_api_logger

_LOGGER = get_api_logger("libotix_api.app")


class DisabledDependencyChecks:
    """Default S01 dependency probes that always report unready (False)."""

    def check_dependencies(self) -> Mapping[str, object]:
        return {"database": False, "storage": False}


def create_app(
    config: APIConfig | None = None,
    *,
    dependency_probe: Callable[[], Mapping[str, object]] | None = None,
    lifespan_hooks: tuple[Callable[[FastAPI], Any] | None, Callable[[FastAPI], Any] | None] = (
        None,
        None,
    ),
) -> FastAPI:
    """Construct the CT-02 FastAPI application with fail-closed defaults."""
    resolved = config if config is not None else APIConfig.from_environment()
    on_startup, on_shutdown = lifespan_hooks

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.running = True
        if on_startup is not None:
            result = on_startup(app)
            if hasattr(result, "__await__"):
                await result
        _LOGGER.info("api_started", extra={"fields": {"mode": resolved.mode}})
        try:
            yield
        finally:
            app.state.running = False
            if on_shutdown is not None:
                result = on_shutdown(app)
                if hasattr(result, "__await__"):
                    await result
            _LOGGER.info("api_stopped")

    app = FastAPI(
        title="LIBOTIX Application API",
        version="0.1.0",
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        lifespan=lifespan,
    )
    app.state.config = resolved
    app.state.running = False

    def evaluate_readiness() -> ReadinessSnapshot:
        running = bool(getattr(app.state, "running", False))
        if resolved.mode == "disabled":
            return readiness_snapshot(running=running, dependencies={})
        probe_fn = dependency_probe or DisabledDependencyChecks().check_dependencies
        deps = probe_fn()
        return readiness_snapshot(running=running, dependencies=deps)

    app.state.evaluate_readiness = evaluate_readiness

    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(resolved.allowed_origins),
        allow_credentials=True,
        allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
        allow_headers=[
            "Authorization",
            "Content-Type",
            "Idempotency-Key",
            "If-Match",
            "X-CSRF-Token",
            "X-Request-ID",
        ],
        expose_headers=["ETag", "Location", "Retry-After", "X-Request-ID"],
    )
    app.add_middleware(RequestContextMiddleware)
    register_exception_handlers(app)

    return app
