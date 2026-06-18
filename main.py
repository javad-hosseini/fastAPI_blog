from fastapi import FastAPI
from database import models
from database.database import engine

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

models.Base.metadata.create_all(bind=engine)