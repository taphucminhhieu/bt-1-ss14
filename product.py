from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import Product, ProductCreate
import app.services.product as service

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=list[Product])
def read_products(db: Session = Depends(get_db)):
    return service.get_products(db)


@router.get("/{product_id}", response_model=Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    db_product = service.get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404)
    return db_product


@router.post("/", response_model=Product)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return service.create_product(db, product)


@router.put("/{product_id}", response_model=Product)
def update_product(product_id: int, product: ProductCreate, db: Session = Depends(get_db)):
    db_product = service.update_product(db, product_id, product)
    if not db_product:
        raise HTTPException(status_code=404)
    return db_product


@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    if not service.delete_product(db, product_id):
        raise HTTPException(status_code=404)
    return {"message": "Success"}
