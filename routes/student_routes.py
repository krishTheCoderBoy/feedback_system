from flask import Blueprint, render_template, request, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from core.database import db
from models.student import Student

student_bp = Blueprint("student", __name__)

@student_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        if Student.query.filter_by(email=email).first():
            flash("Email already exists.", "danger")
        else:
            hashed_password = generate_password_hash(password)
            new_student = Student(name=name, email=email, password=hashed_password)
            db.session.add(new_student)
            db.session.commit()
            flash("Registration successful! Please log in.", "success")
            return redirect("/login")

    return render_template("register.html")

@student_bp.route("/student/home")
def student_home():
    if "student_id" not in session:
        return redirect("/login")

    # Example: fetch completed courses and recent feedback
    from models.course import Course
    from models.feedback import Feedback
    from models.student import Student

    student_id = session["student_id"]
    completed = []  # placeholder list of dicts for template
    feedbacks = Feedback.query.filter_by(student_id=student_id).all()

    for fb in feedbacks:
        completed.append({
            "course_name": fb.course.course_name,
            "progress": 100  # or dynamic if you track completion %
        })

    return render_template("student_home.html", recent=feedbacks, completed=completed)
@student_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        student = Student.query.filter_by(email=email).first()
        if student and check_password_hash(student.password, password):
            session["student_id"] = student.student_id
            return redirect("/student/home")   # ✅ send them to dashboard
        else:
            flash("Invalid credentials", "danger")

    return render_template("login.html")


@student_bp.route("/logout")
def logout():
    session.pop("student_id", None)
    return render_template("logout.html")



