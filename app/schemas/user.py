from pydantic import BaseModel

class UserCreate(BaseModel):
    id: str

class User(BaseModel):
    id: str
    login: str
    password: str

    class Config:
        from_attributes = True