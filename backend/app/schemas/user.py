from datetime import datetime

from pydantic import BaseModel

from app.models.enums import UserRole


class UserOut(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True
