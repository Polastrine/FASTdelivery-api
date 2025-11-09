from fastapi import APIRouter

router = APIRouter(prefix="/auth")

from app.auth.service import AuthService
service = AuthService()



@router.post("/login")
async def login(credentials: dict):
    return service.login(credentials)

@router.post("/register")
async def register(user_data: dict):
    return service.register(user_data)
    