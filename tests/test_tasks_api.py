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


def test_get_missing_task_returns_404(client: TestClient) -> None:
    response = client.get("/tasks/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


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
