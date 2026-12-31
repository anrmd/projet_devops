from fastapi import APIRouter, HTTPException
from app.schema.auth import RegisterData
from app.services.auth import check_mail_in_db, check_password
router = APIRouter(prefix="/auth")


@router.get("/health")
def health():
    return {"status": "ok"}



@router.post("/register", status_code=201)
def register(data: RegisterData):
    if check_mail_in_db(data.email):
        print("deja user")
        raise HTTPException(status_code=409, detail="Mail already use !")

    print(f"Compte creé")
    return {"token" : 10}




@router.post("/login", status_code=201)
def login(data: RegisterData):
    if not check_mail_in_db(data.email):
        raise HTTPException(status_code=401, detail="Invalid ID")   #pas cet email dans la db
    if not check_password(data.password,"password"):
        raise HTTPException(status_code=401, detail="Invalid ID")   ##bad password
    
    return {"token" : 10} 

