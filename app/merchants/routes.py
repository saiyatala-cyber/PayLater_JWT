from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.merchants.models import Merchant
from app.merchants.schemas import MerchantCreate

router = APIRouter(prefix="/merchants", tags=["Merchants"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def add_merchant(payload: MerchantCreate, db: Session = Depends(get_db)):
    merchant = Merchant(**payload.model_dump())
    db.add(merchant)
    db.commit()
    db.refresh(merchant)
    return merchant
