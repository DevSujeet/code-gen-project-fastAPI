from app.schemas.response import GeneratedProjectResponse


def validate_generated_project(project: GeneratedProjectResponse) -> GeneratedProjectResponse:
    seen_paths: set[str] = set()
    for file in project.files:
        if file.path.startswith("/") or ".." in file.path:
            raise ValueError(f"Unsafe file path detected: {file.path}")
        if file.path in seen_paths:
            raise ValueError(f"Duplicate file path detected: {file.path}")
        seen_paths.add(file.path)
    return project
