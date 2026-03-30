from __future__ import annotations

from typing import Any, Literal
from pydantic import BaseModel, Field, model_validator

FieldType = Literal["integer", "string", "text", "boolean", "float", "datetime"]
DatabaseType = Literal["postgresql", "sqlite"]
RelationType = Literal["one-to-many", "many-to-one", "one-to-one"]


class FeatureFlags(BaseModel):
    auth: bool = False
    authorization: bool = False
    crud: bool = True
    docker: bool = True
    tests: bool = False


class ProjectConfig(BaseModel):
    env_manager: Literal["pydantic-settings"] = "pydantic-settings"
    orm: Literal["sqlalchemy"] = "sqlalchemy"


class ProjectField(BaseModel):
    name: str
    type: FieldType
    required: bool = False
    unique: bool = False
    primary_key: bool = False
    default: Any | None = None


class ProjectModel(BaseModel):
    name: str
    fields: list[ProjectField] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_unique_field_names(self) -> "ProjectModel":
        names = [field.name for field in self.fields]
        if len(names) != len(set(names)):
            raise ValueError(f"Duplicate field names found in model '{self.name}'.")
        return self


class ProjectRelation(BaseModel):
    source_model: str
    target_model: str
    relation_type: RelationType
    source_field: str
    target_field: str


class GenerateProjectRequest(BaseModel):
    project_name: str
    framework: Literal["fastapi"] = "fastapi"
    database: DatabaseType
    features: FeatureFlags
    config: ProjectConfig
    models: list[ProjectModel] = Field(default_factory=list)
    relations: list[ProjectRelation] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_models_and_relations(self) -> "GenerateProjectRequest":
        model_names = [model.name for model in self.models]
        if len(model_names) != len(set(model_names)):
            raise ValueError("Model names must be unique.")
        model_set = set(model_names)
        for relation in self.relations:
            if relation.source_model not in model_set:
                raise ValueError(f"Relation source model '{relation.source_model}' does not exist.")
            if relation.target_model not in model_set:
                raise ValueError(f"Relation target model '{relation.target_model}' does not exist.")
        return self
