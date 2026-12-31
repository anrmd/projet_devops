from fastapi import APIRouter, HTTPException


def get_current_user(token : str):
    user = 10
    if user is None:
        raise HTTPException(status_code=401, detail="Non connecté")
    return user