"""FastAPI application entry point."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.builds import router as builds_router
from app.database.connection import initialize_schema


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Create the database schema before accepting requests."""
    initialize_schema()
    yield


app = FastAPI(title="COMP 490 Software Engineering Project", lifespan=lifespan)
app.include_router(builds_router)


@app.get("/")
def root() -> dict[str, str]:
    """Welcome users and point them to the starter's useful endpoints."""
    return {
        "message": "Welcome to the COMP 490 Software Engineering Project",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the basic application health status."""
    return {"status": "ok"}
