import re
from ..repositories import vehicle_repository


class VehicleError(Exception):
    pass


def register_vehicle(user_id, plate, make, model, color):
    plate = (plate or "").strip().upper()
    make = (make or "").strip()
    model = (model or "").strip()
    color = (color or "").strip()

    if not re.fullmatch(r"[A-Z0-9]{2,8}", plate):
        raise VehicleError("Invalid plate")

    if not make or not model or not color:
        raise VehicleError("All fields are required")

    if vehicle_repository.find_by_plate(plate):
        raise VehicleError("This plate is already registered")

    vehicle_repository.create_vehicle(
        user_id, plate, make, model, color
    )


def list_vehicles(user_id):
    return vehicle_repository.list_by_user(user_id)
