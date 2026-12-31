
def check_mail_in_db(mail: str):
    if mail == "prout@test.com":
        return True
    return False


def check_password(input_pass : str, db_pass: str):
    if input_pass == db_pass:
        return True
    return False