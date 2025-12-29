from fastapi import APIRouter, HTTPException
from .schemas import *
import crud

router = APIRouter()

# ---- Users ----
@router.post("/users")
def add_user(user: UserCreate):
    crud.create_user(user.dict())
    return {"message": "User created"}

# ---- Merchants ----
@router.post("/merchants")
def add_merchant(merchant: MerchantCreate):
    crud.create_merchant(merchant.dict())
    return {"message": "Merchant created"}

@router.put("/merchants/{merchant_id}/fee")
def change_fee(merchant_id: str, fee: float):
    crud.update_merchant_fee(merchant_id, fee)
    return {"message": "Fee updated"}

# ---- Transactions ----
@router.post("/transactions")
def transact(txn: TransactionCreate):
    try:
        crud.create_transaction(txn.user_id, txn.merchant_id, txn.amount)
        return {"message": "Transaction successful"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# ---- Payments ----
@router.post("/payments")
def pay(payment: PaymentCreate):
    crud.make_payment(payment.user_id, payment.amount)
    return {"message": "Payment successful"}
