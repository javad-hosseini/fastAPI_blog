# Import the request schema used for creating a new post
from routers.schemas import PostBase

# Import SQLAlchemy Session type for database operations
from sqlalchemy.orm import Session

# Import the database model representing the posts table
from database.models import DBPost

# Import datetime for generating timestamps
import datetime

from fastapi import HTTPException, status

# Create and save a new blog post in the database
def create(db: Session, request: PostBase) -> DBPost:

    # Create a new ORM object using the incoming request data
    new_post = DBPost(

        # Copy the image URL from the request
        image_URL=request.image_URL,

        # Copy the title from the request
        title=request.title,

        # Copy the content from the request
        content=request.content,

        # Copy the creator name from the request
        creator=request.creator,

        # Automatically set the creation time
        timestamp=datetime.datetime.now(),
    )

    # Add the new post to the current database session
    db.add(new_post)

    # Persist the changes to the database
    db.commit()

    # Reload the object from the database
    # This ensures generated values like ID are available
    db.refresh(new_post)

    # Return the newly created post object
    return new_post


def get_all(db: Session, skip: int = 0, limit: int = 100):
    return db.query(DBPost).offset(skip).limit(limit).all()



def delete(db: Session, post_id: int):
    post = db.query(DBPost).filter(DBPost.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post {post_id} not found"
        )
    db.delete(post)
    db.commit()
    # db.refresh(post) ==> for deleting a record if we try to re
    return post
