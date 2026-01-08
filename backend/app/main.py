from fastapi import FastAPI
from app.routers import voucher,payment
app=FastAPI()
app.include_router(voucher.router)
app.include_router(payment.router)