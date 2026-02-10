def test_health_check(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"ping":"pong"}
    #pingpong으로 리턴되는지 검증