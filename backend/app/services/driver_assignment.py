from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.driver import Driver
from app.models.enums import DriverStatus, RideStatus
from app.models.ride import Ride


def assign_first_available_driver(db: Session) -> int | None:
    # Select active drivers ordered by lower ride volume for basic load balancing.
    drivers = db.execute(select(Driver).where(Driver.status == DriverStatus.active).order_by(Driver.total_rides.asc())).scalars().all()
    if not drivers:
        return None

    for driver in drivers:
        active_ride = db.execute(
            select(Ride).where(
                Ride.driver_id == driver.id,
                Ride.status.in_([RideStatus.accepted, RideStatus.in_progress]),
            )
        ).scalar_one_or_none()
        if not active_ride:
            return driver.id

    return None
