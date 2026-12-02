from fastapi import FastAPI

from taskapi.api.tasks import router as tasks_router
from taskapi.domain.service import TaskStore


def create_app() -> FastAPI:
    app = FastAPI(title="Task API", version="0.1.0")
    app.state.store = TaskStore()
    app.include_router(tasks_router)
    return app


app = create_app()
