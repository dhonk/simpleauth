from pydantic import BaseModel, EmailStr, Field


class Login(BaseModel):
    """
    Login schema
    :param email: email
    :param password: password
    """

    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8)
