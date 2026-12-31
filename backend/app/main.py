from fastapi import FastAPI
from app.routes import auth, quotes

app = FastAPI()                  # l'application
app.include_router(auth.router)  # branche les routes de auth.py
app.include_router(quotes.router) 