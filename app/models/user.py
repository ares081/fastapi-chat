from typing import Optional
from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
    __tablename__ = "user_info"  # type: ignore

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True, max_length=64)
    phone: str = Field(unique=True, index=True, max_length=64)
    phone_plain: str = Field(unique=True, index=True, max_length=64)
    email: str = Field(unique=True, index=True, max_length=64)
    passwd: str = Field(max_length=128)
    salt: str = Field(max_length=128)
    state: int = Field(default=0)
    ctime: int = Field(default=0)
    mtime: int = Field(default=0)
