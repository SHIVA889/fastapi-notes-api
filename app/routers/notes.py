from fastapi import APIRouter, Request, Depends, HTTPException, status, Query
from app.schemas.notes import NoteResponse, NoteCreate, NoteUpdate
from app.services.notes import NoteService
from app.repositories.notes import NotesRepository
from uuid import UUID
from app.db.session import get_db
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_current_user
from app.models.user import User
from redis.asyncio import Redis

from app.api.deps import get_redis


router = APIRouter(prefix ="/note",tags=["Note Management"])

# In any  router we we need to get service 
def get_note_service(db:Annotated[AsyncSession, Depends(get_db)],
                    redis:Annotated[Redis, Depends(get_redis)]                
    )->NoteService:
    repo = NotesRepository(db)
    return NoteService(repository=repo, redis=redis)

# Annotated[actual_type, Depends(extra_metadata)
ServiceDep = Annotated[NoteService, Depends(get_note_service)]
CurrentUser = Annotated[User, Depends(get_current_user)]

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=NoteResponse)
async def create(note_data:NoteCreate, current_user:CurrentUser,  service:NoteService = Depends(get_note_service)):
    return await service.create(note_data, current_user.id)

@router.get("/", response_model=list[NoteResponse])
async def get_all_notes(
    current_user:CurrentUser,
    service:ServiceDep,
    category:str | None =Query(default=None, description="Filter by category"),
    is_published:bool | None =Query(default=None, description="filter by publish status"),
    limit :int = Query(default=10, ge=1, le=100, description="Max notes per page"),
    offset:int = Query(default=0, ge=0, le=0, description="Number of notes to skipp "),
    ):
    return await service.get_all(
        user_id=current_user.id,
        category=category,
        is_published=is_published,
        limit=limit,
        offset=offset
    )
  
@router.get("/{note_id}")
async def get_by_id(note_id:UUID , current_user:CurrentUser, service:ServiceDep):
    try:
        return await  service.get_by_id(note_id, current_user.id)
    except ValueError as e:
        raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.patch("/{note_id}")
async def update_note(note_id:UUID,current_user:CurrentUser, note_data:NoteUpdate, service:ServiceDep):
    try:
        return await service.update(note_id, current_user.id, note_data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

    
@router.delete("/{note_id}")
async def delete_note(note_id:UUID, current_user:CurrentUser,  service:ServiceDep):
    try:
        return await service.delete(note_id, current_user.id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))






