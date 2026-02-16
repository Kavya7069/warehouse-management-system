from sqlalchemy.orm import Session
from app.models import Warehouse, Product, StockTransaction, TransactionType

def create_warehouse(db: Session, data):
    warehouse = Warehouse(**data.dict())
    db.add(warehouse)
    db.commit()
    db.refresh(warehouse)
    return warehouse

def create_product(db: Session, data):
    product = Product(**data.dict())
    db.add(product)
    db.commit()
    db.refresh(product)
    # Log initial stock transaction
    if product.quantity > 0:
        txn = StockTransaction(
            product_id=product.id,
            quantity=product.quantity,
            type=TransactionType.INITIAL
        )
        db.add(txn)
        db.commit()

    return product

def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()

def log_transaction(db, product_id, qty, txn_type):
    txn = StockTransaction(
        product_id=product_id,
        quantity=qty,
        type=txn_type
    )
    db.add(txn)
