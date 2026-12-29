from app.repositories.notes import NotesRepository
from app.schemas.notes import NoteUpdate, NoteCreate, NoteResponse
from uuid import UUID
import uuid
from app.models.note import Note

# Here we need repository (Note) to get its functions where those function interact with database 
# Here NoteRepository needs asyncsession db - so it can perform operations with database(postgreeaql)
class NoteService:
    def __init__(self, repository :NotesRepository):
        self.repository = repository # -> dependency injection

    async def create(self, note_data:NoteCreate, user_id:UUID):
        conv = note_data.model_dump()
        res = await  self.repository.store_notes(conv, user_id)
        return NoteResponse.model_validate(res)

    async def get_all(self, user_id:UUID,
                    category:str | None= None,
                    is_published:bool | None = None,
                    limit:int = 10,
                    offset : int = 0
            )->list[NoteResponse]:
        result =  await self.repository.get_all(
            user_id=user_id,
            category=category,
            is_published=is_published,
            limit=limit,
            offset=offset
        )
        return [ NoteResponse.model_validate(note)  for note in result]
         

    async def get_by_id(self, note_id:uuid.UUID, user_id:UUID):
        note = await  self.repository.get_by_id(note_id, user_id)
        if note is None:
            raise ValueError(f"Note with {note_id} not found ")
        return NoteResponse.model_validate(note)


    async def update(self,note_id:uuid.UUID, user_id:UUID,  note_data:NoteUpdate):
        update_data = note_data.model_dump(exclude_none=True)
        result = await  self.repository.update(note_id,user_id, update_data)
        if result is None:
            raise ValueError(f"Note with id {note_id} not found")
        return NoteResponse.model_validate(result)
    
    
    async def delete(self, note_id:UUID, user_id:UUID):
        deleted =await  self.repository.delete(note_id, user_id)
        if deleted is None:
            raise ValueError(f"Note id with {note_id}")
        return {"message":f"Note id {note_id} deleted successfully!!!"}

    
