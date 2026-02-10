from typing import List

from fastapi import Depends
from sqlalchemy import select, delete
from sqlalchemy.orm import  Session

from database.connection import get_db
from database.orm import ToDo, User


class ToDoRepository:
    def __init__(self,session: Session= Depends(get_db)):
        self.session = session

    def get_todos(self) -> List[ToDo]:
        return list(self.scalars(select(ToDo)))

    def get_todo_by_todo_id(self, todo_id: int) -> ToDo | None:
        return self.session.scalar(select(ToDo).where(ToDo.id == todo_id))

    def create_todo(self, todo: ToDo) -> ToDo: #생성한 orm 객체를 session에 추가
        self.session.add(instance=todo) #session에 데이터 쌓이게 되고
        self.session.commit() #db에 저장
        self.session.refresh(instance=todo) #db에서 읽어오게됨-> todo_id 결정, 반영
        return todo

    def update_todo(self: Session, todo: ToDo) -> ToDo:
        self.session.add(instance=todo)
        self.session.commit()
        self.session.refresh(instance=todo)
        return todo

    def delete_todo(self, todo_id: int)-> None:
        self.session.execute(delete(ToDo).where(ToDo.id == todo_id))
        self.session.commit()


class UserRepository:
    def __init__(self,session: Session= Depends(get_db)):
        self.session = session

    def save_user(self, user:User)-> User:
        self.session.add(instance=user)  # session에 데이터 쌓이게 되고
        self.session.commit()  # db에 저장
        self.session.refresh(instance=user)  # db에서 읽어오게됨-> todo_id 결정, 반영
        return user
