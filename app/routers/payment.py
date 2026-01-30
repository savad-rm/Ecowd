from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid

from app import crud, models, schemas
from app.core import deps
from app.models.order import OrderStatus

router = APIRouter()

@router.post("/payments/verify", response_model=schemas.order.Order)
def verify_payment(
    *,
    db: Session = Depends(deps.get_db),
    payment_in: schemas.order.PaymentVerify,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Verify dummy payment and finalize order.
    """
    order = crud.order.get(db, id=payment_in.order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.user_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    if order.status == OrderStatus.PAID:
        raise HTTPException(status_code=400, detail="Order already paid")
        
    if payment_in.dummy_payment_token == "PAYMENT_SUCCESS":
        # 1. Update Order Status
        order.status = OrderStatus.PAID
        order.payment_reference = str(uuid.uuid4())
        
        # 2. Reduce Stock
        # Iterate over items
        for item in order.items:
            product = crud.product.get(db, id=item.product_id)
            if product:
                product.stock_qty -= item.quantity
                db.add(product)
        
        # 3. Clear Cart
        # In a real app we might not clear cart immediately or verify if cart items match order,
        # but here the order was created from cart.
        # We can clear all cart items for this user.
        cart_items = crud.cart.get_multi_by_user(db, user_id=current_user.id)
        for cart_item in cart_items:
            crud.cart.remove(db, id=cart_item.id)
            
        db.add(order)
        db.commit()
        db.refresh(order)
        return order
    else:
        raise HTTPException(status_code=400, detail="Payment failed")
