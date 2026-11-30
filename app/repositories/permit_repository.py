from ..db import get_db

def find_vehicle(vehicle_id, user_id):
    return get_db().execute("SELECT * FROM vehicle WHERE id = ? AND user_id = ?", (vehicle_id, user_id)).fetchone()

def create_permit(vehicle_id, user_id):
    db = get_db()
    db.execute("INSERT INTO permit (vehicle_id, user_id) VALUES (?, ?)", (vehicle_id, user_id))
    db.commit()

def list_by_user(user_id):
    rows = get_db().execute("SELECT permit.*, vehicle.plate FROM permit JOIN vehicle ON permit.vehicle_id = vehicle.id WHERE permit.user_id = ?", (user_id,)).fetchall()
    return [dict(row) for row in rows]

def list_pending():
 rows = get_db().execute(
  "SELECT permit.*, vehicle.plate FROM permit JOIN vehicle ON permit.vehicle_id = vehicle.id WHERE permit.status = ?",
  ("Pending",)
 ).fetchall()
 return [dict(row) for row in rows]


def update_status(permit_id, status):
 db = get_db()
 result = db.execute(
  "UPDATE permit SET status = ? WHERE id = ? AND status = ?",
  (status, permit_id, "Pending")
 )
 db.commit()
 return result.rowcount == 1
