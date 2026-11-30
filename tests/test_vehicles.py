def test_ac1_register_vehicle(client, register_and_login):
    register_and_login()
    response = client.post("/vehicles/", data={
        "plate": "ABC123",
        "make": "Tesla",
        "model": "Model Y",
        "color": "Black"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"ABC123" in response.data


def test_ac2_invalid_plate(client, register_and_login):
    register_and_login()
    response = client.post("/vehicles/", data={
        "plate": "ABC@123456",
        "make": "Tesla",
        "model": "Model Y",
        "color": "Black"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Invalid plate" in response.data


def test_ac3_duplicate_plate(client, register_and_login):
    register_and_login()
    vehicle = {
        "plate": "ABC123",
        "make": "Tesla",
        "model": "Model Y",
        "color": "Black"
    }
    client.post("/vehicles/", data=vehicle)
    response = client.post("/vehicles/", data=vehicle,
                           follow_redirects=True)
    assert response.status_code == 200
    assert b"This plate is already registered" in response.data


def test_ac4_login_required(client):
    response = client.get("/vehicles/")
    assert response.status_code == 302
    assert "/auth/login" in response.location
