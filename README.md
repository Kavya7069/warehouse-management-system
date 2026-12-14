# Warehouse Management System (WMS)

A full-stack Warehouse Management System built with **FastAPI, Python, MySQL, and JavaScript** to manage warehouse records, product inventory, stock movements, and transaction history.

## Overview

This project provides a simple warehouse inventory management application that allows users to create warehouses, register products, track stock levels, and record inbound and outbound inventory operations.

The application exposes REST APIs through FastAPI and provides a lightweight web interface for interacting with the system.

## Features

- **Warehouse Management:** Create warehouse records with warehouse names and locations.
- **Product Management:** Register products with unique SKUs, initial quantities, and warehouse associations.
- **Inventory Tracking:** Manage product quantities through inbound and outbound stock operations.
- **Stock Validation:** Prevent outbound stock operations when the available quantity is insufficient.
- **Transaction History:** Maintain records of initial stock, inbound stock, and outbound stock transactions with timestamps.
- **Low-Stock Alerts:** Generate warnings when product quantities fall below their configured thresholds.
- **JWT Authentication:** Implement token-based authentication for warehouse creation.
- **Web Dashboard:** Interact with the application through a browser-based interface.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Database | MySQL |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Frontend | HTML, CSS, JavaScript |
| API Testing | FastAPI Swagger UI |

## Project Structure

```text
warehouse-management-system/
│
├── app/
│   ├── auth.py          # JWT token creation and verification
│   ├── crud.py          # Database CRUD operations
│   ├── database.py      # Database connection and session setup
│   ├── main.py          # FastAPI application and API endpoints
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic request schemas
│   └── services.py      # Inventory and stock management logic
│
├── frontend/
│   ├── index.html       # Dashboard interface
│   ├── script.js        # Frontend API integration
│   └── style.css        # Dashboard styling
│
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

Make sure the following are installed:

- Python 3.10 or later
- MySQL Server
- pip (Python package manager)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Kavya7069/warehouse-management-system.git
cd warehouse-management-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the MySQL Database

Create a database in MySQL:

```sql
CREATE DATABASE wms_db;
```

Configure your database connection using environment variables before running the application. The current code contains a hardcoded database connection string in `app/database.py`; update it to read from your environment before running the project.

### 5. Start the Backend Server

From the project root directory, run:

```bash
uvicorn app.main:app --reload
```

The FastAPI application will be available at:

```text
http://127.0.0.1:8000
```

### 6. Access the API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

```text
http://127.0.0.1:8000/docs
```

### 7. Launch the Frontend

Open `frontend/index.html` in your browser after starting the backend server.

The frontend communicates with the backend running at `http://127.0.0.1:8000`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/login` | Authenticate and generate a JWT token |
| POST | `/warehouses` | Create a warehouse |
| POST | `/products` | Register a product |
| GET | `/products` | Retrieve product records |
| POST | `/stock/inbound/{product_id}` | Add stock to a product |
| POST | `/stock/outbound/{product_id}` | Remove stock from a product |
| GET | `/transactions` | Retrieve stock transaction history |

### Example: Add Inbound Stock

```http
POST /stock/inbound/1
Content-Type: application/json
```

Request body:

```json
{
  "quantity": 20
}
```

### Example: Remove Outbound Stock

```http
POST /stock/outbound/1
Content-Type: application/json
```

Request body:

```json
{
  "quantity": 5
}
```

The outbound operation checks stock availability before updating the product quantity and returns a low-stock warning when the remaining quantity falls below the configured threshold.

## Database Design

The application uses three primary database models:

- **Warehouse:** Stores warehouse names and locations.
- **Product:** Stores product details, SKU, available quantity, low-stock threshold, and warehouse association.
- **StockTransaction:** Records initial, inbound, and outbound stock movements with quantities and timestamps.

## Future Improvements

- Role-based access control and authentication across all protected endpoints.
- Environment-based configuration for database credentials and JWT secrets.
- Warehouse and product update/delete operations.
- Improved frontend validation and error handling.
- Automated unit and integration testing.
- Docker-based application deployment.

## Author

**Kavya K**

[GitHub Profile](https://github.com/Kavya7069)
