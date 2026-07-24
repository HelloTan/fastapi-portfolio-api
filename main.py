from fastapi import FastAPI


app = FastAPI(
    title="Tan's Portfolio API",
    description="A small API that exposes portfolio information and featured projects.",
    version="1.0.0",
)


PROFILE = {
    "name": "Tan",
    "username": "HelloTan",
    "role": "Software Developer",
    "focus": ["Backend development", "APIs", "Automation"],
    "github": "https://github.com/HelloTan",
    "website": "https://tanysz.github.io",
}

PROJECTS = [
    {
        "name": "fastapi-portfolio-api",
        "description": "A lightweight API for portfolio content.",
        "stack": ["Python", "FastAPI"],
        "url": "https://github.com/HelloTan/fastapi-portfolio-api",
    },
    {
        "name": "LineJava",
        "description": "Java-based LINE integration.",
        "stack": ["Java"],
        "url": "https://github.com/HelloTan/LineJava",
    },
]


@app.get("/", tags=["System"])
def root() -> dict[str, str]:
    return {"message": "Welcome to Tan's Portfolio API", "docs": "/docs"}


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/profile", tags=["Portfolio"])
def get_profile() -> dict:
    return PROFILE


@app.get("/api/projects", tags=["Portfolio"])
def get_projects() -> list[dict]:
    return PROJECTS
