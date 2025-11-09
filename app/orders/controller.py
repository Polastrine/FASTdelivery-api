from fastapi import APIRouter

router = APIRouter(prefix="/orders")

from app.orders.service import OrderService
service = OrderService()


@router.get("/")
async def get_orders():
    return service.get_orders()

@router.post("/")
async def create_order(order_data: dict):
    return service.create_order(order_data)