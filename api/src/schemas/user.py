from typing import Annotated
from uuid import UUID

from pydantic import AfterValidator, BaseModel, EmailStr, Field

from src.util import validators


class UserBase(BaseModel):
    """
    A base user object

    :param username:
    """

    username: Annotated[str, AfterValidator(validators.username)] = Field(
        min_length=1, max_length=25
    )


class UserIn(UserBase):
    """
    Schema for user creation

    :param username: the user's username
    :param email: the user's email
    :param password: the user's password
    """

    email: EmailStr = Field(max_length=255)
    password: Annotated[str, AfterValidator(validators.password)] = Field(min_length=8)


class UserPublic(UserBase):
    userId: UUID


class UserPrivate(UserBase):
    email: EmailStr = Field(max_length=255)
