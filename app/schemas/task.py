from pydantic import BaseModel

class TaskCreate(BaseModel):
    description: str

class Task(BaseModel):
    id: str
    description: str
    is_active: bool = False

    class Config:
        from_attributes = True