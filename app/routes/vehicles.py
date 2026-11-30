from flask import Blueprint, flash, g, redirect, render_template, request, url_for
from .auth import login_required
from ..services import vehicle_service
from ..services.vehicle_service import VehicleError

bp = Blueprint("vehicles", __name__, url_prefix="/vehicles")


@bp.route("/", methods=("GET", "POST"))
@login_required
def index():
    if request.method == "POST":
        try:
            vehicle_service.register_vehicle(
                g.user["id"],
                request.form.get("plate"),
                request.form.get("make"),
                request.form.get("model"),
                request.form.get("color")
            )
            flash("Vehicle registered successfully.")
        except VehicleError as e:
            flash(str(e))

        return redirect(url_for("vehicles.index"))

    vehicles = vehicle_service.list_vehicles(g.user["id"])
    return render_template("vehicles.html", vehicles=vehicles)
