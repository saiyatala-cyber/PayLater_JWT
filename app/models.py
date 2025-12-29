from datetime import datetime

def user_model(name, email, credit_limit):
    return {
        "name": name,
        "email": email,
        "credit_limit": credit_limit,
        "used_credit": 0,
        "created_at": datetime.utcnow()
    }

def merchant_model(name, fee_percentage):
    return {
        "name": name,
        "fee_percentage": fee_percentage,
        "total_fee_collected": 0,
        "created_at": datetime.utcnow()
    }

def transaction_model(user_id, merchant_id, amount, fee):
    return {
        "user_id": user_id,
        "merchant_id": merchant_id,
        "amount": amount,
        "fee": fee,
        "created_at": datetime.utcnow()
    }

def payment_model(user_id, amount):
    return {
        "user_id": user_id,
        "amount": amount,
        "created_at": datetime.utcnow()
    }
