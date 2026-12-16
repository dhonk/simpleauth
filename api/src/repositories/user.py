from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models.user import User
from src.schemas.user import UserIn
from src.util.auth import hash_password


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_user_by_id(self, user_id: UUID) -> User | None:
        return self.session.get(User, user_id)

    def get_user_by_username(self, username: str) -> User | None:
        return self.session.scalar(select(User).where(User.username == username))

    def get_user_by_email(self, email: str) -> User | None:
        return self.session.scalar(select(User).where(User.email == email))

    def create_user(self, user: UserIn):
        user = User(
            username=user.username,
            email=user.email,
            hashed_password=hash_password(user.password),
        )
        self.session.add()


def get_user_repository(session: Session) -> UserRepository:
    return UserRepository(session)
