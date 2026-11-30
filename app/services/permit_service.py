from ..repositories import permit_repository, vehicle_repository

class PermitError(Exception):
    pass

def apply_permit(user_id, vehicle_id):
    if not permit_repository.find_vehicle(vehicle_id, user_id):
        raise PermitError("Invalid vehicle")
    permit_repository.create_permit(vehicle_id, user_id)

def list_permits(user_id):
    return permit_repository.list_by_user(user_id)

def list_vehicles(user_id):
    return vehicle_repository.list_by_user(user_id)
