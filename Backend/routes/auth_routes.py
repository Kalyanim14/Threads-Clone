from flask import Blueprint, request, jsonify
from flask_bcrypt import Bcrypt

from models import db
from models.user import User

bcrypt = Bcrypt()

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/api/auth/signup", methods=["POST"])
def signup():
    data = request.json

    existing_user = User.query.filter_by(
        email=data["email"]
    ).first()

    if existing_user:
        return jsonify({
            "message": "Email already exists"
        }), 400

    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    user = User(
        username=data["username"],
        email=data["email"],
        password=hashed_password,
        bio="Hello there 👋",
        avatar="https://i.pravatar.cc/300"
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "Signup successful",
        "username": user.username,
        "id": user.id
    })

@auth_bp.route("/api/auth/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(
        email=data["email"]
    ).first()

    if not user:
        return jsonify({
            "message": "Invalid credentials"
        }), 401

    is_valid = bcrypt.check_password_hash(
        user.password,
        data["password"]
    )

    if not is_valid:
        return jsonify({
            "message": "Invalid credentials"
        }), 401

    return jsonify({
        "message": "Login successful",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "bio": user.bio,
            "avatar": user.avatar
        }
    })