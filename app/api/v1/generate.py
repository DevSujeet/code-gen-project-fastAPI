from fastapi import APIRouter
from app.schemas.request import GenerateProjectRequest
from app.schemas.response import GeneratedProjectResponse
from app.services.orchestration_service import generate_project

router = APIRouter()


@router.post("/generate-project", response_model=GeneratedProjectResponse)
async def generate_project_endpoint(request: GenerateProjectRequest) -> GeneratedProjectResponse:
    return await generate_project(request)
