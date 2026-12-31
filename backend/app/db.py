import os
from dotenv import load_dotenv
from sqlmodel import Session, create_engine

load_dotenv()  
SECRET_KEY = os.environ["JWT_SECRET"]                        

engine = create_engine(os.environ["DATABASE_URL"]) 

def get_session():
    with Session(engine) as session:
        yield session


