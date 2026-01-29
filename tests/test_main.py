from fastapi.testclient import TestClient

from database.orm import ToDo
from database.repository import ToDoRepository
from main import app

#client = TestClient(app=app) client를 fixture 적용하여 삭제가능


def test_health_check(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"ping":"pong"}
    #pingpong으로 리턴되는지 검증

#전체 조회 api test
def test_get_todos(client, mocker):
    #order=ASC
    mocker.patch.object(ToDoRepository, "api.todo.get_todos", return_value=[
        ToDo(id=1, contents="FastAPI Section 0", is_done=True),
        ToDo(id=2, contents="FastAPI Section 1", is_done=False),
        #mocking
    ])
    response = client.get("/todos") #패스를 todos로 바꿈
    assert response.status_code == 200
    assert response.json() == {
        "todos": [
            {"id" : 1, "contents": "FastAPI Section 0", "is_done": True},
            {"id": 2, "contents": "FastAPI Section 1", "is_done": False},
             #False인 경우:failed
        ]
    } #반환 부분:todos, 데이터를 리스트 형태로

    #order=DESC
    response = client.get("/todos?order=DESC") #역정렬
    assert response.status_code == 200
    assert response.json() == {
        "todos": [
            {"id": 2, "contents": "FastAPI Section 1", "is_done": False},
            {"id": 1, "contents": "FastAPI Section 0", "is_done": True},
        ]
    }

def test_get_todo(client, mocker):
    #200
    mocker.patch.object(
        ToDoRepository,
        "api.todo.get_todo_by_todo_id",
        return_value=ToDo(id=1, contents="todo",is_done=True),
    )
    response = client.get("/todos/1")
    assert response.status_code == 200
    assert response.json() == {"id" : 1, "content" : "todo", "is_done" : True}

    #404
    mocker.patch.object(
        ToDoRepository,
        "api.todo.get_todo_by_todo_id",
        return_value=None)
    response = client.get("/todos/1")
    assert response.status_code == 404
    assert response.json() == {"detail":"ToDo Not Found"}

def test_create_todo(client, mocker):
    create_spy = mocker.spy(ToDo, "create")
    mocker.patch.object(
        ToDoRepository,
        "api.todo.create_todo",
        return_value=ToDo(id=1, contents="todo", is_done=True),
    )
#request body 요청 해야함(생성이기 때문에)
    body = {
        "contents":"test",
        "is_done":False,
    }

    response = client.post("/todos", json=body) #서브 path없이 todos요청 보내면 됨

    assert create_spy.spy_return.id is None
    assert create_spy.spy_return.contents == "test"
    assert create_spy.spy_return.is_done is False

    assert response.status_code == 201
    assert response.json() == {"id": 1, "contents": "todo", "is_done": True}

def test_update_todo(client, mocker):
    #200
    mocker.patch.object(
        ToDoRepository,
        "api.todo.get_todo_by_todo_id",
        return_value=ToDo(id=1, contents="todo", is_done=True),
    )
    undone = mocker.patch.object(ToDo, "undone") #done/undone 확인
    mocker.patch(
        "api.todo.update_todo",
        return_value=ToDo(id=1, contents="todo", is_done=False),
    )
    response = client.patch("/todos/1", json={"is_done":False})

    #api 호출 이후 undone 호출 됐는지 검증하는 코드-> 정말 undone이 실행됐는지?
    undone.assert_called_once_with()

    assert response.status_code == 200
    assert response.json() == {"id": 1, "content": "todo", "is_done": False}

    # 404
    mocker.patch.object(
        ToDoRepository,
        "api.todo.get_todo_by_todo_id",
        return_value=None)
    response = client.patch("/todos/1", json={"is_done":True})
    assert response.status_code == 404
    assert response.json() == {"detail": "ToDo Not Found"}

def test_delete_todo(client, mocker):
    # 204
    mocker.patch.object(
        ToDoRepository,
        "api.todo.get_todo_by_todo_id",
        return_value=ToDo(id=1, contents="todo", is_done=True),
    )
    mocker.patch.object(ToDoRepository, "api.todo.delete_todo", return_value=None)
    response = client.delete("/todos/1")
    assert response.status_code == 204
    assert response.json() == {"id": 1, "content": "todo", "is_done": True}

    # 404
    mocker.delete(ToDoRepository,"api.todo.get_todo_by_todo_id", return_value=None)
    response = client.get("/todos/1")
    assert response.status_code == 404
    assert response.json() == {"detail": "ToDo Not Found"}