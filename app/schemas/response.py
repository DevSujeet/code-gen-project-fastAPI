from pydantic import BaseModel, Field


class GeneratedFile(BaseModel):
    path: str
    content: str


class GeneratedProjectResponse(BaseModel):
    project_name: str
    folders: list[str] = Field(default_factory=list)
    files: list[GeneratedFile] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)
