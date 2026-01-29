from sqlalchemy import create_engine
#DB를 쉽게 다루게 해주는 라이브러리//DB와 연결해주는 엔진 만드는 함수
from sqlalchemy.orm import sessionmaker
#나중에 DB에 실제로 명령을 보내는 도구를 만들 때 사용

DATABASE_URL = "mysql+pymysql://root:todos@127.0.0.1:3306/todos"
#DB종류+드라이버://아이디:비밀번호@주소:포트/DB이름--> 내 컴퓨터의 MYSQL의 todos DB에 root 계정으로 접속

engine = create_engine(DATABASE_URL, echo=True)
#DB와 연결할 수 있는 엔진 객체 생성//echo--> 실제로 실행되는 SQL 문을 터미널에 보여줌

SessionFactory = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#데이터베이스와 대화할 수 있는 세션을 만들어주는 공장을 설정하는 코드

def get_db(): #파이썬 generator 생성//실습 후 추가 학습 권장
    session = SessionFactory()
    try:
        yield session
    finally:
        session.close()
