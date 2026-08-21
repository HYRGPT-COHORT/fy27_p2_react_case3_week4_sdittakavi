from pydantic import BaseModel,Field,HttpUrl
from decimal import Decimal

class Product(BaseModel):
    product_name:str = Field(...,min_length=1,description="Unique product name")
    description:str | None = Field(default=None,max_length=2000)
    category_id: int 
    price: int = Field(...,gt=0)
    available_quantity: int = Field(default=0)
    product_url: HttpUrl | None = Field(default=None)


class ProductResponse(BaseModel):
    id : int
    product_name: str
    description:str
    category_id:int
    price: int
    available_quantity:int
    product_url:str | None
    is_active: bool = True 

    class config:
        orm_mode=True