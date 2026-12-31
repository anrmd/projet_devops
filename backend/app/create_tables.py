from sqlmodel import SQLModel
from app import models 
from app.db import engine

SQLModel.metadata.create_all(engine)

