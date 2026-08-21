from pydantic import BaseModel,Field,EmailStr
from typing import Optional

class User(BaseModel):
    name:str = Field(...,min_length=2,max_length=100)
    email:EmailStr
    #email:str
    password:str = Field(...,min_length=4,max_length=72)
    mobile:str = Field(...,min_length=10)
    role:  Optional[str] = "customer"   # NEW default = customer


class userLogin(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    mobile:str
    role:str  # NEW 

    class Config:
        orm_mode=True

class TokenResponse(BaseModel):
    access_token: str
    token_type:   str = "bearer"
    role:         str
    user_id:      int
    name:         str