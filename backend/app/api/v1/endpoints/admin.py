from datetime import date, datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import require_roles
from app.db.session import get_db
from app.models.driver import Driver
from app.models.enums import UserRole
from app.models.ride import Ride
from app.models.user import User
from app.schemas.admin import AdminStats
from app.schemas.driver import DriverOut
from app.schemas.ride import RideOut
from app.services.stats import compute_admin_stats

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/stats", response_model=AdminStats)
def get_stats(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    return compute_admin_stats(db)


@router.get("/rides", response_model=list[RideOut])
def admin_rides(
    date_from: date | None = None,
    date_to: date | None = None,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    query = select(Ride).order_by(Ride.requested_at.desc())
    if date_from:
        query = query.where(Ride.requested_at >= datetime.combine(date_from, datetime.min.time()))
    if date_to:
        query = query.where(Ride.requested_at <= datetime.combine(date_to, datetime.max.time()))
    return db.execute(query).scalars().all()


@router.get("/drivers", response_model=list[DriverOut])
def admin_drivers(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    return db.execute(select(Driver).order_by(Driver.created_at.desc())).scalars().all()
