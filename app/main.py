from fastapi import FastAPI
from app.routers.user_router import userapi
from app.routers.product_router import productapi
from app.routers.category_router import categoryapi
from app.routers.cart_router import cartapi
from app.routers.order_router import orderapi
#from app.routers.user_router import productapi
from app.db.base import Base,engine

app=FastAPI()

@app.get('/')
def home():
    return "Welcome to Online Shopping Application Page"

app.include_router(userapi)
app.include_router(productapi)
app.include_router(categoryapi)
app.include_router(cartapi)
app.include_router(orderapi)


Base.metadata.create_all(bind=engine)