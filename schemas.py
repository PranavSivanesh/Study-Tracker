from pydantic import BaseModel
from typing import Optional
import datetime

class SubjectCreate(BaseModel):
    name : str

class SubjectResponse(BaseModel):
    id : int
    name : str
    created_at : datetime.datetime

    class Config:
        from_attributes = True

class StudySessionCreate(BaseModel):
    subject_id : int
    start_time : datetime
