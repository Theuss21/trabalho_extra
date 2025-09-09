from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(..., ge=0)
    is_active: bool

class UserCreate(UserBase):
    pass


class UserInDB(UserBase):
    id: str