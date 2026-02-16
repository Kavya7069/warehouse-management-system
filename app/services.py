from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models import Product, TransactionType
from app.crud import log_transaction


def inbound_stock(db: Session, product_id: int, qty: int):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.quantity += qty
    log_transaction(db, product_id, qty, TransactionType.INBOUND)

    db.commit()
    return product

def outbound_stock(db: Session, product_id: int, qty: int):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.quantity < qty:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    product.quantity -= qty
    log_transaction(db, product_id, qty, TransactionType.OUTBOUND)

    db.commit()

    response = {
        "product_id": product.id,
        "remaining_quantity": product.quantity
    }

    if product.quantity < product.low_stock_threshold:
        response["warning"] = "Low stock alert!"

    return response
