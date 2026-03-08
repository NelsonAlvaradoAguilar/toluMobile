from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import require_roles
from app.db.session import get_db
from app.models.enums import UserRole
from app.models.promotion import Promotion
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.promotion import PromotionCreate, PromotionOut, PromotionUpdate

router = APIRouter(prefix="/promotions", tags=["Promotions"])


@router.get("", response_model=list[PromotionOut])
def list_promotions(db: Session = Depends(get_db)):
    return db.execute(select(Promotion).where(Promotion.active.is_(True)).order_by(Promotion.created_at.desc())).scalars().all()


@router.post("", response_model=PromotionOut, status_code=status.HTTP_201_CREATED)
def create_promotion(
    payload: PromotionCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    promo = Promotion(**payload.model_dump())
    db.add(promo)
    db.commit()
    db.refresh(promo)
    return promo


@router.patch("/{promotion_id}", response_model=PromotionOut)
def update_promotion(
    promotion_id: int,
    payload: PromotionUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    promo = db.get(Promotion, promotion_id)
    if not promo:
        raise HTTPException(status_code=404, detail="Promotion not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(promo, field, value)

    db.commit()
    db.refresh(promo)
    return promo


@router.delete("/{promotion_id}", response_model=MessageResponse)
def delete_promotion(
    promotion_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.admin)),
):
    promo = db.get(Promotion, promotion_id)
    if not promo:
        raise HTTPException(status_code=404, detail="Promotion not found")

    db.delete(promo)
    db.commit()
    return MessageResponse(message="Promotion deleted")
