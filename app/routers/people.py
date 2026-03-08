from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Person, Thing

router = APIRouter(prefix="/people", tags=["people"])


@router.post("/seed")
def seed_data(db: Session = Depends(get_db)) -> dict[str, str]:
    if db.query(Person).first():
        return {"message": "Data already exists"}

    juan = Person(name="juan", age=28)
    db.add(juan)
    db.flush()

    laptop = Thing(description="laptop", price=3.70, owner_id=juan.id)
    db.add(laptop)
    db.commit()
    return {"message": "Seed data inserted"}


@router.get("/with-things")
def people_with_things(db: Session = Depends(get_db)) -> list[dict[str, Any]]:
    rows = db.query(Person.name, Thing.description).join(Thing).all()
    return [{"name": row[0], "description": row[1]} for row in rows]

