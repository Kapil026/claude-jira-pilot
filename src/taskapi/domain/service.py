from taskapi.domain.models import Priority, Status, Task, TaskCreate, TaskStats, TaskUpdate

_PRIORITY_RANK = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}


class TaskNotFoundError(Exception):
    """Raised when a task id does not exist in the store."""

    def __init__(self, task_id: int) -> None:
        super().__init__(f"Task {task_id} not found")
        self.task_id = task_id


class TaskStore:
    """In-memory task store. One instance per app; tests get a fresh one."""

    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id = 1

    def create(self, data: TaskCreate) -> Task:
        task = Task(id=self._next_id, title=data.title, priority=data.priority)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def list(self) -> list[Task]:
        return list(self._tasks.values())

    def get(self, task_id: int) -> Task:
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def update(self, task_id: int, data: TaskUpdate) -> Task:
        task = self.get(task_id)
        changes = data.model_dump(exclude_unset=True, exclude_none=True)
        updated = task.model_copy(update=changes)
        self._tasks[task_id] = updated
        return updated

    def delete(self, task_id: int) -> None:
        self.get(task_id)
        del self._tasks[task_id]


def sort_by_priority(tasks: list[Task]) -> list[Task]:
    """Return tasks ordered high -> medium -> low, then by id ascending.

    The input list is not modified.
    """
    return sorted(tasks, key=lambda t: (_PRIORITY_RANK[t.priority], t.id))


def count_by_status(tasks: list[Task]) -> TaskStats:
    """Return the task total plus a count per status.

    The input list is not modified.
    """
    return TaskStats(
        total=len(tasks),
        todo=sum(1 for task in tasks if task.status is Status.TODO),
        in_progress=sum(1 for task in tasks if task.status is Status.IN_PROGRESS),
        done=sum(1 for task in tasks if task.status is Status.DONE),
    )
