from app.db import get_db


def add_vehicle(client, app):
    client.post("/vehicles/", data={
    "plate": "TEST123",
    "make": "Tesla",
    "model": "Model Y",
    "color": "Black"
    })
    with app.app_context():
        return get_db().execute(
    "SELECT id FROM vehicle WHERE plate = ?",
    ("TEST123",)
    ).fetchone()["id"]


def test_ac1_apply_permit(client, app, register_and_login):
    register_and_login()
    vehicle_id = add_vehicle(client, app)
    response = client.post("/permits/", data={
    "vehicle_id": vehicle_id
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Permit application submitted" in response.data


def test_ac2_pending_status(client, app, register_and_login):
    register_and_login()
    vehicle_id = add_vehicle(client, app)
    response = client.post("/permits/", data={
    "vehicle_id": vehicle_id
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Pending" in response.data


def test_ac3_other_vehicle_denied(client, app, register_and_login):
    register_and_login()
    vehicle_id = add_vehicle(client, app)
    client.get("/auth/logout")
    register_and_login(email="other@pvamu.edu")
    response = client.post("/permits/", data={
    "vehicle_id": vehicle_id
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Invalid vehicle" in response.data


def test_ac4_view_permits(client, app, register_and_login):
    register_and_login()
    vehicle_id = add_vehicle(client, app)
    client.post("/permits/", data={
    "vehicle_id": vehicle_id
    })
    response = client.get("/permits/")
    assert response.status_code == 200
    assert b"TEST123" in response.data
    assert b"Pending" in response.data


def test_ac5_login_required(client):
    response = client.get("/permits/")
    assert response.status_code == 302
    assert "/auth/login" in response.location
