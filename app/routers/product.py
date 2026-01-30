from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import deps

router = APIRouter()

@router.get("/", response_model=List[schemas.product.Product])
def read_products(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve products.
    """
    products = crud.product.get_multi(db, skip=skip, limit=limit)
    return products

@router.get("/{id}", response_model=schemas.product.Product)
def read_product(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
) -> Any:
    """
    Get product by ID.
    """
    product = crud.product.get(db, id=id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=schemas.product.Product)
def create_product(
    *,
    db: Session = Depends(deps.get_db),
    product_in: schemas.product.ProductCreate,
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Create new product (Superadmin only).
    """
    product = crud.product.create(db, obj_in=product_in)
    return product

@router.put("/{id}", response_model=schemas.product.Product)
def update_product(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    product_in: schemas.product.ProductUpdate,
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Update a product (Superadmin only).
    """
    product = crud.product.get(db, id=id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product = crud.product.update(db, db_obj=product, obj_in=product_in)
    return product

@router.delete("/{id}", response_model=schemas.product.Product)
def delete_product(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Delete a product (Superadmin only).
    """
    product = crud.product.get(db, id=id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    # Soft delete ?? User asked for soft delete.
    # We should update 'is_active' to False instead of remove.
    # But for strict Delete endpoint, maybe remove? 
    # Requirement: "DELETE /products/{id} (soft delete, superadmin only)"
    
    # So we update is_active = False unless we want to keep it in DB but hidden.
    # Let's simple CRUD remove if we want strict delete, but request says SOFT DELETE.
    # My models.Product has is_active.
    
    # Let's perform soft delete manually.
    # But generic CRUD remove is hard delete.
    # So I will do update.
    
    # product = crud.product.remove(db, id=id) # Hard delete
    
    # Soft delete:
    product.is_active = False
    db.add(product)
    db.commit()
    db.refresh(product)
    return product
