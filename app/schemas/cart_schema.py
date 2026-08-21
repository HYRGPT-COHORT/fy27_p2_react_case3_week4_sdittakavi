from pydantic import BaseModel,Field,HttpUrl

class Cart(BaseModel):
    user_id:int
    product_id:int
    quantity:int = Field(...,gt=0)

class CartUpdate(BaseModel):
    quantity: int = Field(..., gt=0, description="Must be greater than 0")

class CartResponse(BaseModel):
    id:int
    user_id:int
    product_id:int
    quantity:int

    class Config:
        orm_mode = True