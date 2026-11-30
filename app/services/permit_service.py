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

def list_pending():
 return permit_repository.list_pending()


def decide_permit(permit_id, status):
 if status not in ("Approved", "Rejected"):
  raise PermitError("Invalid permit status")
 if not permit_repository.update_status(permit_id, status):
  raise PermitError("Permit not found or already decided")
