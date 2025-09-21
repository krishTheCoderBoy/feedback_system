from app import db, app
from models.course import Course

with app.app_context():
    courses = [
        ("DSA", "Prof. Sharma"),
        ("Python", "Dr. Gupta"),
        ("AI", "Prof. Mehta"),
        ("Deep Learning", "Dr. Iyer"),
        ("DevOps", "Mr. Verma")
    ]

    for cname, tname in courses:
        if not Course.query.filter_by(course_name=cname).first():
            db.session.add(Course(course_name=cname, trainer_name=tname))

    db.session.commit()
    print("✅ Courses inserted")
