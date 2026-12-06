# def validate_email(email: str) -> bool:
#     return "@" in email

def validate_email(email: str) -> bool:
    if "@" in email:
        return True
    else:
        return False

