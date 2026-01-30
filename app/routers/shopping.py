from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import deps

router = APIRouter()

# --- Cart Endpoints ---

@router.post("/cart/add", response_model=schemas.shopping.CartItem)
def add_to_cart(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.shopping.CartItemCreate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Add product to cart or update quantity if exists.
    """
    # Check if product exists
    product = crud.product.get(db, id=item_in.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    # Check if item already in cart
    existing_item = crud.cart.get_by_user_product(db, user_id=current_user.id, product_id=item_in.product_id)
    if existing_item:
        # Update quantity
        updated_item = crud.cart.update(db, db_obj=existing_item, obj_in={"quantity": existing_item.quantity + item_in.quantity})
        return updated_item
    
    # Create new
    item = crud.cart.create_with_user(db, obj_in=item_in, user_id=current_user.id)
    return item

@router.get("/cart", response_model=List[schemas.shopping.CartItem])
def get_cart(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Get current user's cart.
    """
    items = crud.cart.get_multi_by_user(db, user_id=current_user.id)
    return items

@router.put("/cart/update", response_model=schemas.shopping.CartItem)
def update_cart_item(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.shopping.CartItemCreate, # Contains product_id and quantity
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Update cart item quantity directly.
    """
    existing_item = crud.cart.get_by_user_product(db, user_id=current_user.id, product_id=item_in.product_id)
    if not existing_item:
        raise HTTPException(status_code=404, detail="Item not in cart")
    
    if item_in.quantity <= 0:
        crud.cart.remove(db, id=existing_item.id)
        return existing_item # Returned deleted item? Or handle response differently.
    
    updated_item = crud.cart.update(db, db_obj=existing_item, obj_in={"quantity": item_in.quantity})
    return updated_item

@router.delete("/cart/remove/{product_id}")
def remove_from_cart(
    *,
    db: Session = Depends(deps.get_db),
    product_id: int,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Remove item from cart.
    """
    item = crud.cart.get_by_user_product(db, user_id=current_user.id, product_id=product_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not in cart")
    crud.cart.remove(db, id=item.id)
    return {"message": "Item removed"}


# --- Favorites Endpoints ---

@router.post("/favorites/add", response_model=schemas.shopping.Favorite)
def add_to_favorites(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.shopping.FavoriteCreate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Add product to favorites.
    """
    product = crud.product.get(db, id=item_in.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    existing_fav = crud.favorite.get_by_user_product(db, user_id=current_user.id, product_id=item_in.product_id)
    if existing_fav:
        return existing_fav # Already exists
        
    fav = crud.favorite.create_with_user(db, obj_in=item_in, user_id=current_user.id)
    return fav

@router.get("/favorites", response_model=List[schemas.shopping.Favorite])
def get_favorites(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Get user favorites.
    """
    return crud.favorite.get_multi_by_user(db, user_id=current_user.id)

@router.delete("/favorites/remove/{product_id}")
def remove_from_favorites(
    *,
    db: Session = Depends(deps.get_db),
    product_id: int,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Remove from favorites.
    """
    fav = crud.favorite.get_by_user_product(db, user_id=current_user.id, product_id=product_id)
    if not fav:
        raise HTTPException(status_code=404, detail="Item not in favorites")
    crud.favorite.remove(db, id=fav.id)
    return {"message": "Item removed from favorites"}
