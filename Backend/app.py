from flask import Flask
from flask_cors import CORS

from models import db

from routes.post_routes import post_bp
from routes.user_routes import user_bp
from routes.auth_routes import auth_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///pulsepost.db"

CORS(app)

db.init_app(app)

app.register_blueprint(post_bp)
app.register_blueprint(user_bp)
app.register_blueprint(auth_bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)