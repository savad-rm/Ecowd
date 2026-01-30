from typing import Optional, List
from pydantic import BaseModel
from app.schemas.product import Product

# Cart
class CartItemBase(BaseModel):
    product_id: int
    quantity: int

class CartItemCreate(CartItemBase):
    pass

class CartItemUpdate(BaseModel):
    quantity: int

class CartItemInDBBase(CartItemBase):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True

class CartItem(CartItemInDBBase):
    product: Optional[Product] = None

# Favorite
class FavoriteBase(BaseModel):
    product_id: int

class FavoriteCreate(FavoriteBase):
    pass

class FavoriteInDBBase(FavoriteBase):
    id: int
    user_id: int
    class Config:
        from_attributes = True

class Favorite(FavoriteInDBBase):
    product: Optional[Product] = None

class CartList(BaseModel):
    items: List[CartItem]
    total_price: float = 0.0 # Just for convenience in response
