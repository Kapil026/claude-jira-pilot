from fastapi.testclient import TestClient


def test_create_task_returns_201_and_defaults(client: TestClient) -> None:
    response = client.post("/tasks", json={"title": "Write docs"})

    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "title": "Write docs",
        "status": "todo",
        "priority": "medium",
    }


def test_create_task_rejects_empty_title(client: TestClient) -> None:
    response = client.post("/tasks", json={"title": ""})

    assert response.status_code == 422


def test_list_tasks_returns_all_in_creation_order(client: TestClient) -> None:
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["A", "B"]


def test_get_task_returns_existing_task(client: TestClient) -> None:
    client.post("/tasks", json={"title": "A"})

    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json()["title"] == "A"


def test_update_task_changes_only_sent_fields(client: TestClient) -> None:
    client.post("/tasks", json={"title": "A", "priority": "low"})

    response = client.patch("/tasks/1", json={"status": "done"})

    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "A", "status": "done", "priority": "low"}


def test_update_missing_task_returns_404(client: TestClient) -> None:
    response = client.patch("/tasks/99", json={"status": "done"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_delete_task_removes_it(client: TestClient) -> None:
    client.post("/tasks", json={"title": "A"})

    assert client.delete("/tasks/1").status_code == 204
    assert client.get("/tasks").json() == []


def test_delete_missing_task_returns_404(client: TestClient) -> None:
    response = client.delete("/tasks/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_stats_on_empty_store_returns_all_zeros(client: TestClient) -> None:
    response = client.get("/tasks/stats")

    assert response.status_code == 200
    assert response.json() == {"total": 0, "todo": 0, "in_progress": 0, "done": 0}


def test_stats_counts_one_task_per_status(client: TestClient) -> None:
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})
    client.post("/tasks", json={"title": "C"})
    client.patch("/tasks/2", json={"status": "in_progress"})
    client.patch("/tasks/3", json={"status": "done"})

    response = client.get("/tasks/stats")

    assert response.status_code == 200
    assert response.json() == {"total": 3, "todo": 1, "in_progress": 1, "done": 1}


def test_get_task_by_numeric_id_still_returns_that_task(client: TestClient) -> None:
    client.post("/tasks", json={"title": "A"})

    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "A", "status": "todo", "priority": "medium"}


def test_get_task_with_non_numeric_id_returns_422(client: TestClient) -> None:
    response = client.get("/tasks/not-an-id")

    assert response.status_code == 422
