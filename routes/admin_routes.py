from flask import Blueprint, render_template, request, redirect, session, flash
from core.database import db
from models.admin import Admin
from models.feedback import Feedback
from werkzeug.security import generate_password_hash, check_password_hash

admin_bp = Blueprint("admin", __name__)

# ---------------- Register Admin ----------------
@admin_bp.route("/admin/register", methods=["GET", "POST"])
def register_admin():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"].lower().strip()
        password = request.form["password"]

        # check if exists
        if Admin.query.filter_by(email=email).first():
            flash("⚠️ Email already exists.", "danger")
        else:
            hashed_password = generate_password_hash(password)
            admin = Admin(name=name, email=email, password=hashed_password)
            db.session.add(admin)
            db.session.commit()
            flash("✅ Admin registered successfully! Please login.", "success")
            return redirect("/admin/login")

    return render_template("admin_register.html")


# ---------------- Login Admin ----------------
@admin_bp.route("/admin/login", methods=["GET", "POST"])
def login_admin():
    if request.method == "POST":
        email = request.form["email"].lower().strip()
        password = request.form["password"]

        admin = Admin.query.filter_by(email=email).first()

        # ✅ Check if email exists & password matches
        if admin and check_password_hash(admin.password, password):
            session["admin_id"] = admin.admin_id
            flash("👋 Welcome Admin!", "success")
            return redirect("/admin/view_feedback")
        else:
            flash("❌ Invalid email or password", "danger")

    return render_template("admin_login.html")

# ---------------- Logout Admin ----------------
@admin_bp.route("/admin/logout")
def admin_logout():
    session.pop("admin_id", None)
    flash("👋 Logged out successfully", "info")
    return redirect("/")


# ---------------- View Feedback ----------------
@admin_bp.route("/admin/view_feedback", methods=["GET"])
def view_feedback():
    if "admin_id" not in session:
        flash("⚠️ Please login first.", "warning")
        return redirect("/admin/login")

    feedbacks = Feedback.query.all()
    return render_template("admin_feedback.html", feedback=feedbacks)
