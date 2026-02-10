from sqlalchemy import Boolean, Column, Integer, String, ForeignKey
#sqlalchemy에서 데이터베이스 컬럼 타입 가져오기//Boolean-TF,Column-컬럼,Integer-숫자,String-문자열
from sqlalchemy.orm import declarative_base, relationship

from schema.request import CreateToDoRequest

#ORM모델 만들기 위한 기본 클래스 생성기 가져오기

Base = declarative_base()
#Base(부모 클래스) 생성

class ToDo(Base): #객체와 테이블 연결하는 핵심 구조
    __tablename__ = "todo" #테이블 이름 지정

    id = Column(Integer, primary_key=True, index=True)
    #각 투두를 유일하게 구분하기 위함//DB에서 행 하나 정확히 찾기 위함
    contents = Column(String(256), nullable=False)
    #문자열 컬럼, 최대 256글자, 반드시 값이 존재해야함
    is_done = Column(Boolean, nullable=False)
    #TF값, 완료 여부//할 일이 끝났는지 안 끝났는지 상태 저장
    user_id = Column(Integer, ForeignKey("user.id"))

    def __repr__(self): #repr메서드 - 이 객체를 print했을 때 어떻게 보일지 정의
        return f"ToDo(id={self.id}, contents={self.contents}, is_done={self.is_done}"

    @classmethod #요청 데이터를 ORM객체(투두)로 변환
    def create(cls, request: CreateToDoRequest) -> "ToDo" :
        return cls(
            contents= request.contents,
            is_done= request.is_done,

        )
    def done(self) -> "ToDo":
        self.is_done = True
        return self

    def undone(self) -> "ToDo":
        self.is_done = False
        return self

class User(Base): #유저 테이블 생성
    __tablename__ = "user" #테이블 이름

    id = Column(Integer, primary_key = True, index=True)
    username = Column(String(256), nullable=False)
    password = Column(String(256), nullable=False)
    todos = relationship("ToDo", lazy="joined") #투두와 유저 연결
    #유저 테이블과 투두 테이블 조회해서 사용

    @classmethod
    def create(cls, username: str, hashed_password: str)-> "User":
        return cls(
            username=username,
            password=hashed_password
        )


