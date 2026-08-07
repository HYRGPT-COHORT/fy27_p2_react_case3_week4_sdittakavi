from pydantic import BaseModel,Field,EmailStr

class User(BaseModel):
    name:str = Field(...,min_length=2,max_length=100)
    email:EmailStr
    #email:str
    password:str = Field(...,min_length=4,max_length=8)
    mobile:str = Field(...,min_length=10)


class userLogin(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    mobile:str

    class Config:
        orm_mode=True
