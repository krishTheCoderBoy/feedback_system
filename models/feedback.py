from core.database import db

class Feedback(db.Model):
    __tablename__ = "feedback"

    feedback_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.student_id"), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey("courses.course_id"), nullable=False)
    trainer_name = db.Column(db.String(100), nullable=True)

    overall_rating = db.Column(db.Integer, nullable=False)
    content_rating = db.Column(db.Integer, nullable=False)
    presentation_rating = db.Column(db.Integer, nullable=False)
    participation_rating = db.Column(db.Integer, nullable=False)
    comments = db.Column(db.Text, nullable=True)

    # ✅ Relationship to Course
    course = db.relationship("Course", backref="feedbacks", lazy=True)
