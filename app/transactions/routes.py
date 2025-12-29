from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.users.models import User
from app.merchants.models import Merchant
from app.transactions.models import Transaction
from app.transactions.schemas import TransactionCreate, PaymentCreate
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/transactions", tags=["Transactions"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_transaction(
    payload: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.query(User).filter(User.id == payload.user_id).first()
    merchant = db.query(Merchant).filter(Merchant.id == payload.merchant_id).first()

    if not user or not merchant:
        raise HTTPException(status_code=404, detail="User or Merchant not found")

    if user.dues + payload.amount > user.credit_limit:
        raise HTTPException(status_code=400, detail="Credit limit exceeded")

    fee = payload.amount * merchant.fee_percent / 100
    merchant.total_fee_collected += fee
    user.dues += payload.amount

    txn = Transaction(
        user_id=user.id,
        merchant_id=merchant.id,
        amount=payload.amount,
        fee=fee
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)

    return txn


@router.put("/pay")
def pay_dues(
    payload: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.query(User).filter(User.id == payload.user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if payload.amount <= 0:
        raise HTTPException(status_code=400, detail="Payment must be positive")

    if payload.amount > user.dues:
        raise HTTPException(status_code=400, detail="Payment exceeds dues")

    user.dues -= payload.amount
    db.commit()

    return {
        "message": "Payment successful",
        "remaining_dues": user.dues
    }
