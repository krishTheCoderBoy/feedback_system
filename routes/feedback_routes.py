from flask import Blueprint, render_template, request, redirect, session, flash
from core.database import db
from models.feedback import Feedback
from models.course import Course

feedback_bp = Blueprint("feedback", __name__)

@feedback_bp.route("/submit_feedback", methods=["GET", "POST"])
def submit_feedback():
    if "student_id" not in session:
        return redirect("/login")

    courses = Course.query.all()   # ✅ fetch courses

    if request.method == "POST":
        course_id = request.form["course_id"]
        trainer_name = request.form["trainer_name"]

        overall = request.form["overall_rating"]
        content = request.form["content_rating"]
        presentation = request.form["presentation_rating"]
        participation = request.form["participation_rating"]
        comments = request.form["comments"]

        # Prevent duplicate submission
        existing = Feedback.query.filter_by(
            student_id=session["student_id"], course_id=course_id
        ).first()
        if existing:
            flash("Feedback already submitted for this course.", "danger")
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
            db.session.add(fb)
            db.session.commit()
            flash("Feedback submitted successfully!", "success")
            return redirect("/submit_feedback")

    return render_template("submit_feedback.html", courses=courses)
