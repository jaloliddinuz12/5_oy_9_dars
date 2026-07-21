from fastapi import FastAPI

app = FastAPI()

users = [
    {"id": 1, "name": "abbos", "address": "Fergana", "phone": "+233232323"},
    {"id": 2, "name": "Jalil", "address": "Tashken", "phone": "+4523432"},
    {"id": 3, "name": "jobir", "address": "toshloq", "phone": "+9923232"},
    {"id": 4, "name": "mansur", "address": "Namangan", "phone": "+5523232"},
    {"id": 5, "name": "Maruf", "address": "Samarqand", "phone": "+6623232"},
]

@app.get("/users")
def hammasi():
    return users

@app.get("/users/{user_id}")
def one_user(user_id: int):
    for user in users:
        if user.get("id") == user_id:
            return user
    return {"message": "bunday user yoq"}

@app.get("/users/address/{user_manzil}")
def user_manzil(user_manzil: str):
    for manzil in users:
        if manzil.get("address") == user_manzil:
            return manzil
    return {"message": "bunday manzil yoq"}

@app.post("/users")
def user_add(user: dict):
    users.append(user)
    return {"message": "user qoshildi"}


