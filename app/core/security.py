from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash
from app.core.config import get_settings

settings = get_settings()

password_hash = PasswordHash.recommended()

def hash_password(plain_password:str)->str:
    return password_hash.hash(plain_password)


def verify_password(plain_password:str, hashed_password:str)->bool:
    return password_hash.verify(plain_password, hashed_password)

# The Token generator 
def create_access_token(user_id:str)->str:
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expiring_minutes
    )

    payload = {
        "sub":user_id,
        "exp":expire
    }
    # Sign it using your private SECRET_KEY and return the JWT string
    """"
    JWT token and secret key ? 
    """
    return jwt.encode(
        payload,
        settings.secret_key,
        algorithm=settings.algorithm,
    )

