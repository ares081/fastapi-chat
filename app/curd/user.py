
from typing import Optional
from sqlmodel.ext.asyncio.session import AsyncSession
from app.models.user import User
from sqlmodel import select
from app.schemas.user import UserCreate, UserUpdate
from app.curd.base import CRUDBase


class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    async def get_by_email(self, db: AsyncSession, *, email: str) -> Optional[User]:
        return await db.scalar(select(User).where(User.email == email))


# 导出供 API 路由使用
user_crud = CRUDUser(User)
