# Router

from fastapi import APIRouter, Depends, HTTPException, status
from app.services.auth import AuthService # Provides register_user() and login()
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.repositories.user import UserRepository

from app.schemas.auth import UserRegister, TokenResponse


router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", status_code=201)
async def register(data:UserRegister,db:AsyncSession = Depends(get_db)):
    service= AuthService(UserRepository(db))
    try:
        user = await service.register_user(data)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    return {
        "id":str(user.id),
        "username":user.username,
        "email":user.email
    }

@router.post("/login", response_model=TokenResponse)
async def login(
    form_data:OAuth2PasswordRequestForm=Depends(), # -> why empty depends() here ?
    db:AsyncSession = Depends(get_db)
):
    service = AuthService(UserRepository(db))
    try:
        token = await service.login( # it already returns a dict we dont need to 
            email=form_data.username,
            password=form_data.password
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password "
        )

    return token