from flask import Blueprint, jsonify

from models.user import User
from models.post import Post

user_bp = Blueprint("users", __name__)

@user_bp.route("/api/users/<username>", methods=["GET"])
def get_profile(username):
    user = User.query.filter_by(
        username=username
    ).first()

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    posts = Post.query.filter_by(
        user_id=user.id
    ).all()

    return jsonify({
        "id": user.id,
        "username": user.username,
        "bio": user.bio,
        "avatar": user.avatar,
        "posts": [
            {
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "mood": post.mood
            }
            for post in posts
        ]
    })