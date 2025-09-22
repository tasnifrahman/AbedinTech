from sqlalchemy import Column, Integer, String, DateTime, Enum
from database import Base
import enum

class PostStatus(str, enum.Enum):
    SCHEDULED = "scheduled"
    PUBLISHED = "published"
    FAILED = "failed"

class Post(Base):
    __tablename__ = "scheduled_posts"

    id = Column(Integer, primary_key=True, index=True)
    text_content = Column(String)
    image_filename = Column(String)
    target_platforms = Column(String)
    scheduled_time = Column(DateTime)
    status = Column(String, default=PostStatus.SCHEDULED)