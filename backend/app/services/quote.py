from app.schema.quotes import Quote_db

def get_quote_with_id(id :int):
    if id !=0:  
       return Quote_db(
            id_user=12,
            content="",
            date="",
            context="",
        )

    else:
        return None