from app.models import Quote_db

def get_quote_with_id(id :int):
    if id !=0:  
       return Quote_db(
            id_user=12,
            content="Hello World",
            author="tutur",
            date=None,
            context=None,
        )

    else:
        return None