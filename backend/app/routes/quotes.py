from fastapi import APIRouter, HTTPException, Depends
from app.schema.quotes import Quote
from app.models import Quote_db
from app.dependencies import get_current_user, check_admin
from app.services.quote import get_quote_with_id
from app.dao.quote import create_quote_db
from app.db import get_session


router = APIRouter(prefix="/quote")


@router.get("/health")
def health():
    return {"status": "ok"}




@router.post("/add", status_code=201)
def create_quote(quote : Quote, user=Depends(get_current_user), session=Depends(get_session)):
    if user is None:
        raise HTTPException(status_code=401, detail="Not connected !")

    new_quote = Quote_db(id_user=user.id, content=quote.content, context=quote.context, author=quote.author, date=quote.date)
    create_quote_db(session=session, quote=new_quote, user=user)
