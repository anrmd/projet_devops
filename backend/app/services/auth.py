import os
import jwt
from app.models import User_DB
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()  
SECRET_KEY = os.environ["JWT_SECRET"]   

password_hasher = PasswordHash.recommended()   # argon2


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return password_hasher.verify(password, password_hash)


def create_token(user : User_DB):
    payload = {
        "sub": str(user.id),
        "exp": datetime.now(timezone.utc) + timedelta(hours=1),
        "iat": datetime.now(timezone.utc) 
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")



def decode_token(token) -> int:
    # lève jwt.InvalidTokenError si le token est invalide ou expiré
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return int(payload["sub"])
