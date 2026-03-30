from pydantic import BaseModel, Field


class ProjectPlan(BaseModel):
    modules: list[str] = Field(default_factory=list)
    files: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)
