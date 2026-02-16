from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from app import models, schemas, crud, services
from app.database import SessionLocal, engine
from app.auth import verify_token
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Warehouse Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():#creates a new database session for a request and closes it after the request is finished
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/warehouses")#endpoint to create a new warehouse
def add_warehouse(data: schemas.WarehouseCreate, db: Session = Depends(get_db), user = Depends(verify_token)):
    return crud.create_warehouse(db, data)

@app.post("/products")
def add_product(data: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, data)

@app.post("/stock/inbound/{product_id}")
def inbound(product_id: int, data: schemas.StockUpdate, db: Session = Depends(get_db)):
    return services.inbound_stock(db, product_id, data.quantity)

@app.post("/stock/outbound/{product_id}")
def outbound(product_id: int, data: schemas.StockUpdate, db: Session = Depends(get_db)):
    return services.outbound_stock(db, product_id, data.quantity)

@app.get("/products")
def list_products(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(models.Product).offset(skip).limit(limit).all()

@app.get("/transactions")
def list_transactions(product_id: int | None = None, db: Session = Depends(get_db)):
    query = db.query(models.StockTransaction)

    if product_id:
        query = query.filter(models.StockTransaction.product_id == product_id)

    return query.order_by(models.StockTransaction.timestamp.desc()).all()

from app.auth import create_token

@app.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "admin123":
        return {"access_token": create_token(username)}
    return {"error": "Invalid credentials"}
