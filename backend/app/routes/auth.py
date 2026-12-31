from fastapi import APIRouter, HTTPException, Depends
from app.models import User_DB
from app.dao.user import get_user_by_email, check_password
from app.dao.user import create_user
from app.db import get_session
from app.schema.auth import RegisterData

router = APIRouter(prefix="/auth")


@router.get("/health")
def health():
    return {"status": "ok"}



@router.post("/register", status_code=201)
def register(data: RegisterData, session=Depends(get_session)):
    if get_user_by_email(email=data.email, session=session):
        print("deja user")
        raise HTTPException(status_code=409, detail="Mail already use !")

    token = create_user(user=data, session=session)
    print({"token" : token})
    return {"token" : token}




@router.post("/login", status_code=201)
def login(data: RegisterData, session = Depends(get_session)):
    if not get_user_by_email(email = data.email, session=session):
        raise HTTPException(status_code=401, detail="Invalid ID")   #mail inconnu
    
    if not check_password(user=data,session=session):
        raise HTTPException(status_code=401, detail="Invalid ID")   ##bad password
    
    return {"token" : 10} 

