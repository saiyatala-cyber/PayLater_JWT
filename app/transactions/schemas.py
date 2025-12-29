from pydantic import BaseModel

class TransactionCreate(BaseModel):
    user_id: int
    merchant_id: int
    amount: float


class PaymentCreate(BaseModel):
    user_id: int
    amount: float
