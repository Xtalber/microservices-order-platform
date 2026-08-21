"""Modular User, Inventory, Order, and API Gateway services."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Microservices Order Gateway", version="1.0.0")
USERS = {1: {"name": "Alice", "tier": "pro"}}
INVENTORY = {"sku-101": 10, "sku-202": 0}
ORDERS: list[dict] = []


class OrderCreate(BaseModel):
    user_id: int
    sku: str
    qty: int = Field(ge=1, le=20)


@app.post("/orders", status_code=201)
def create_order(req: OrderCreate):
    if req.user_id not in USERS:
        raise HTTPException(status_code=404, detail="User not found")
    avail = INVENTORY.get(req.sku, 0)
    if avail < req.qty:
        raise HTTPException(status_code=409, detail="Insufficient inventory")
    INVENTORY[req.sku] = avail - req.qty
    order = {"order_id": len(ORDERS) + 1, "user_id": req.user_id, "sku": req.sku, "qty": req.qty, "status": "confirmed"}
    ORDERS.append(order)
    return order
