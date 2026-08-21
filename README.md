# filename: README.md

# 🛒 Online Shopping Application

A RESTful API built with **FastAPI**, **SQLAlchemy** and **PostgreSQL** that supports
user registration, product management, cart operations, and order checkout.

---

## 🚀 Tech Stack

| Layer        | Technology                |
|--------------|---------------------------|
| Framework    | FastAPI                   |
| ORM          | SQLAlchemy                |
| Database     | PostgreSQL                |
| Validation   | Pydantic V2               |
| Server       | Uvicorn                   |
| Language     | Python 3.10+              |

---

## 📁 Project Structure

CaseStudy/
│
├── app/
│   ├── main.py                  # App entry point, router registration
│   │
│   ├── db/
│   │   └── base.py              # DB engine, session, Base
│   │
│   ├── models/
│   │   ├── user_model.py        # User SQLAlchemy model
│   │   ├── product_model.py     # Product SQLAlchemy model
│   │   ├── category.py          # Category SQLAlchemy model
│   │   ├── cart_models.py       # Cart SQLAlchemy model
│   │   └── order_model.py       # Order SQLAlchemy model
│   │
│   ├── schemas/
│   │   ├── user_schema.py       # User Pydantic schemas
│   │   ├── product_schema.py    # Product Pydantic schemas
│   │   ├── category_schema.py   # Category Pydantic schemas
│   │   ├── cart_schema.py       # Cart Pydantic schemas
│   │   └── order_schema.py      # Order Pydantic schemas
│   │
│   └── routers/
│       ├── user_router.py       # User endpoints
│       ├── product_router.py    # Product endpoints
│       ├── category_router.py   # Category endpoints
│       ├── cart_router.py       # Cart endpoints
│       └── order_router.py      # Order endpoints
│
├── env/                         # Virtual environment (do not commit)
├── .gitignore
├── requirements.txt
└── README.md


#2. Create & Activate Virtual Environment
# Windows
python -m venv env
env\Scripts\activate

# macOS / Linux
python -m venv env
source env/bin/activate

# install requirements
pip install -r requirements.txt

# Configure Database
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://<user>:<password>@localhost:5432/<dbname>"

# Open API Docs
http://127.0.0.1:8000/docs       ← Swagger UI

# Requirements
fastapi
uvicorn
sqlalchemy
psycopg2-binary
pydantic[email]

# Entity Relationships
User        ──<  Cart    >──  Product
User        ──<  Orders  >──  Product
Category    ──<  Products

