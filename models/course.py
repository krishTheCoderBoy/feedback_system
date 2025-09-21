from core.database import db

class Course(db.Model):
    __tablename__ = "courses"

    course_id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100), nullable=False, unique=True)
    trainer_name = db.Column(db.String(100), nullable=True)

    # ✅ Relationship back to Feedback
    # feedbacks = db.relationship("Feedback", backref="course_obj", lazy=True)
