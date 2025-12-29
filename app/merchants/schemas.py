from pydantic import BaseModel

class MerchantCreate(BaseModel):
    name: str
    fee_percent: float
