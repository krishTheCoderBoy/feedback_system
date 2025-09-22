from flask import Blueprint, render_template, request, redirect, session, flash
from core.database import db
from models.feedback import Feedback
from models.course import Course
from sqlalchemy.exc import IntegrityError

feedback_bp = Blueprint("feedback", __name__)

@feedback_bp.route("/submit_feedback", methods=["GET", "POST"])
def submit_feedback():
    # ✅ Require login
    if "student_id" not in session:
        flash("⚠️ Please login first.", "warning")
        return redirect("/login")

    # ✅ Always fetch courses for dropdown
    courses = Course.query.all()

    if request.method == "POST":
        # ✅ Only process form data on POST
        course_id = request.form["course_id"]
        trainer_name = request.form["trainer_name"]

        overall = request.form["overall_rating"]
        content = request.form["content_rating"]
        presentation = request.form["presentation_rating"]
        participation = request.form["participation_rating"]
        comments = request.form["comments"]

        # ✅ Prevent duplicate feedback (app-level check)
        existing = Feedback.query.filter_by(
            student_id=session["student_id"], 
            course_id=course_id
        ).first()

        if existing:
            flash("⚠️ You have already submitted feedback for this course.", "danger")
        else:
            fb = Feedback(
                student_id=session["student_id"],
                course_id=course_id,
                trainer_name=trainer_name,
                overall_rating=overall,
                content_rating=content,
                presentation_rating=presentation,
                participation_rating=participation,
                comments=comments
            )

            try:
                db.session.add(fb)
                db.session.commit()
                flash("✅ Feedback submitted successfully!", "success")
            except IntegrityError:
                db.session.rollback()
                flash("⚠️ Duplicate feedback not allowed.", "danger")

        return redirect("/submit_feedback")

    # ✅ If GET request → just render form with courses
    return render_template("submit_feedback.html", courses=courses)
