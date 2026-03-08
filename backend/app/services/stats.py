from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.driver import Driver
from app.models.enums import DriverStatus, RideStatus
from app.models.ride import Ride


def compute_admin_stats(db: Session) -> dict:
    now = datetime.now(timezone.utc)

    total_rides = db.execute(select(func.count(Ride.id))).scalar_one()
    active_drivers = db.execute(select(func.count(Driver.id)).where(Driver.status == DriverStatus.active)).scalar_one()

    total_revenue = db.execute(
        select(func.coalesce(func.sum(Ride.price), Decimal("0.00"))).where(Ride.status == RideStatus.completed)
    ).scalar_one()

    monthly_rides = db.execute(
        select(func.count(Ride.id)).where(
            func.extract("month", Ride.requested_at) == now.month,
            func.extract("year", Ride.requested_at) == now.year,
        )
    ).scalar_one()

    return {
        "total_rides": int(total_rides),
        "active_drivers": int(active_drivers),
        "total_revenue_estimate": float(total_revenue),
        "monthly_rides": int(monthly_rides),
    }
