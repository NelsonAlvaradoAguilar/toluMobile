from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_roles
from app.db.session import get_db
from app.models.driver import Driver
from app.models.enums import PaymentStatus, RideStatus, UserRole
from app.models.payment import Payment
from app.models.pricing import Pricing
from app.models.ride import Ride
from app.models.user import User
from app.schemas.ride import RideActionResponse, RideOut, RideRequestCreate
from app.services.driver_assignment import assign_first_available_driver

router = APIRouter(prefix="/rides", tags=["Rides"])


@router.post("/request", response_model=RideOut, status_code=status.HTTP_201_CREATED)
def request_ride(
    payload: RideRequestCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.customer)),
):
    pricing = db.get(Pricing, payload.pricing_id)
    if not pricing or not pricing.active:
        raise HTTPException(status_code=400, detail="Pricing option unavailable")

    assigned_driver_id = assign_first_available_driver(db)
    ride_status = RideStatus.pending
    accepted_at = None

    if assigned_driver_id is not None:
        ride_status = RideStatus.accepted
        accepted_at = datetime.now(timezone.utc)

    ride = Ride(
        customer_id=current_user.id,
        driver_id=assigned_driver_id,
        pickup_location=payload.pickup_location,
        dropoff_location=payload.dropoff_location,
        price=pricing.price,
        status=ride_status,
        accepted_at=accepted_at,
    )
    db.add(ride)
    db.flush()

    payment = Payment(ride_id=ride.id, amount=pricing.price, payment_status=PaymentStatus.pending)
    db.add(payment)
    db.commit()
    db.refresh(ride)
    return ride


@router.get("", response_model=list[RideOut])
def list_rides(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = select(Ride).order_by(Ride.requested_at.desc())

    if current_user.role == UserRole.customer:
        query = query.where(Ride.customer_id == current_user.id)
    elif current_user.role == UserRole.driver:
        driver = db.execute(select(Driver).where(Driver.user_id == current_user.id)).scalar_one_or_none()
        if not driver:
            return []
        query = query.where(Ride.driver_id == driver.id)

    return db.execute(query).scalars().all()


@router.get("/{ride_id}", response_model=RideOut)
def get_ride(
    ride_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ride = db.get(Ride, ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    if current_user.role == UserRole.customer and ride.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    if current_user.role == UserRole.driver:
        driver = db.execute(select(Driver).where(Driver.user_id == current_user.id)).scalar_one_or_none()
        if not driver or ride.driver_id != driver.id:
            raise HTTPException(status_code=403, detail="Not allowed")

    return ride


@router.patch("/{ride_id}/accept", response_model=RideActionResponse)
def accept_ride(
    ride_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.driver)),
):
    driver = db.execute(select(Driver).where(Driver.user_id == current_user.id)).scalar_one_or_none()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver profile not found")

    ride = db.get(Ride, ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    if ride.status not in [RideStatus.pending, RideStatus.accepted]:
        raise HTTPException(status_code=400, detail="Ride is not available")

    ride.driver_id = driver.id
    ride.status = RideStatus.in_progress
    ride.accepted_at = datetime.now(timezone.utc)
    db.commit()
    return RideActionResponse(id=ride.id, status=ride.status)


@router.patch("/{ride_id}/complete", response_model=RideActionResponse)
def complete_ride(
    ride_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.driver)),
):
    driver = db.execute(select(Driver).where(Driver.user_id == current_user.id)).scalar_one_or_none()
    if not driver:
        raise HTTPException(status_code=404, detail="Driver profile not found")

    ride = db.get(Ride, ride_id)
    if not ride or ride.driver_id != driver.id:
        raise HTTPException(status_code=404, detail="Ride not found")

    if ride.status not in [RideStatus.in_progress, RideStatus.accepted]:
        raise HTTPException(status_code=400, detail="Ride cannot be completed")

    ride.status = RideStatus.completed
    ride.completed_at = datetime.now(timezone.utc)
    driver.total_rides += 1
    driver.total_earnings += ride.price

    if ride.payment:
        ride.payment.payment_status = PaymentStatus.paid

    db.commit()
    return RideActionResponse(id=ride.id, status=ride.status)


@router.patch("/{ride_id}/cancel", response_model=RideActionResponse)
def cancel_ride(
    ride_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ride = db.get(Ride, ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    if current_user.role == UserRole.customer and ride.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    if current_user.role == UserRole.driver:
        driver = db.execute(select(Driver).where(Driver.user_id == current_user.id)).scalar_one_or_none()
        if not driver or ride.driver_id != driver.id:
            raise HTTPException(status_code=403, detail="Not allowed")

    if ride.status in [RideStatus.completed, RideStatus.cancelled]:
        raise HTTPException(status_code=400, detail="Ride cannot be cancelled")

    ride.status = RideStatus.cancelled
    db.commit()
    return RideActionResponse(id=ride.id, status=ride.status)
