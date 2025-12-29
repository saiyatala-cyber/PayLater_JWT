from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["pay_later_db"]

users_col = db["users"]
merchants_col = db["merchants"]
transactions_col = db["transactions"]
payments_col = db["payments"]
