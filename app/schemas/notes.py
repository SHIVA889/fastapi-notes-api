from pydantic import BaseModel, Field, ConfigDict
from typing import Optional 
from uuid import UUID

class NoteCreate(BaseModel):
    title:str
    content:str
    category:str
    is_published:bool = Field(default=False)


# It need optional fields 
class NoteUpdate(BaseModel):
    title:str | None = Field(default=None, examples=[None])
    content :str | None = Field(default=None, examples=[None])
    category :str | None = Field(default=None, examples=[None])
    is_published:bool | None = None


class NoteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:UUID
    title:str
    content:str
