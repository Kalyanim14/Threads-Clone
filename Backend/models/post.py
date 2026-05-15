from models import db

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200))

    content = db.Column(db.Text)

    mood = db.Column(db.String(50))

    username = db.Column(db.String(100))

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )