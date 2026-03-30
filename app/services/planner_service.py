from app.schemas.plan import ProjectPlan
from app.schemas.spec import ProjectSpec


def create_project_plan(spec: ProjectSpec) -> ProjectPlan:
    files = [
        "app/main.py",
        "app/core/config.py",
        "app/db/base.py",
        "app/db/session.py",
        "app/api/router.py",
        "requirements.txt",
        "README.md",
        ".env.example",
    ]
    modules = ["core", "db", "api", "models", "schemas"]
    notes = [
        "Use FastAPI as the web framework.",
        "Use SQLAlchemy-compatible model structure.",
        "Generate one model file and one schema file per domain model.",
    ]
    if spec.features.crud:
        modules.append("services")
        notes.append("Generate CRUD route and service placeholders.")
    if spec.features.auth:
        notes.append("Add a basic auth placeholder route.")
    for model in spec.models:
        mn = model.name.lower()
        files.append(f"app/models/{mn}.py")
        files.append(f"app/schemas/{mn}.py")
        if spec.features.crud:
            files.append(f"app/api/routes/{mn}.py")
            files.append(f"app/services/{mn}_service.py")
    if spec.features.auth:
        files.append("app/api/routes/auth.py")
    if spec.features.docker:
        files.append("Dockerfile")
    if spec.features.tests:
        files.append("tests/test_health.py")
    return ProjectPlan(modules=sorted(set(modules)), files=files, notes=notes)
