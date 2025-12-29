from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.users.models import User
from app.merchants.models import Merchant

router = APIRouter(prefix="/reports", tags=["Reports"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/user-dues/{user_id}")
def get_user_dues(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "User not found"}
    return {"user_id": user_id, "dues": user.dues}


@router.get("/merchant-fee/{merchant_id}")
def get_merchant_fee(merchant_id: int, db: Session = Depends(get_db)):
    merchant = db.query(Merchant).filter(Merchant.id == merchant_id).first()
    if not merchant:
        return {"error": "Merchant not found"}
    return {
        "merchant_id": merchant_id,
        "total_fee_collected": merchant.total_fee_collected
    }


@router.get("/credit-limit-reached")
def credit_limit_reached_users(db: Session = Depends(get_db)):
    users = db.query(User).filter(User.dues >= User.credit_limit).all()
    return [
        {
            "user_id": u.id,
            "name": u.name,
            "dues": u.dues,
            "credit_limit": u.credit_limit
        }
        for u in users
    ]


@router.get("/total-dues")
def total_dues(db: Session = Depends(get_db)):
    total = sum(user.dues for user in db.query(User).all())
    return {"total_dues": total}
