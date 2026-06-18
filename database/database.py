# Import the function that creates a connection engine to the database
from sqlalchemy import create_engine

# Import sessionmaker to create database sessions
from sqlalchemy.orm import sessionmaker

# Import the base class used for defining ORM models
from sqlalchemy.ext.declarative import declarative_base


# SQLite database file location
SQLALCHEMY_DATABASE_URL = "sqlite:///./blogs_api_mini_project.db"


# Create the database engine
# check_same_thread=False allows FastAPI to use the database across multiple threads
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# Create a factory for generating new database sessions
# autocommit=False means changes must be committed manually
# autoflush=False prevents automatic synchronization before queries
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class that all database models will inherit from
Base = declarative_base()


# Dependency function for FastAPI
# Creates a database session for each request
# and makes sure it gets closed after wards
def get_db():

    # Open a new database session
    db = SessionLocal()

    try:
        # Provide the session to the route handler
        yield db

    finally:
        # Always close the session when the request is finished
        db.close()