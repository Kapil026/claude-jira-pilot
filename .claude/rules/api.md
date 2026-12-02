---
paths:
  - "src/taskapi/api/**"
---
# API route conventions

- Routes live in one module per resource with an `APIRouter(prefix="/<resource>")`.
- Get the store with `store: TaskStore = Depends(get_store)`; never import a global store.
- Domain code raises `TaskNotFoundError`; routes translate it to
  `HTTPException(status_code=404, detail="Task not found")` with `from exc`. See `update_task` in `tasks.py`.
- Return Pydantic models from `taskapi.domain.models`, not dicts.
- New resource? Register its router in `create_app()` in `main.py`.
