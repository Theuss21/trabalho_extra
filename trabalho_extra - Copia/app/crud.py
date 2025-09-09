from app.models import UserCreate, UserInDB
from app.database import client
from fastapi import HTTPException
from bson import ObjectId
from typing import Optional

db = client.get_database()

async def create_user(user: UserCreate):
    existing_user = await db.users.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=409, detail="Email already in use")
    
    new_user = await db.users.insert_one(user.dict())
    user_in_db = await db.users.find_one({"id": new_user.inserted_id})
    return UserInDB(**user_in_db)

async def get_users(name: Optional[str] = None, min_age: Optional[int] = None, max_age: Optional[int] = None, is_activate: Optional[bool] = None, page: int = 1, limit: int = 10):
    query = {}
    if name:
        query["name"] = {"$regex": name, "$options": "i"}
    if min_age is not None:
        query["age"] = {"$gte": min_age}
    if max_age is not None:
        query["age"] = {"$lte": max_age}
    if is_activate is not None:
        query["is_activate"] = is_activate

    users = db.users.find(query).skip((page - 1) * limit).limit(limit)
    result = await users.to_list(length=limit)
    return [UserInDB(**user) for user in result]