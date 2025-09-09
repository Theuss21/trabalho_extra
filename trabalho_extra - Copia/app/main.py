from fastapi import FastAPI, HTTPException, Query
from app.models import UserCreate, UserInDB
from app.crud import create_user, get_users
from app.database import init_db

app = FastAPI()

@app.on_event("startup")
async def startup_db():
    await init_db()

@app.post("/users", response_model=UserInDB)
async def create_user_endpoint(user: UserCreate):
    return await create_user(user)

@app.get("/users", responde_model=list[UserInDB])
async def get_users_endpoint(q: str = None, min_age: int = Query(None), max_age: int = Query(None), is_activate: bool = Query(None), page: int = 1, limit: int = 10):
    return await get_users(q, min_age, max_age, is_activate, page, limit)