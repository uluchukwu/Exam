from pydantic import BaseModel
from datetime import date
from typing import Optional

class EnrollmentBase(BaseModel):
    user_id: int
    course_id: int

class EnrollmentCreate(EnrollmentBase):
    pass

class EnrollmentResponse(EnrollmentBase):
    id: int
    enrolled_date: date
    completed: bool = False

    class Config:
        orm_mode = True
