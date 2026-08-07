from fastapi import FastAPI,HTTPException,APIRouter

from app.schemas import order_schema
from app.models import order_model,cart_models,product_model

from app.db.base import get_db

from fastapi.params import Depends # Dependency Injection - Provide object like database session
from sqlalchemy.orm import Session

orderapi = APIRouter()

@orderapi.post('/api/orders/checkout',response_model=list[order_schema.orderResponse],tags=["Orders"])
def checkout(req:order_schema.Order,db:Session=Depends(get_db)):
    cart_items=db.query(cart_models.Cart).filter(cart_models.Cart.user_id == req.user_id).all()
    if not cart_items:
        raise HTTPException(
            status_code=404,
            detail="Cart is empty"
        )
    orders = []

    for item in cart_items:
        product = db.query(product_model.Product).filter(product_model.Product.id == item.product_id).first()
        if product.available_quantity < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"{product.product_name} is out of stock"
            )
        product.available_quantity -= item.quantity

        new_order=order_model.Order(
            user_id=item.user_id,
            product_id = item.product_id,
            quantity=item.quantity,
            total_price = product.price * item.quantity
        )
        db.add(new_order)
        orders.append(new_order)
        db.delete(item)
        db.commit()

        for order in orders:
            db.refresh(order)
            
        return orders

@orderapi.get('/api/orders/{user_id}',response_model=list[order_schema.orderResponse],tags=["Orders"])
def get_order_history(user_id:int,db:Session=Depends(get_db)):
    orders = db.query(order_model.Order).filter(order_model.Order.user_id == user_id).all()
    if not orders:
        raise HTTPException(
            status_code=404,
            detail="No orders found"
        )
    return orders

@orderapi.get('/api/orders/details/{order_id}',response_model=order_schema.orderResponse,tags=["Orders"])
def get_order_details(order_id:int,db:Session=Depends(get_db)):
    order = db.query(order_model.Order).filter(order_model.Order.id == order_id).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="order not found"
        )
    return order