from pydantic import BaseModel,Field,HttpUrl

class Category(BaseModel):
    category_name : str = Field(...,min_length=2,max_length=100)

class CategoryResponse(BaseModel):
    id :int
    category_name:str

    class Config:
        orm_mode = True    
