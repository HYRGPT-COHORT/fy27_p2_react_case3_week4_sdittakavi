from pydantic import BaseModel,Field

class Order(BaseModel):
    user_id:int
    # product_id:int
    # quantity:    int = Field(..., gt=0)
    # total_price:int =  Field(..., gt=0)


class orderResponse(BaseModel):
    id:int
    user_id:int
    product_id:int
    quantity:int
    total_price:int

    class Config:
        orm_mode = True