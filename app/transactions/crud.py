from sqlalchemy.orm import Session
from app.transactions.models import Transaction
from app.users.models import User
from app.merchants.models import Merchant


def create_transaction(
    db: Session,
    user: User,
    merchant: Merchant,
    amount: float
) -> Transaction:
    fee = amount * merchant.fee_percent / 100

    user.dues += amount
    merchant.total_fee_collected += fee

    txn = Transaction(
        user_id=user.id,
        merchant_id=merchant.id,
        amount=amount,
        fee=fee
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)
    return txn


def pay_user_dues(db: Session, user: User, amount: float):
    user.dues -= amount
    db.commit()
