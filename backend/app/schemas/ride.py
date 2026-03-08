from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

from app.models.enums import RideStatus


class RideRequestCreate(BaseModel):
    pickup_location: str = Field(min_length=3, max_length=255)
    dropoff_location: str = Field(min_length=3, max_length=255)
    pricing_id: int


class RideActionResponse(BaseModel):
    id: int
    status: RideStatus


class RideOut(BaseModel):
    id: int
    customer_id: int
    driver_id: int | None
    pickup_location: str
    dropoff_location: str
    price: Decimal
    status: RideStatus
    requested_at: datetime
    accepted_at: datetime | None
    completed_at: datetime | None

    class Config:
        from_attributes = True
