def validate_email(email):
    if email.count("@") != 1:
        return False

    name, domain = email.split("@")

    if name == "" or domain == "":
        return False

    if "." not in domain:
        return False

    return True
