from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.users.schemas import UserCreate
from app.users.models import User
from app.core.security import hash_password

router = APIRouter(prefix="/users", tags=["Users"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def register_user(payload: UserCreate, db: Session = Depends(get_db)):
    user = User(
        name=payload.name,
        email=payload.email,
        hashed_password=hash_password(payload.password),
        credit_limit=payload.credit_limit
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
