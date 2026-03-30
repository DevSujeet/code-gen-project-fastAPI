from app.schemas.request import GenerateProjectRequest
from app.schemas.response import GeneratedProjectResponse
from app.services.generator_service import generate_project_from_plan
from app.services.planner_service import create_project_plan
from app.services.spec_builder import build_project_spec
from app.services.validator_service import validate_generated_project


async def generate_project(request: GenerateProjectRequest) -> GeneratedProjectResponse:
    spec = build_project_spec(request)
    plan = create_project_plan(spec)
    generated = generate_project_from_plan(spec, plan)
    return validate_generated_project(generated)
