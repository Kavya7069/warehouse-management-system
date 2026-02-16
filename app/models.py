from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base

import enum

class TransactionType(enum.Enum):
    INITIAL = "INITIAL"
    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True)
    location = Column(String(100))

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    sku = Column(String(50), unique=True)
    quantity = Column(Integer, default=0)
    low_stock_threshold = Column(Integer, default=10)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))

class StockTransaction(Base):
    __tablename__ = "stock_transactions"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    type = Column(Enum(TransactionType))
    quantity = Column(Integer)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
