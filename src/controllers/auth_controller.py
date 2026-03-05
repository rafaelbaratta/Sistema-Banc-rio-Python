from fastapi import APIRouter

from src.schemas.auth_schema import LoginCreate
from src.security import sign_jwt
from src.views.auth_view import LoginResponse

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", summary="Autenticação", response_model=LoginResponse)
async def login(data: LoginCreate):
    return sign_jwt(user_id=data.user_id)
