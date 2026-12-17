from fastapi import APIRouter

from src.db.session import DBSession
from src.repositories.user import get_user_repository
from src.schemas.user import UserIn

router = APIRouter()


@router.post("/create")
async def create_user(user_details: UserIn, session: DBSession):
    repository = get_user_repository(session)

    return {"userId": "2"}
