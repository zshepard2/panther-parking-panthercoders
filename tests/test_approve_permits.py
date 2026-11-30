from app.db import get_db
from test_permits import add_vehicle
from test_manage_lots import login_admin

def create_application(app, client, register_and_login):
 register_and_login()
 vehicle_id = add_vehicle(client, app)
 client.post("/permits/", data={"vehicle_id": vehicle_id})
 with app.app_context():
  return get_db().execute("SELECT id FROM permit WHERE vehicle_id = ?", (vehicle_id,)).fetchone()["id"]

def permit_status(app, permit_id):
 with app.app_context():
  return get_db().execute("SELECT status FROM permit WHERE id = ?", (permit_id,)).fetchone()["status"]

def test_ac1_view_pending(app, client, register_and_login):
 create_application(app, client, register_and_login)
 client.get("/auth/logout")
 login_admin(app, register_and_login)
 response = client.get("/permits/manage")
 assert response.status_code == 200
 assert b"TEST123" in response.data
 assert b"Pending" in response.data

def test_ac2_approve_permit(app, client, register_and_login):
 permit_id = create_application(app, client, register_and_login)
 client.get("/auth/logout")
 login_admin(app, register_and_login)
 response = client.post(f"/permits/manage/{permit_id}/decision", data={"status": "Approved"})
 assert response.status_code == 302
 assert permit_status(app, permit_id) == "Approved"

def test_ac3_reject_permit(app, client, register_and_login):
 permit_id = create_application(app, client, register_and_login)
 client.get("/auth/logout")
 login_admin(app, register_and_login)
 response = client.post(f"/permits/manage/{permit_id}/decision", data={"status": "Rejected"})
 assert response.status_code == 302
 assert permit_status(app, permit_id) == "Rejected"

def test_ac4_driver_denied(app, client, register_and_login):
 permit_id = create_application(app, client, register_and_login)
 assert client.get("/permits/manage").status_code == 403
 response = client.post(f"/permits/manage/{permit_id}/decision", data={"status": "Approved"})
 assert response.status_code == 403
 assert permit_status(app, permit_id) == "Pending"

def test_ac5_driver_views_decision(app, client, register_and_login):
 permit_id = create_application(app, client, register_and_login)
 with client.session_transaction() as session:
  driver_id = session["user_id"]
 client.get("/auth/logout")
 login_admin(app, register_and_login)
 response = client.post(f"/permits/manage/{permit_id}/decision", data={"status": "Approved"})
 assert response.status_code == 302
 with client.session_transaction() as session:
  session.clear()
  session["user_id"] = driver_id
 response = client.get("/permits/")
 assert response.status_code == 200
 assert b"Approved" in response.data
