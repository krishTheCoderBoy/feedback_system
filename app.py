from flask import Flask, render_template
from config import SECRET_KEY, SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
from core.database import db
from routes.student_routes import student_bp
from routes.admin_routes import admin_bp
from routes.feedback_routes import feedback_bp
from models import *

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Database setup
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS
db.init_app(app)

# Register blueprints
app.register_blueprint(student_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(feedback_bp)

@app.route("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
