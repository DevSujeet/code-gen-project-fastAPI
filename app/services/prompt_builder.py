from app.schemas.plan import ProjectPlan
from app.schemas.spec import ProjectSpec


def build_planner_prompt(spec: ProjectSpec) -> str:
    return f"Planner prompt for {spec.project_name} with models {[m.name for m in spec.models]}"


def build_generator_prompt(spec: ProjectSpec, plan: ProjectPlan) -> str:
    return f"Generator prompt for {spec.project_name} using files {plan.files}"


def build_validator_prompt(spec: ProjectSpec, generated_json: str) -> str:
    return f"Validator prompt for {spec.project_name}: {generated_json[:500]}"
