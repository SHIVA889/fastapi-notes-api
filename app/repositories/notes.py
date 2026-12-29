
# Communicates with database

from app.schemas.notes import NoteCreate, NoteResponse, NoteUpdate
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.note import Note
from sqlalchemy import select
from uuid import UUID


class NotesRepository:

    def __init__(self, db:AsyncSession):
        self.db = db

    # def _check_exists(self, note_id:int):
    #    return self.store.get(note_id)

    async def store_notes(self,note_data:dict, user_id:UUID)->Note:
        new_note = Note(**note_data, user_id = user_id)
        self.db.add(new_note)
        await self.db.commit()
        await self.db.refresh(new_note)
        return new_note
  
    
    async def get_all(self, user_id:UUID,
                    category:str | None = None,
                    is_published : bool | None = None,
                    limit : int = 10,
                    offset : int = 0,
                ) ->list[Note]:
        query = select(Note).where(Note.user_id == user_id)

        # Each if block chains another .where() ont query 
        if category is not None:
            query = query.where(Note.category == category)
        if is_published is not None:
            query = query.where(Note.is_published == is_published)
        query= query.order_by(Note.created_at.desc()).limit(limit).offset(offset)

        result =  await self.db.execute(query)
        return list(result.scalars().all())

    
    
        
    async def get_by_id(self, note_id:UUID, user_id:UUID):
        result =  await self.db.execute(
            select(Note).where(
                Note.id == note_id, 
                Note.user_id == user_id
            )
        )
        return result.scalar_one_or_none()
    

    async def update(self, note_id:UUID, user_id:UUID,  update_data:dict):
        note = await self.get_by_id(note_id, user_id)
        if note is None:
            return None
        for key, value in update_data.items():
            setattr(note, key,value)

        await self.db.commit()
        await self.db.refresh(note)
        return note
    

    async def delete(self, note_id:UUID, user_id:UUID):
        note = await self.get_by_id(note_id, user_id)
        if note is None:
            return None
        await self.db.delete(note)
        await self.db.commit()
        return True

        