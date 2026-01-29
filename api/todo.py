from fastapi import Depends, HTTPException, Body, APIRouter
from typing import List

from sqlalchemy.orm import Session

from database.connection import get_db
from database.orm import ToDo
from database.repository import ToDoRepository
from main import app
from schema.request import CreateToDoRequest
from schema.response import ToDoListSchema, ToDoSchema

router = APIRouter(prefix="/todos") #반복되는 todos 제거 가능
#app 변수 -> router
@router.get("" ,  status_code = 200) #todos주소설정// 로 GET요청 오면 함수 실행
def get_todos_handler(
    order: str | None = None,
    todo_repo: ToDoRepository = Depends(ToDoRepository),
) -> ToDoListSchema:
    todos: List[ToDo] = todo_repo.get_todos()
    #ret = list(todo_data.values()) 위의 코드를 추가하면 지울 수 O

    if order and order == "DESC":
        return ToDoListSchema(
            todos=[ToDoSchema.from_orm(todo) for todo in todos[::-1]] #응답 구조 통일(고정)
        )
    return ToDoListSchema(
        todos=[ToDoSchema.from_orm(todo) for todo in todos]
    )


@router.get("/{todo_id}",  status_code = 200) #GET 단일 조회
def get_todo_handler(todo_id: int,
    todo_repo: ToDoRepository = Depends(ToDoRepository),
)-> ToDoSchema:
    todo: ToDo | None = todo_repo.get_todo_by_todo_id(todo_id= todo_id) #DB에서 id가 todo_id인 행을 찾음(없으면 None)
    if todo:
        return ToDoSchema.from_orm(todo) #있으면 orm 객체를 schema로 변환해서 반환
    raise HTTPException(status_code = 404, detail = "ToDo Not Found")
    #없으면 리소스 없음이므로 404


@router.post("", status_code = 201)
def create_todo_handler(
        request: CreateToDoRequest,
        todo_repo: ToDoRepository = Depends(ToDoRepository),
    ) -> ToDoSchema:
    todo: ToDo = ToDo.create(request=request) #여기까지는 id=None
    todo: ToDo = todo_repo.create_todo(todo=todo) #여기부터 id=int
    return ToDoSchema.from_rom(todo)


@router.patch("/{todo_id}", status_code = 200)
def update_todo_handler(
        todo_id: int,
        is_done: bool= Body(...,embed=True),
        todo_repo: ToDoRepository = Depends(ToDoRepository),
):
    todo: ToDo | None = todo_repo.get_todo_by_todo_id(session=session, todo_id=todo_id)  # DB에서 id가 todo_id인 행을 찾음(없으면 None)
    if todo:
        #update 처리
        todo.done() if is_done else todo.undone()
        todo: ToDo = todo_repo.update_todo(todo=todo)
        return ToDoSchema.from_orm(todo)
        """동일한 의미// if is_done is True:
            todo.done()
        else:
            todo.undone()"""

        return ToDoSchema.from_orm(todo)  # 있으면 orm 객체를 한버schema로 변환해서 반환
    raise HTTPException(status_code=404, detail="ToDo Not Found")
    # 없으면 리소스 없음이므로 404


@router.delete("/{todo_id}", status_code = 204)
def delete_todo_handler(
        todo_id: int,
        todo_repo: ToDoRepository = Depends(ToDoRepository),
):
    todo: ToDo | None = todo_repo.get_todo_by_todo_id(todo_id=todo_id)  # DB에서 id가 todo_id인 행을 찾음(없으면 None)
    if not todo:
        raise HTTPException(status_code=404, detail="ToDo Not Found")
    todo_repo.delete_todo(todo_id=todo_id) #delete 처리
