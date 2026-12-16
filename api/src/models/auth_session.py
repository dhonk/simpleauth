from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.models.base import Base


class AuthSession(Base):
    """
    AuthSession holds the sessions
    """

    __tablename__ = "authsession"

    token: Mapped[str] = mapped_column(primary_key=True)
    userId: Mapped[UUID] = mapped_column(
        ForeignKey(column="users.userId", ondelete="CASCADE"), index=True
    )
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
