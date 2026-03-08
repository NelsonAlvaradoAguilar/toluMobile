from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.driver import Driver
from app.models.enums import UserRole
from app.models.pricing import Pricing
from app.models.promotion import Promotion
from app.models.user import User


def seed_initial_data(db: Session):
    admin = db.execute(select(User).where(User.role == UserRole.admin)).scalar_one_or_none()
    if not admin:
        admin = User(
            name="Platform Admin",
            email="admin@tuktuk.app",
            phone="0000000000",
            password_hash=hash_password("Admin12345"),
            role=UserRole.admin,
        )
        db.add(admin)

    pricing_count = db.execute(select(Pricing)).scalars().first()
    if not pricing_count:
        db.add_all(
            [
                Pricing(ride_type="Short distance", price=5.00, active=True),
                Pricing(ride_type="Medium distance", price=8.00, active=True),
                Pricing(ride_type="Long distance", price=12.00, active=True),
            ]
        )

    promo_count = db.execute(select(Promotion)).scalars().first()
    if not promo_count:
        db.add(
            Promotion(
                title="Welcome Offer",
                description="Book 3 rides this week and get your 4th ride at 50% cash discount.",
                active=True,
            )
        )

    db.commit()
