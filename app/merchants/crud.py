from sqlalchemy.orm import Session
from app.merchants.models import Merchant


def create_merchant(db: Session, merchant_data: dict) -> Merchant:
    merchant = Merchant(**merchant_data)
    db.add(merchant)
    db.commit()
    db.refresh(merchant)
    return merchant


def get_merchant_by_id(db: Session, merchant_id: int) -> Merchant | None:
    return db.query(Merchant).filter(Merchant.id == merchant_id).first()
