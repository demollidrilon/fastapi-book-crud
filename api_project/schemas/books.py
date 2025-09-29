from pydantic import BaseModel, Field
from typing import List

class BookBase(BaseModel):
    title: str
    author: str
    description: str
    rating: int
    
class BookCreate(BookBase):
    title: str = Field(min_length = 1)
    author: str = Field(min_length = 1)
    description: str = Field(min_length = 1, max_length = 100)
    rating: int = Field(ge = 1, le = 100)

class BookRead(BookBase):
    id: int
    model_config = {"from_attributes": True}

class BookUpdate(BaseModel):
    title: str | None = Field(default = None, min_length = 1)
    author: str | None = Field(default = None, min_length = 1)
    description: str | None = Field(default = None, min_length = 1, max_length = 100)
    rating: int | None = Field(default = None, ge = 1, le = 100)

class PaginatedBooks(BaseModel):
    total: int
    items: List[BookRead]