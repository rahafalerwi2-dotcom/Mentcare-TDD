def validate_email(email):
    if email.count("@") != 1:
        return False

    name, domain = email.split("@")

    return bool(name and domain and "." in domain)
