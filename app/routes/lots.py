from flask import Blueprint, render_template

from ..services import lot_service

bp = Blueprint("lots", __name__, url_prefix="/lots")


@bp.route("/")
def index():
    return render_template("lots.html", lots=lot_service.lots_with_status())


from flask import request, redirect, url_for, flash, g, abort
from .auth import login_required

@bp.route("/manage", methods=("GET", "POST"))
@login_required
def manage():
    if g.user["role"] != "admin":
        abort(403)
    if request.method == "POST":
        try:
            lot_service.create_lot(request.form.get("name"), request.form.get("zone"), request.form.get("capacity"), request.form.get("occupied"))
            flash("Parking lot created successfully")
        except lot_service.LotError as e:
            flash(str(e))
        return redirect(url_for("lots.manage"))
    return render_template("manage_lots.html", lots=lot_service.lots_with_status())

@bp.route("/manage/<int:lot_id>/edit", methods=("POST",))
@login_required
def edit(lot_id):
    if g.user["role"] != "admin":
        abort(403)
    try:
        lot_service.update_lot(lot_id, request.form.get("name"), request.form.get("zone"), request.form.get("capacity"), request.form.get("occupied"))
        flash("Parking lot updated successfully")
    except lot_service.LotError as e:
        flash(str(e))
    return redirect(url_for("lots.manage"))
