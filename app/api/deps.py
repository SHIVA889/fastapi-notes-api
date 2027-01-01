from uuid import UUID
import jwt

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.core.config import get_settings
from app.models.user import User
from fastapi import Request
from redis.asyncio import Redis


settings = get_settings()


oauth_scheme= OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


async def get_redis(request:Request)->Redis:
    return request.app.state.redis


async def get_current_user(token:str=Depends(oauth_scheme), db:AsyncSession = Depends(get_db))->User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid authentication credentials ",
        headers={"WWW-":"Bearer Authenticate"}
    )

    # used secret key to verify the token wasn't forged and has'nt expired
    try:
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms = [settings.algorithm]
        )
        user_id = payload.get("sub")
        if not user_id:
            raise credentials_exception
        parsed_user_id = UUID(user_id)


    except(jwt.InvalidTokenError, ValueError):
        raise credentials_exception

    user = await db.get(User, parsed_user_id)
    if user is None:
        raise credentials_exception
    return user


