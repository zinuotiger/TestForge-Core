"""TestForge Core - website testing + code testing + token usage + settings"""

import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.config import settings
from backend.api.tests import router as tests_router
from backend.api.settings_api import router as settings_router
from backend.api.website import router as website_router
from backend.api.token_usage import router as token_usage_router
from backend.api.auth_api import router as auth_router
from backend.api.code_test import router as code_test_router
from backend.models.store import init_db, close_db
from backend.safety.users import init_users_table
from backend.safety.security_checks import (
    validate_security_config,
    get_admin_credentials,
    validate_cors_config,
)
from backend.safety.exception_handler import register_exception_handlers
from backend.safety.rate_limit import RateLimitMiddleware

logging.basicConfig(level=getattr(logging, settings.log_level, logging.INFO),
                    format=settings.log_format, datefmt=settings.log_date_format)
logger = logging.getLogger("testforge")

validate_security_config()
_admin_username, _admin_password_hash = get_admin_credentials()


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await init_users_table()
    yield
    await close_db()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="TestForge Core - Website & Code Testing Platform",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.add_middleware(RateLimitMiddleware, max_requests=200, window_seconds=60)

cors_origins = validate_cors_config()
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    allow_headers=["*"],
    expose_headers=["X-Trace-ID"],
)

register_exception_handlers(app)

# Register only the routers we need for the demo
app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(tests_router, prefix="/api/tests", tags=["tests"])
app.include_router(website_router, prefix="/api/website", tags=["website"])
app.include_router(code_test_router, prefix="/api/code", tags=["code-test"])
app.include_router(token_usage_router, prefix="/api/token-usage", tags=["token-usage"])
app.include_router(settings_router, prefix="/api/settings", tags=["settings"])


@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "name": settings.app_name,
        "version": settings.app_version,
    }


# Frontend SPA serving
_frontend_dist = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "dist")
if os.path.isdir(_frontend_dist):
    from fastapi.responses import FileResponse
    app.mount("/assets", StaticFiles(directory=os.path.join(_frontend_dist, "assets")), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    async def serve_frontend(full_path: str):
        return FileResponse(os.path.join(_frontend_dist, "index.html"), media_type="text/html; charset=utf-8")
