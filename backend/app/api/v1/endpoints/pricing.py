from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import require_roles
from app.db.session import get_db
from app.models.enums import UserRole
from app.models.pricing import Pricing
from app.models.user import User
from app.schemas.pricing import PricingCreate, PricingOut, PricingUpdate

router = APIRouter(prefix="/pricing", tags=["Pricing"])


@router.get("", response_model=list[PricingOut])
def list_pricing(db: Session = Depends(get_db)):
    return db.execute(select(Pricing).order_by(Pricing.id.asc())).scalars().all()


@router.post("", response_model=PricingOut, status_code=status.HTTP_201_CREATED)
def create_pricing(
    payload: PricingCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    pricing = Pricing(**payload.model_dump())
    db.add(pricing)
    db.commit()
    db.refresh(pricing)
    return pricing


@router.patch("/{pricing_id}", response_model=PricingOut)
def update_pricing(
    pricing_id: int,
    payload: PricingUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    pricing = db.get(Pricing, pricing_id)
    if not pricing:
        raise HTTPException(status_code=404, detail="Pricing item not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(pricing, field, value)

    db.commit()
    db.refresh(pricing)
    return pricing
