# Import the shared Base class from database.py
from .database import Base

# Import SQLAlchemy column types
from sqlalchemy import Column, Integer, String, DateTime


# Database model representing a blog post
class DBPost(Base):

    # Name of the table in the database
    __tablename__ = "posts"

    # Primary key for uniquely identifying each post
    id = Column(Integer, primary_key=True, index=True)

    # URL of the post image
    image_URL = Column(String)

    # Title of the blog post
    title = Column(String)

    # Main content/body of the post
    content = Column(String)

    # Name of the post creator
    creator = Column(String)

    # Date and time when the post was created
    timestamp = Column(DateTime)