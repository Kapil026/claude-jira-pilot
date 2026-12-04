from taskapi.domain.models import Priority, Task
from taskapi.domain.service import sort_by_priority


def test_sort_by_priority_orders_high_then_medium_then_low() -> None:
    low = Task(id=1, title="Low", priority=Priority.LOW)
    high = Task(id=2, title="High", priority=Priority.HIGH)
    medium = Task(id=3, title="Medium", priority=Priority.MEDIUM)

    result = sort_by_priority([low, high, medium])

    assert result == [high, medium, low]


def test_sort_by_priority_breaks_ties_by_ascending_id() -> None:
    third = Task(id=3, title="Third", priority=Priority.MEDIUM)
    first = Task(id=1, title="First", priority=Priority.MEDIUM)
    second = Task(id=2, title="Second", priority=Priority.MEDIUM)

    result = sort_by_priority([third, first, second])

    assert [task.id for task in result] == [1, 2, 3]


def test_sort_by_priority_returns_empty_list_for_empty_input() -> None:
    tasks: list[Task] = []

    result = sort_by_priority(tasks)

    assert result == []


def test_sort_by_priority_does_not_modify_the_input_list() -> None:
    low = Task(id=1, title="Low", priority=Priority.LOW)
    high = Task(id=2, title="High", priority=Priority.HIGH)
    tasks = [low, high]

    result = sort_by_priority(tasks)

    assert tasks == [low, high]
    assert result is not tasks
