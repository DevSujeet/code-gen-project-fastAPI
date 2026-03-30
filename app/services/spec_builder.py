from app.schemas.request import GenerateProjectRequest
from app.schemas.spec import ProjectSpec


def build_project_spec(request: GenerateProjectRequest) -> ProjectSpec:
    return ProjectSpec(
        project_name=request.project_name.strip(),
        database=request.database,
        features=request.features,
        config=request.config,
        models=request.models,
        relations=request.relations,
    )
