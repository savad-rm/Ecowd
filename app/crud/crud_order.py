from typing import List
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.order import Order, OrderItem, OrderStatus
from app.schemas.order import OrderCreate, OrderCreate as OrderUpdate # Using Create as Update for simplicity or define new

class CRUDOrder(CRUDBase[Order, OrderCreate, OrderCreate]):
    def get_multi_by_user(self, db: Session, *, user_id: int) -> List[Order]:
        return db.query(Order).filter(Order.user_id == user_id).all()

order = CRUDOrder(Order)
