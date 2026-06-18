# FastAPI router system (used to organize endpoints cleanly)
import shutil

from fastapi import APIRouter, Depends, UploadFile, File

# HTTP status codes like 201, 404, etc.
from starlette import status

# Pydantic schemas (request + response validation models)
from routers.schemas import PostBase

# SQLAlchemy Session type (used for DB operations)
from sqlalchemy.orm import Session

# Dependency function that provides DB session per request
from database.database import get_db

# CRUD layer (business logic for posts)
from database import db_post

import string
import random


# Create a router instance for grouping post-related endpoints
router = APIRouter(
    prefix="/post",   # all routes start with /post
    tags=["post"],    # used in Swagger docs grouping
)


# POST endpoint → create a new blog post
@router.post(
    "",  # endpoint = /post
    status_code=status.HTTP_201_CREATED  # return HTTP 201 on success
)
def create_post(
    request: PostBase,  # request body validated using PostBase schema
    db: Session = Depends(get_db)  # inject database session automatically
):

    # Call CRUD function to insert post into database
    return db_post.create(db, request)


@router.get("/all", status_code=status.HTTP_200_OK)
def get_all_posts(db: Session = Depends(get_db)):
    return db_post.get_all(db)

@router.delete("/{post_id}", status_code=status.HTTP_200_OK)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    return db_post.delete(db, post_id)

@router.post("/image", status_code=status.HTTP_201_CREATED)
def upload_image(
    image: UploadFile = File(...),
):
    letters = string.ascii_letters + string.digits
    random_string = ''.join(random.choice(letters) for i in range(6))
    new = f"{random_string}."
    filename = new.join(image.filename.rsplit('.', 1))
    path = f'images/{filename}'

    with open(path, 'w+b') as buffer:
        shutil.copyfileobj(image.file, buffer)

    return {"filename": path}