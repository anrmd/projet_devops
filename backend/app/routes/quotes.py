from fastapi import APIRouter, HTTPException, Depends
from app.schema.quotes import Quote
from app.models import Quote_db
from app.dependencies import get_current_user, check_admin
from app.services.quote import get_quote_with_id
router = APIRouter(prefix="/quote")


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/add", status_code=201)
def create_quote(quote : Quote, user=Depends(get_current_user)):
    if user is None:
        print("Not connected !")
        raise HTTPException(status_code=401, detail="Not connected !")

    return {"status": "ok"}

    #todo :
    #new_quote = Quote_db(id_user=12, content="Test", contex="None", date="None")
    #add in db new_quote





@router.delete("/{quote_id}", status_code=204)
def delete_quote(quote_id: int, user=Depends(get_current_user)):
    #test si user = admin

    quote = get_quote_with_id(id=quote_id)
    #Quote pas trouvée
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    #user pas proprio
    if user['id'] != quote.id_user:
        raise HTTPException(status_code=403, detail="Not the owner")

    #todo: supprimer la quote dans la bdd





#Uniquement admin
@router.patch("/{quote_id}")
def hide_quote(quote_id: int, user=Depends(check_admin)):

    quote = get_quote_with_id(id=quote_id)
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    quote.hide = True
    #todo : modifier dans la bdd