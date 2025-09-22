import os
import uuid
from datetime import datetime
from fastapi import FastAPI, Depends, File, UploadFile, Form, HTTPException
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler

import models
from database import SessionLocal, engine
from scheduler import check_and_publish_posts

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# --- Dependency to get a database session ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- API Endpoints ---

@app.get("/")
def read_root():
    return {"message": "Welcome to the Social Post Scheduler API go to http://127.0.0.1:8000/docs"}

@app.post("/posts/schedule/")
async def schedule_post(
    text: str = Form(...),
    scheduled_time: datetime = Form(...),
    platforms: str = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    UPLOAD_DIRECTORY = "./uploads"
    if not os.path.exists(UPLOAD_DIRECTORY):
        os.makedirs(UPLOAD_DIRECTORY)
        
    file_extension = os.path.splitext(image.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIRECTORY, unique_filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await image.read())

    new_post = models.Post(
        text_content=text,
        image_filename=unique_filename,
        target_platforms=platforms,
        scheduled_time=scheduled_time,
        status="scheduled"
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return {"message": "Post scheduled successfully!", "post_id": new_post.id}


@app.get("/posts/")
def list_posts(db: Session = Depends(get_db)):

    posts = db.query(models.Post).all()
    if not posts:
        return {"message": "No posts found."}
    return posts


@app.on_event("startup")
def start_scheduler():
    scheduler = BackgroundScheduler()
    # Schedule the job to run every 1 minute
    scheduler.add_job(check_and_publish_posts, 'interval', minutes=1)
    scheduler.start()
    print("APScheduler started...")