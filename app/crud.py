from .database import users_col, merchants_col, transactions_col, payments_col
from .models import user_model, merchant_model, transaction_model, payment_model
from bson import ObjectId

# ---------- Users ----------
def create_user(data):
    users_col.insert_one(user_model(**data))

def get_user(user_id):
    return users_col.find_one({"_id": ObjectId(user_id)})

# ---------- Merchants ----------
def create_merchant(data):
    merchants_col.insert_one(merchant_model(**data))

def update_merchant_fee(merchant_id, fee):
    merchants_col.update_one(
        {"_id": ObjectId(merchant_id)},
        {"$set": {"fee_percentage": fee}}
    )

# ---------- Transaction ----------
def create_transaction(user_id, merchant_id, amount):
    user = get_user(user_id)
    merchant = merchants_col.find_one({"_id": ObjectId(merchant_id)})

    if user["used_credit"] + amount > user["credit_limit"]:
        raise Exception("Credit limit exceeded")

    fee = (merchant["fee_percentage"] / 100) * amount

    transactions_col.insert_one(
        transaction_model(user_id, merchant_id, amount, fee)
    )

    users_col.update_one(
        {"_id": ObjectId(user_id)},
        {"$inc": {"used_credit": amount}}
    )

    merchants_col.update_one(
        {"_id": ObjectId(merchant_id)},
        {"$inc": {"total_fee_collected": fee}}
    )

# ---------- Payment ----------
def make_payment(user_id, amount):
    users_col.update_one(
        {"_id": ObjectId(user_id)},
        {"$inc": {"used_credit": -amount}}
    )
    payments_col.insert_one(payment_model(user_id, amount))
