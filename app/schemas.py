from pydantic import BaseModel

class WarehouseCreate(BaseModel):
    name: str
    location: str

class ProductCreate(BaseModel):
    name: str
    sku: str
    quantity: int
    warehouse_id: int
    low_stock_threshold: int = 10

class StockUpdate(BaseModel):
    quantity: int
