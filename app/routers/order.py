from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import deps
from app.models.order import OrderStatus

router = APIRouter()

@router.post("/orders/create", response_model=schemas.order.Order)
def create_order(
    *,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Create Order from current Cart.
    """
    # 1. Get Cart Items
    cart_items = crud.cart.get_multi_by_user(db, user_id=current_user.id)
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")
    
    # 2. Calculate Total and Create Order
    total_amount = 0
    order_items_data = []
    
    # Check stock first?
    for item in cart_items:
        product = crud.product.get(db, id=item.product_id)
        if not product:
            raise HTTPException(status_code=400, detail=f"Product {item.product_id} not found")
        if not product.is_active:
             raise HTTPException(status_code=400, detail=f"Product {product.name} is inactive")
        if product.stock_qty < item.quantity:
             raise HTTPException(status_code=400, detail=f"Not enough stock for {product.name}")
        
        unit_price = product.price
        subtotal = unit_price * item.quantity
        total_amount += subtotal
        
        order_items_data.append({
            "product_id": item.product_id,
            "quantity": item.quantity,
            "unit_price": unit_price,
            "subtotal": subtotal
        })
        
    # Create Order
    db_order = models.Order(
        user_id=current_user.id,
        total_amount=total_amount,
        status=OrderStatus.PENDING
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    # Create Order Items
    for data in order_items_data:
        db_item = models.OrderItem(
            order_id=db_order.id,
            product_id=data["product_id"],
            quantity=data["quantity"],
            unit_price=data["unit_price"],
            subtotal=data["subtotal"]
        )
        db.add(db_item)
    
    db.commit()
    db.refresh(db_order)
    
    return db_order

@router.get("/orders", response_model=List[schemas.order.Order])
def get_orders(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Get user orders.
    """
    return crud.order.get_multi_by_user(db, user_id=current_user.id)
