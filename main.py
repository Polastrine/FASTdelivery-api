from fastapi import FastAPI
from dotenv import load_dotenv
import uvicorn

load_dotenv()

app = FastAPI()

from app import auth_router, orders_router

app.include_router(auth_router, tags=["auth"])
app.include_router(orders_router, tags=["orders"]) 

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)