from decimal import Decimal

from pydantic import BaseModel, Field


class PricingCreate(BaseModel):
    ride_type: str = Field(min_length=2, max_length=80)
    price: Decimal
    active: bool = True


class PricingUpdate(BaseModel):
    ride_type: str | None = None
    price: Decimal | None = None
    active: bool | None = None


class PricingOut(BaseModel):
    id: int
    ride_type: str
    price: Decimal
    active: bool

    class Config:
        from_attributes = True
