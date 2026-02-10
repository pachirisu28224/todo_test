#GET todos API가 어떤식으로 응답해야하는지 schema 정의하려고 함
from typing import List
from pydantic import BaseModel


class ToDoSchema(BaseModel):
    id : int
    contents : str
    is_done : bool

    class Config:
        orm_mode = True #'from_attributes'로 이름 바뀜//경고 뜸

class ToDoListSchema(BaseModel):
    todos : List[ToDoSchema]


class UserSchema(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True