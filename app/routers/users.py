import csv

from fastapi import APIRouter, Form

from app.config import settings
from app.schemas import RegisterUser, UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
def read_user(user_id: int, name: str) -> dict[str, str | int]:
    with open(settings.csv_file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([f"User {user_id}", f"Name {name}"])

    return {"user_id": user_id, "name": name, "message": "saved in CSV"}


@router.get("/{user_id}/details")
def read_user_details(user_id: int, include_email: bool = False) -> dict[str, str | int]:
    if include_email:
        return {"user_id": user_id, "include_email": "email included"}
    return {"user_id": user_id, "include_email": "email not included"}


@router.post("/", response_model=UserResponse)
async def create_user(user: UserCreate) -> UserResponse:
    return UserResponse(name=user.name, age=user.age)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int) -> UserResponse:
    return UserResponse(name=f"User {user_id}", age=33)


@router.post("/register")
async def register(user: RegisterUser) -> RegisterUser:
    return user


@router.post("/login")
async def login(username: str = Form(...), password: str = Form(...)) -> dict[str, str]:
    return {"username": username, "message": "Login successful"}

