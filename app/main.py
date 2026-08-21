from fastapi import FastAPI,Request
from app.routers.user_router import userapi
from app.routers.product_router import productapi
from app.routers.category_router import categoryapi
from app.routers.cart_router import cartapi
from app.routers.order_router import orderapi
from app.routers.admin_router    import adminapi 
import time
#from app.routers.user_router import productapi
from app.db.base import Base,engine
from app.utils.logger import logger

# logger = get_logger("main")

Base.metadata.create_all(bind=engine)

app=FastAPI(
    title="Online Shopping API",
    description="FastAPI · PostgreSQL · JWT · RBAC · Admin APIs"
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """
    Logs every incoming request and outgoing response.

    WHY MIDDLEWARE?
      Runs automatically on ALL routes → no need to add
      logging to every single endpoint individually!

    LOGS:
      → Method + URL of every request
      → Response status code
      → Time taken in milliseconds
      → Errors with full detail
    """
    start_time = time.time()

    logger.info(f"REQUEST  → {request.method} {request.url.path}")

    try:
        response = await call_next(request)
        duration = (time.time() - start_time) * 1000
        logger.info(
            f"RESPONSE → {request.method} {request.url.path} "
            f"| Status: {response.status_code} "
            f"| Time: {duration:.2f}ms"
        )
        return response

    except Exception as e:
        duration = (time.time() - start_time) * 1000
        logger.error(
            f"ERROR    → {request.method} {request.url.path} "
            f"| {str(e)} | Time: {duration:.2f}ms",
            exc_info=True                    # ← full stack trace in log!
        )
        raise

@app.get('/')
def home():
    return "Welcome to Online Shopping Application Page"

app.include_router(userapi)
app.include_router(productapi)
app.include_router(categoryapi)
app.include_router(cartapi)
app.include_router(orderapi)
app.include_router(adminapi)
  


