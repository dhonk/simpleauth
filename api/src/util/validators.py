import re

from email_validator import EmailNotValidError, validate_email

username_allowlist = re.compile(r"^[a-zA-Z0-9_\-\.]{1,25}$")


def email(value: str) -> str:
    try:
        validate_email(value)
        return email
    except EmailNotValidError as e:
        raise ValueError(str(e))


def username(value: str) -> str:
    if bool(username_allowlist.fullmatch(value)):
        return value
    else:
        raise ValueError("Invalid username.")


def password(value: str) -> str:
    errors = []

    if len(value) < 8:
        errors.append("too short")

    if not any(c.isupper() for c in value):
        errors.append("missing a capital")
    if not any(c.islower() for c in value):
        errors.append("missing a lowercase")
    if not any(c.isdigit() for c in value):
        errors.append("missing a number")
    if not any(not c.isalnum() for c in value):
        errors.append("missing a character")

    error_msg = "Password is " + ", ".join(errors) + "."

    if errors:
        raise ValueError(error_msg)

    return value
