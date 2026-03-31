from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.django_setup import setup_django

setup_django()

app = FastAPI(
    title=settings.project_name,
    description=settings.project_description,
    version=settings.version,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/health", tags=["health"])
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}
