#client를 fixture로 이용할 수 있게끔 하는 코드 만드는 것이 목적
import pytest

from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app=app)