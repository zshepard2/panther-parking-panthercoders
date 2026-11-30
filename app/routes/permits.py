from flask import Blueprint, flash, g, redirect, render_template, request, url_for
from .auth import login_required
from ..services import permit_service
from ..services.permit_service import PermitError

bp = Blueprint("permits", __name__, url_prefix="/permits")

@bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    user_id = g.user["id"]
    if request.method == "POST":
        try:
            permit_service.apply_permit(user_id, request.form.get("vehicle_id"))
            flash("Permit application submitted")
        except PermitError as e:
            flash(str(e))
        return redirect(url_for("permits.index"))
    return render_template("permits.html", permits=permit_service.list_permits(user_id), vehicles=permit_service.list_vehicles(user_id))

from flask import abort

@bp.route("/manage")
@login_required
def manage():
 if g.user["role"] != "admin":
  abort(403)
 return render_template("manage_permits.html", permits=permit_service.list_pending())


@bp.route("/manage/<int:permit_id>/decision", methods=["POST"])
@login_required
def decision(permit_id):
 if g.user["role"] != "admin":
  abort(403)
 try:
  permit_service.decide_permit(permit_id, request.form.get("status"))
  flash("Permit status updated successfully")
 except permit_service.PermitError as e:
  flash(str(e))
 return redirect(url_for("permits.manage"))
