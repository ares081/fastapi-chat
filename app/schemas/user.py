from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


# 1. 基础 Schema，包含通用字段
class UserBase(BaseModel):
    id: int
    username: str
    phone: str
    phone_plain: str
    email: str


# 2. 创建用户时接收的参数 (包含明文密码)
class UserCreate(UserBase):
    password: str
    salt: Optional[str] = None  # 可选的盐值字段


# 3. 更新用户时接收的参数 (所有字段可选)
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None


# 4. 接口返回给前端的结构 (剔除密码)
class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    phone: str
    phone_plain: str
    # Pydantic V2 配置：允许从 ORM 模型中提取属性 (等同于 V1 的 orm_mode=True)
    model_config = ConfigDict(from_attributes=True)
