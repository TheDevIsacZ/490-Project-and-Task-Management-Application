"""Request and response schemas for saved builds."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints


class BuildCreate(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    game: str | None = None
    description: str | None = None


class BuildRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    game: str | None
    description: str | None
