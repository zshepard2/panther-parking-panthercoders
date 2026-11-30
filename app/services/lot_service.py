from sqlite3 import IntegrityError
"""Business rules for parking lots."""
from ..repositories import lot_repository

FILLING_THRESHOLD = 0.75  # 75% occupied or more = "filling"


def status_for(capacity, occupied):
    """Return 'open', 'filling' or 'full' for a lot.

    Story #5 acceptance criteria live in tests/test_lots.py.
    """
    if occupied >= capacity:
        return "full"
    if occupied / capacity >= FILLING_THRESHOLD:
        return "filling"
    return "open"


def lots_with_status():
    lots = lot_repository.list_all()
    for lot in lots:
        lot["status"] = status_for(lot["capacity"], lot["occupied"])
        lot["available"] = max(lot["capacity"] - lot["occupied"], 0)
    return lots


class LotError(Exception):
    pass


def validate_lot(name, zone, capacity, occupied):
    if not name or not zone:
        raise LotError("All fields are required")
    try:
        capacity = int(capacity)
        occupied = int(occupied)
    except (ValueError, TypeError):
        raise LotError("Invalid capacity or occupancy")
    if capacity <= 0:
        raise LotError("Invalid capacity")
    if occupied < 0 or occupied > capacity:
        raise LotError("Invalid occupancy")
    return capacity, occupied


def create_lot(name, zone, capacity, occupied):
    capacity, occupied = validate_lot(name, zone, capacity, occupied)
    try:
        lot_repository.create_lot(name, zone, capacity, occupied)
    except IntegrityError:
        raise LotError("Parking lot name already exists")


def update_lot(lot_id, name, zone, capacity, occupied):
    capacity, occupied = validate_lot(name, zone, capacity, occupied)
    try:
        updated = lot_repository.update_lot(lot_id, name, zone, capacity, occupied)
    except IntegrityError:
        raise LotError("Parking lot name already exists")
    if not updated:
        raise LotError("Parking lot not found")
