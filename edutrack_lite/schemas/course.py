from pydantic import BaseModel
from typing import Optional

class CourseBase(BaseModel):
    title: str
    description: str

class CourseCreate(CourseBase):
    pass

class CourseResponse(CourseBase):
    id: int
    is_open: bool = True

    class Config:
        orm_mode = True
