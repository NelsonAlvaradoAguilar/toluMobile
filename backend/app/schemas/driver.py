from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

from app.models.enums import DriverStatus


class DriverCreate(BaseModel):
    user_id: int
    vehicle_number: str = Field(min_length=2, max_length=50)
    license_number: str = Field(min_length=3, max_length=60)


class DriverUpdate(BaseModel):
    vehicle_number: str | None = None
    license_number: str | None = None
    status: DriverStatus | None = None


class DriverOut(BaseModel):
    id: int
    user_id: int
    vehicle_number: str
    license_number: str
    status: DriverStatus
    total_rides: int
    total_earnings: Decimal
    created_at: datetime

    class Config:
        from_attributes = True
