from ..db import get_db


def list_all():
    rows = get_db().execute("SELECT * FROM lot ORDER BY name").fetchall()
    return [dict(r) for r in rows]


def create_lot(name, zone, capacity, occupied):
    db = get_db()
    db.execute("INSERT INTO lot (name, zone, capacity, occupied) VALUES (?, ?, ?, ?)", (name, zone, capacity, occupied))
    db.commit()


def update_lot(lot_id, name, zone, capacity, occupied):
    db = get_db()
    result = db.execute("UPDATE lot SET name=?, zone=?, capacity=?, occupied=? WHERE id=?", (name, zone, capacity, occupied, lot_id))
    db.commit()
    return result.rowcount
