from app.repositories.user import UserRepository
from app.schemas.auth import UserRegister
from app.core.security import hash_password, verify_password, create_access_token




class AuthService:
    def __init__(self, user_repo:UserRepository):
        self.user_repo = user_repo

    async def register_user(self, user_data:UserRegister):
        existing_user =  await self.user_repo.get_by_email(user_data.email)
        if existing_user:
            raise ValueError("Email already registered")

        hashed_password = hash_password(user_data.password)
        return await self.user_repo.create(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_password
        )

    # async def login(self, email:str, password:str):


    async def login(self, email:str, password:str):
        user = await self.user_repo.get_by_email(email)
        if not user or not  verify_password(password, user.hashed_password):
            raise ValueError(" Invalid email or password ")

        token = create_access_token(str(user.id))
        return {"access_token":token, "token_type":"bearer"}
    

        


        