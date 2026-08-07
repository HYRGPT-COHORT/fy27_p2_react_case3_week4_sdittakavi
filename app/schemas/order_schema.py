from pydantic import BaseModel,Field
class Order(BaseModel):
    user_id:int

class orderResponse(BaseModel):
    id:int
    user_id:int
    product_id:int
    quantity:int
    total_price:int

    class Config:
        orm_mode = True