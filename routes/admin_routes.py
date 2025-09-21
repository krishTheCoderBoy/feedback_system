from flask import Blueprint, render_template, request, redirect, session, flash, send_file
from core.database import db
from models.admin import Admin
from models.feedback import Feedback
from models.course import Course
from models.student import Student

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin/register", methods=["GET", "POST"])
def register_admin():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        # check if exists
        if Admin.query.filter_by(email=email).first():
            flash("Email already exists.", "danger")
        else:
            admin = Admin(name=name, email=email, password=password)
            db.session.add(admin)
            db.session.commit()
            flash("Admin registered successfully! Please login.", "success")
            return redirect("/admin/login")

    return render_template("admin_register.html")

@admin_bp.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        admin = Admin.query.filter_by(email=email, password=password).first()
        if admin:
            session["admin_id"] = admin.admin_id
            flash("Admin login successful!", "success")
            return redirect("/admin/view_feedback")
        else:
            flash("Invalid credentials", "danger")

    return render_template("admin_login.html")


@admin_bp.route("/admin/logout")
def admin_logout():
    session.pop("admin_id", None)
    return render_template("logout.html")


@admin_bp.route("/admin/view_feedback")
def view_feedback():
    if "admin_id" not in session:
        return redirect("/admin/login")

    feedbacks = Feedback.query.all()
    return render_template("admin_feedback.html", feedback=feedbacks)
