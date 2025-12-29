from fastapi import FastAPI
from app.db.database import engine
from app.db.base import Base

from app.users.routes import router as user_router
from app.merchants.routes import router as merchant_router
from app.transactions.routes import router as transaction_router
from app.reports.routes import router as report_router
from app.auth.routes import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pay Later Service")

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(merchant_router)
app.include_router(transaction_router)
app.include_router(report_router)
