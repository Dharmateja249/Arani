from contextlib import asynccontextmanager
from http import HTTPStatus
from hmac import compare_digest
import logging
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.staticfiles import StaticFiles

from .database import REVISION, connect, sessions
from .settings import ROOT, Settings
from .profile import local_profile
from .identity.http import PREFIX, register
from .identity.policy import Keys
from .identity.service import Identity

LOG = logging.getLogger("arani")
LIVE = "/api/v1/health/live"
READY = "/api/v1/health/ready"


def problem(request: Request, status: int, code: str) -> JSONResponse:
    title = HTTPStatus(status).phrase
    return JSONResponse(
        {
            "type": "about:blank",
            "title": title,
            "status": status,
            "code": code,
            "detail": title,
            "correlation_id": request.state.request_id,
        },
        status_code=status,
        media_type="application/problem+json",
        headers={"Cache-Control": "no-store", "X-Request-ID": request.state.request_id},
    )


def create_app(settings: Settings, dist: Path = ROOT / "frontend" / "dist") -> FastAPI:
    identity_enabled = local_profile().name in {"imp02", "imp02c"}
    keys = Keys.local() if identity_enabled else None
    index = dist / "index.html"
    if not index.is_file() or not (dist / "assets").is_dir():
        raise ValueError("Build the frontend before starting Arani")

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        engine = connect(settings.database_url(), ordinary=identity_enabled)
        if keys is not None:
            app.state.identity = Identity(engine, keys)
        app.state.sessions = sessions(engine)
        LOG.info("foundation_started")
        try:
            yield
        finally:
            engine.dispose()
            LOG.info("foundation_stopped")

    app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])

    @app.middleware("http")
    async def response_headers(request: Request, call_next):
        request.state.request_id = str(uuid4())
        try:
            response = await call_next(request)
        except Exception:
            LOG.error("foundation_request_failed request_id=%s", request.state.request_id)
            response = problem(request, 500, "internal_error")
        response.headers["X-Request-ID"] = request.state.request_id
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'"
        )
        response.headers["Referrer-Policy"] = "no-referrer"
        if request.url.path == PREFIX or request.url.path.startswith(PREFIX + "/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        codes = {404: "resource_not_found", 405: "method_not_allowed"}
        response = problem(request, exc.status_code, codes.get(exc.status_code, "http_error"))
        for name, value in (exc.headers or {}).items():
            if name.lower() == "allow":
                response.headers[name] = value
        return response

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        return problem(request, 422, "invalid_fields")

    @app.get(LIVE)
    def live():
        return JSONResponse({"status": "live"}, headers={"Cache-Control": "no-store"})

    @app.get(READY)
    def ready(request: Request):
        keys = request.headers.getlist("X-Arani-Operator-Key")
        authorized = len(keys) == 1 and compare_digest(
            keys[0].encode("utf-8"), settings.operator_key.get_secret_value().encode("ascii")
        )
        if not authorized:
            return problem(request, 404, "resource_not_found")
        try:
            with request.app.state.sessions() as session:
                revisions = session.scalars(
                    text("SELECT version_num FROM arani_meta.alembic_version")
                ).all()
            healthy = revisions == [REVISION]
        except SQLAlchemyError:
            healthy = False
        if not healthy:
            LOG.warning("foundation_unready request_id=%s", request.state.request_id)
        return JSONResponse(
            {"status": "ready" if healthy else "unready"},
            status_code=200 if healthy else 503,
            headers={"Cache-Control": "no-store"},
        )

    if identity_enabled:
        register(app)

    app.mount("/assets", StaticFiles(directory=dist / "assets"), name="assets")

    @app.api_route("/entry", methods=["GET", "HEAD"])
    @app.api_route("/", methods=["GET", "HEAD"])
    @app.api_route("/about", methods=["GET", "HEAD"])
    def navigation():
        return FileResponse(index, media_type="text/html", headers={"Cache-Control": "no-cache"})

    return app
