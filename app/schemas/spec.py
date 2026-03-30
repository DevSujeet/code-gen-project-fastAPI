from typing import Literal
from pydantic import BaseModel
from app.schemas.request import FeatureFlags, ProjectConfig, ProjectModel, ProjectRelation


class ProjectSpec(BaseModel):
    project_name: str
    app_type: Literal["backend"] = "backend"
    framework: Literal["fastapi"] = "fastapi"
    language: Literal["python"] = "python"
    database: Literal["postgresql", "sqlite"]
    features: FeatureFlags
    config: ProjectConfig
    models: list[ProjectModel]
    relations: list[ProjectRelation]
