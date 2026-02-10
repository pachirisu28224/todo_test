from fastapi import FastAPI
#FastAPI라는 도구 가져오기
from pydantic import BaseModel
from api import todo, user

from api import todo

app=FastAPI()
#FastAPI로 서버 하나 만들기//app(서버)에 url(주소)과 기능 계속 붙여나감
app.include_router(todo.router)
app.include_router(user.router)
#router 연결

@app.get("/") #GET 방식으로 /에 요청하면 아래 함수를 실행하라
def health_check_handler(): #/로 요청 오면 JSON 데이터 반환//서버가 잘 살아있는지 확인용
    return {"ping":"pong"}

