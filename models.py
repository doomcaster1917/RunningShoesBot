import datetime
from sqlalchemy import ForeignKey, text, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from typing import Annotated

intpk = Annotated[int, mapped_column(BigInteger, primary_key=True, index=True)]
date_event_type = Annotated[datetime.datetime, mapped_column(server_default=text("TIMEZONE('Europe/Moscow', now())"))]


class User(Base):
    __tablename__ = "users"

    user_id: Mapped[intpk]
    username: Mapped[str] = mapped_column(nullable=True)
    full_name: Mapped[str] = mapped_column(nullable=True)
    date_join: Mapped[date_event_type]
    left_users: Mapped[str] = relationship("LeftUser", uselist=False, back_populates="user")

class LeftUser(Base):
    __tablename__ = "leftusers"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id"), primary_key=True, unique=True, index=True)  # Внешний ключ на users.user_id
    date_left: Mapped[date_event_type]
    user: Mapped[str] = relationship(
        "User",
        back_populates="left_users",
        uselist=False,
        lazy="joined"  # Подгружает данные из users автоматически
    )