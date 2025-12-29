from sqlalchemy import Column, Integer, String, Float
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    credit_limit = Column(Float, nullable=False)
    dues = Column(Float, default=0.0)
