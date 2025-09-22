from datetime import datetime
from database import SessionLocal
from models import Post

def check_and_publish_posts():

    db = SessionLocal()
    try:
        now = datetime.utcnow()
        posts_to_publish = db.query(Post).filter(
            Post.scheduled_time <= now,
            Post.status == "scheduled"
        ).all()

        if not posts_to_publish:
            print(f"{datetime.now()}: No posts to publish.")
            return

        for post in posts_to_publish:
            print(f"Publishing Post ID: {post.id} to platforms: {post.target_platforms}")
            post.status = "published"
            db.commit()
            print(f"Post ID: {post.id} has been published successfully.")

    finally:
        db.close()