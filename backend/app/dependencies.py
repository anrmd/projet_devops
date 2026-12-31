from fastapi import APIRouter, HTTPException


def get_current_user(token : str):
    
    

    #user = getUserInDb(token)
    #if user is None:
        #raise HTTPException(status_code=401, detail="Invalid Token")
    #return user

    if token == "abc":
        user = {
                "id":12,
                "name":"tutur"
                }
        return user

    if token == "abd":
        user = {
            "id":13,
            "name":"tutur"
            }
        return user

    
    raise HTTPException(status_code=401, detail="Non connecté")
    