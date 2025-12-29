from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    credit_limit: float

class MerchantCreate(BaseModel):
    name: str
    fee_percentage: float

class TransactionCreate(BaseModel):
    user_id: str
    merchant_id: str
    amount: float

class PaymentCreate(BaseModel):
    user_id: str
    amount: float
