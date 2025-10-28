from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models
from db.database import get_db
from services.core.jwt_service import get_current_user

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/badges/", response_model=list[models.BadgeResponse])
def get_badges(db: Session = Depends(get_db)):
    return db.query(models.Badge).all()

@router.post("/badges/", response_model=models.BadgeResponse)
def create_badge(badge: models.BadgeCreate, db: Session = Depends(get_db)):
    db_badge = models.Badge(**badge.dict())
    db.add(db_badge)
    db.commit()
    db.refresh(db_badge)
    return db_badge