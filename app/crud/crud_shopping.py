from typing import List, Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.shopping import CartItem, Favorite
from app.schemas.shopping import CartItemCreate, CartItemUpdate, FavoriteCreate

class CRUDCartItem(CRUDBase[CartItem, CartItemCreate, CartItemUpdate]):
    def get_by_user_product(self, db: Session, *, user_id: int, product_id: int) -> Optional[CartItem]:
        return db.query(CartItem).filter(CartItem.user_id == user_id, CartItem.product_id == product_id).first()

    def get_multi_by_user(self, db: Session, *, user_id: int) -> List[CartItem]:
        return db.query(CartItem).filter(CartItem.user_id == user_id).all()

    def create_with_user(self, db: Session, *, obj_in: CartItemCreate, user_id: int) -> CartItem:
        db_obj = CartItem(
            user_id=user_id,
            product_id=obj_in.product_id,
            quantity=obj_in.quantity
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

class CRUDFavorite(CRUDBase[Favorite, FavoriteCreate, FavoriteCreate]): # Update schema same as create as no update logic
    def get_by_user_product(self, db: Session, *, user_id: int, product_id: int) -> Optional[Favorite]:
        return db.query(Favorite).filter(Favorite.user_id == user_id, Favorite.product_id == product_id).first()

    def get_multi_by_user(self, db: Session, *, user_id: int) -> List[Favorite]:
        return db.query(Favorite).filter(Favorite.user_id == user_id).all()

    def create_with_user(self, db: Session, *, obj_in: FavoriteCreate, user_id: int) -> Favorite:
        db_obj = Favorite(
            user_id=user_id,
            product_id=obj_in.product_id
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

cart = CRUDCartItem(CartItem)
favorite = CRUDFavorite(Favorite)
