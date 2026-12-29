from fastapi import FastAPI
from routes import auth

app = FastAPI()                  # l'application
app.include_router(auth.router)  # branche les routes de auth.py

