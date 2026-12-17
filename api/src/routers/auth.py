import secrets

from fastapi import APIRouter, Cookie, Response

from src.db.session import DBSession
from src.repositories.user import get_user_repository
from src.schemas.auth import Login
from src.util import auth, exceptions

router = APIRouter()


@router.post("/login")
async def login(credentials: Login, session: DBSession):
    repository = get_user_repository(session)
    user = repository.get_user_by_email(credentials.email)

    if user is None:
        raise exceptions.NotAuthorized(detail="Invalid username or password.")

    if auth.hash_password(credentials.password) != user.hashed_password:
        raise exceptions.NotAuthorized(detail="Invalid username or password.")

    session_token = secrets.token_urlsafe(32)
    