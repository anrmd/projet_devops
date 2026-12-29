from fastapi import APIRouter
from ..schema.auth import RegisterData
router = APIRouter(prefix="/auth")


@router.get("/health")
def read_root():
    return {"status": "ok"}


@router.post("/register")
def register(data: RegisterData):
    #check si email existe pas + mdp correct
    return {"email": data.email}