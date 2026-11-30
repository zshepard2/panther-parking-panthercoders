from app.db import get_db


def login_admin(app, register_and_login):
    register_and_login()
    with app.app_context():
        db = get_db()

        db.execute("UPDATE user SET role = 'admin'")

        db.commit()


def test_ac1_create_lot(app, client, register_and_login):
    login_admin(app, register_and_login)
    response = client.post("/lots/manage", data={
    "name": "New Campus Lot",
    "zone": "Student",
    "capacity": "100",
    "occupied": "20"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"New Campus Lot" in response.data


def test_ac2_update_lot(app, client, register_and_login):
    login_admin(app, register_and_login)
    response = client.post("/lots/manage/1/edit", data={
    "name": "Updated Campus Lot",
    "zone": "Student",
    "capacity": "300",
    "occupied": "50"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Updated Campus Lot" in response.data


def test_ac3_invalid_capacity(app, client, register_and_login):
    login_admin(app, register_and_login)
    response = client.post("/lots/manage", data={
    "name": "Invalid Lot",
    "zone": "Student",
    "capacity": "-10",
    "occupied": "0"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Invalid capacity" in response.data


def test_ac4_driver_denied(client, register_and_login):
    register_and_login()
    response = client.get("/lots/manage")
    assert response.status_code == 403
