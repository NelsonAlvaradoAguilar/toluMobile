from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_roles
from app.db.session import get_db
from app.models.driver import Driver
from app.models.enums import UserRole
from app.models.ride import Ride
from app.models.user import User
from app.schemas.driver import DriverCreate, DriverOut, DriverUpdate
from app.schemas.ride import RideOut

router = APIRouter(prefix="/drivers", tags=["Drivers"])


@router.get("", response_model=list[DriverOut])
def list_drivers(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    return db.execute(select(Driver).order_by(Driver.created_at.desc())).scalars().all()


@router.post("", response_model=DriverOut, status_code=status.HTTP_201_CREATED)
def add_driver(
    payload: DriverCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    user = db.get(User, payload.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role != UserRole.driver:
        user.role = UserRole.driver

    existing = db.execute(select(Driver).where(Driver.user_id == payload.user_id)).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Driver profile already exists")

    driver = Driver(
        user_id=payload.user_id,
        vehicle_number=payload.vehicle_number,
        license_number=payload.license_number,
    )
    db.add(driver)
    db.commit()
    db.refresh(driver)
    return driver


@router.patch("/{driver_id}", response_model=DriverOut)
def update_driver(
    driver_id: int,
    payload: DriverUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    driver = db.get(Driver, driver_id)
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(driver, field, value)

    db.commit()
    db.refresh(driver)
    return driver


@router.get("/{driver_id}/rides", response_model=list[RideOut])
def driver_rides(
    driver_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    driver = db.get(Driver, driver_id)
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    if current_user.role == UserRole.driver and current_user.id != driver.user_id:
        raise HTTPException(status_code=403, detail="Not allowed")

    if current_user.role not in [UserRole.driver, UserRole.admin]:
        raise HTTPException(status_code=403, detail="Not allowed")

    return db.execute(select(Ride).where(Ride.driver_id == driver_id).order_by(Ride.requested_at.desc())).scalars().all()
