from ..db import get_db


def find_by_plate(plate):
    row = get_db().execute(
        "SELECT * FROM vehicle WHERE plate = ?",
        (plate,)
    ).fetchone()
    return dict(row) if row else None


def list_by_user(user_id):
    rows = get_db().execute(
        "SELECT * FROM vehicle WHERE user_id = ?",
        (user_id,)
    ).fetchall()
    return [dict(row) for row in rows]


def create_vehicle(user_id, plate, make, model, color):
    db = get_db()
    db.execute(
        "INSERT INTO vehicle (user_id, plate, make, model, color) VALUES (?, ?, ?, ?, ?)",
        (user_id, plate, make, model, color)
    )
    db.commit()
