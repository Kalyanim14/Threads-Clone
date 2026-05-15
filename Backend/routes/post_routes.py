from flask import Blueprint, jsonify, request

from models import db
from models.post import Post

from services.mood_service import detect_mood

post_bp = Blueprint("posts", __name__)

# CREATE POST
@post_bp.route("/api/posts", methods=["POST"])
def create_post():

    data = request.json

    mood = detect_mood(data["content"])

    post = Post(
        title=data["title"],
        content=data["content"],
        mood=mood,
        username=data["username"],
        user_id=data["user_id"]
    )

    db.session.add(post)

    db.session.commit()

    return jsonify({
        "message": "Post created"
    })


# GET ALL POSTS
@post_bp.route("/api/posts", methods=["GET"])
def get_posts():

    posts = Post.query.order_by(
        Post.id.desc()
    ).all()

    return jsonify([
        {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "mood": post.mood,
            "username": post.username
        }
        for post in posts
    ])


# GET SINGLE POST
@post_bp.route("/api/posts/<int:id>", methods=["GET"])
def get_single_post(id):

    post = Post.query.get(id)

    if not post:
        return jsonify({
            "message": "Post not found"
        }), 404

    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "mood": post.mood,
        "username": post.username
    })


# UPDATE POST
@post_bp.route("/api/posts/<int:id>", methods=["PUT"])
def update_post(id):

    data = request.json

    post = Post.query.get(id)

    if not post:
        return jsonify({
            "message": "Post not found"
        }), 404

    post.title = data["title"]
    post.content = data["content"]

    db.session.commit()

    return jsonify({
        "message": "Post updated"
    })


# DELETE POST
@post_bp.route("/api/posts/<int:id>", methods=["DELETE"])
def delete_post(id):

    post = Post.query.get(id)

    if not post:
        return jsonify({
            "message": "Post not found"
        }), 404

    db.session.delete(post)

    db.session.commit()

    return jsonify({
        "message": "Post deleted"
    })


# GET POSTS BY MOOD
@post_bp.route("/api/posts/mood/<mood>", methods=["GET"])
def get_posts_by_mood(mood):

    posts = Post.query.filter_by(
        mood=mood
    ).all()

    return jsonify([
        {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "mood": post.mood,
            "username": post.username
        }
        for post in posts
    ])