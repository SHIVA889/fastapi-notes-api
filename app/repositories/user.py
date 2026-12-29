
# Interact with database


from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import  UUID
from app.models.user import User

class UserRepository:
    def __init__(self, db:AsyncSession):
        self.db = db

    # Finding the users by email 
    async def get_by_email(self, email:str):
        result = await self.db.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()

    # create new user 
    async def create(
            self, username:str,
            email:str,
            hashed_password:str
    ):

        user = User(
            username= username,
            email = email,
            hashed_password =hashed_password
        )
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def get_by_id(self, user_id:UUID)->User | None :
        result = await self.db.execute(
            select(User).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    


    
        
        