from typing import List, Optional
from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from enum import Enum

class OrderStatus(str, Enum):
    PENDING = "pending"
    PAID = "paid"
    CANCELLED = "cancelled"

class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal

class OrderItemCreate(OrderItemBase):
    pass

class OrderItem(OrderItemBase):
    id: int
    subtotal: Decimal
    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    pass

class OrderCreate(OrderBase):
    pass # No input needed as order is created from cart usually? 
    # Or frontend sends items?
    # Request says: "Convert cart -> order + order_items"
    # So creating order probably takes no arguments (uses current user's cart) OR takes specific items.
    # Let's assume it converts Cart.

class Order(OrderBase):
    id: int
    user_id: int
    total_amount: Decimal
    status: OrderStatus
    payment_reference: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    items: List[OrderItem] = []

    class Config:
        from_attributes = True

class PaymentVerify(BaseModel):
    order_id: int
    dummy_payment_token: str
