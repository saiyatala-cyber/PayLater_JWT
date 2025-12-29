from sqlalchemy import Column, Integer, String, Float
from app.db.base import Base

class Merchant(Base):
    __tablename__ = "merchants"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    fee_percent = Column(Float)
    total_fee_collected = Column(Float, default=0)
