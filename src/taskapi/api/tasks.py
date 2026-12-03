from fastapi import APIRouter, Depends, HTTPException, Request, status

from taskapi.domain.models import Task, TaskCreate, TaskStats, TaskUpdate
from taskapi.domain.service import (
    TaskNotFoundError,
    TaskStore,
    count_by_status,
    sort_by_priority,
)

router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_store(request: Request) -> TaskStore:
    store: TaskStore = request.app.state.store
    return store


@router.post("", status_code=status.HTTP_201_CREATED)
def create_task(data: TaskCreate, store: TaskStore = Depends(get_store)) -> Task:
    return store.create(data)


@router.get("")
def list_tasks(sort: str | None = None, store: TaskStore = Depends(get_store)) -> list[Task]:
    tasks = store.list()
    if sort == "priority":
        return sort_by_priority(tasks)
    return tasks


@router.get("/stats")
def get_task_stats(store: TaskStore = Depends(get_store)) -> TaskStats:
    return count_by_status(store.list())


@router.get("/{task_id}")
def get_task(task_id: int, store: TaskStore = Depends(get_store)) -> Task:
    return store.get(task_id)


@router.patch("/{task_id}")
def update_task(task_id: int, data: TaskUpdate, store: TaskStore = Depends(get_store)) -> Task:
    try:
        return store.update(task_id, data)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, store: TaskStore = Depends(get_store)) -> None:
    try:
        store.delete(task_id)
    except TaskNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
