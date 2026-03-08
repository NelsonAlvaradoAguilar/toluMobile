from datetime import datetime

from pydantic import BaseModel, Field


class PromotionCreate(BaseModel):
    title: str = Field(min_length=3, max_length=140)
    description: str = Field(min_length=5)
    image_url: str | None = None
    active: bool = True


class PromotionUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    image_url: str | None = None
    active: bool | None = None


class PromotionOut(BaseModel):
    id: int
    title: str
    description: str
    image_url: str | None
    active: bool
    created_at: datetime

    class Config:
        from_attributes = True
