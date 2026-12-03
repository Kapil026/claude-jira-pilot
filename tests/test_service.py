from taskapi.domain.models import Status, Task
from taskapi.domain.service import count_by_status


def test_count_by_status_on_empty_list_returns_all_zeros() -> None:
    stats = count_by_status([])

    assert stats.model_dump() == {"total": 0, "todo": 0, "in_progress": 0, "done": 0}


def test_count_by_status_counts_each_status_separately() -> None:
    tasks = [
        Task(id=1, title="A", status=Status.TODO),
        Task(id=2, title="B", status=Status.IN_PROGRESS),
        Task(id=3, title="C", status=Status.IN_PROGRESS),
        Task(id=4, title="D", status=Status.DONE),
        Task(id=5, title="E", status=Status.DONE),
        Task(id=6, title="F", status=Status.DONE),
    ]

    stats = count_by_status(tasks)

    assert stats.model_dump() == {"total": 6, "todo": 1, "in_progress": 2, "done": 3}


def test_count_by_status_does_not_modify_the_input_list() -> None:
    tasks = [Task(id=1, title="A", status=Status.TODO)]

    count_by_status(tasks)

    assert tasks == [Task(id=1, title="A", status=Status.TODO)]
