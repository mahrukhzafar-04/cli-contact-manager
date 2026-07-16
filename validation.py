import re

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

class ValidationError(Exception):
    pass


def validate_name(name):
    name = name.strip()

    if not name:
        raise ValidationError("Name cannot be empty.")

    return name


def validate_email(email):
    email = email.strip()

    if not EMAIL_PATTERN.match(email):
        raise ValidationError("Invalid Email.")

    return email