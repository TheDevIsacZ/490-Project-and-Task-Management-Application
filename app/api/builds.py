"""HTTP endpoints for creating and listing character builds."""

from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.build import BuildCreate, BuildRead
from app.services import builds as build_service


router = APIRouter(prefix="/builds", tags=["builds"])
DatabaseSession = Annotated[Session, Depends(get_db)]


@router.post("", status_code=status.HTTP_201_CREATED)
def create_build(payload: BuildCreate, session: DatabaseSession) -> BuildRead:
    """Create a character build."""
    build = build_service.create_build(
        session, name=payload.name, game=payload.game, description=payload.description
    )
    return BuildRead.model_validate(build)


@router.get("")
def list_builds(session: DatabaseSession) -> list[BuildRead]:
    """List all saved character builds."""
    builds = build_service.list_builds(session)
    return [BuildRead.model_validate(build) for build in builds]
