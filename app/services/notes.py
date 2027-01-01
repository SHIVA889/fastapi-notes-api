from app.repositories.notes import NotesRepository
from app.schemas.notes import NoteUpdate, NoteCreate, NoteResponse
from uuid import UUID
import uuid
from app.models.note import Note
from redis.asyncio import Redis
import json

# Here we need repository (Note) to get its functions where those function interact with database 
# Here NoteRepository needs asyncsession db - so it can perform operations with database(postgreeaql)
class NoteService:
    def __init__(self, repository :NotesRepository, redis:Redis):
        self.repository = repository # -> dependency injection
        self.redis= redis
        self.cache_ttl = 300

    def _note_key(self, user_id:UUID, note_id:UUID)->str:
        return f"user:{user_id}:note{note_id}"

    def _list_key(self, user_id:UUID, 
                        category:str|None, 
                        is_published:bool|None,
                        limit:int,
                        offset:int,
                )->str:
        return f"user:{user_id}:notes{category}:{is_published}:{limit}:{offset}"

    async def _invalidate_user_lists(self, user_id:UUID)->None:
        # Deletes all cached get_all filter combinations for this user
        pattern=f"user:{user_id}:notes*"
        keys= [keys async for keys in  self.redis.scan_iter(match=pattern)]
        if keys:
            await self.redis.delete(*keys)




    async def create(self, note_data:NoteCreate, user_id:UUID):
        conv = note_data.model_dump()
        res = await  self.repository.store_notes(conv, user_id)
        await self._invalidate_user_lists(user_id)
        return NoteResponse.model_validate(res)

    async def get_all(self, user_id:UUID,
                    category:str | None= None,
                    is_published:bool | None = None,
                    limit:int = 10,
                    offset : int = 0
            )->list[NoteResponse]:

        cache_key =self._list_key(user_id, category, is_published, limit, offset)
        
        # Check redis cache
        cached = await self.redis.get(cache_key)
        if cached:
            items = json.loads(cached)
            return [NoteResponse.model_validate(item) for item in items]

        #  Query postgresl on cache miss 
        result =  await self.repository.get_all(
            user_id=user_id,
            category=category,
            is_published=is_published,
            limit=limit,
            offset=offset
        )
        notes =  [ NoteResponse.model_validate(note)  for note in result]

        # Store serialized in redis
        await self.redis.set(
            cache_key,
            json.dumps([n.model_dump(mode="json") for n in notes]),
            ex=self.cache_ttl,
        )
        return notes
         

    async def get_by_id(self, note_id:uuid.UUID, user_id:UUID):
        cache_key = self._note_key(user_id, note_id)

        # checks redis cache
        cached = await self.redis.get(cache_key)
        if cached:
            return NoteResponse.model_validate_json(cached)

        # query postgree if cache miss
        note = await  self.repository.get_by_id(note_id, user_id)
        if note is None:
            raise ValueError(f"Note with {note_id} not found ")

        # store in redis
        note_schema = NoteResponse.model_validate(note)
        await self.redis.set(
            cache_key,
            note_schema.model_dump_json(),
            ex=self.cache_ttl
        )
        return note_schema



    async def update(self,note_id:uuid.UUID, user_id:UUID,  note_data:NoteUpdate):
        update_data = note_data.model_dump(exclude_none=True)
        result = await  self.repository.update(note_id,user_id, update_data)
        if result is None:
            raise ValueError(f"Note with id {note_id} not found")
        await self.redis.delete(self._note_key(user_id, note_id))
        await self._invalidate_user_lists(user_id)
        return NoteResponse.model_validate(result)
    
    
    async def delete(self, note_id:UUID, user_id:UUID):
        deleted =await  self.repository.delete(note_id, user_id)
        if deleted is None:
            raise ValueError(f"Note id with {note_id}")

        await self.redis.deleted(self._note_key(user_id, note_id))
        return {"message":f"Note id {note_id} deleted successfully!!!"}

    
