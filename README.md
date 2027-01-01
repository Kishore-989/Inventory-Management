# Inventory Management System

A Python full-stack inventory application built with Django REST Framework and React.
It supports product/category management, JWT authentication, order creation, and stock updates.

## Features
- JWT-based login
- Create, read, update and delete products
- Product categories
- Create orders and automatically decrement stock
- React interface for viewing and adding products
- Django admin for managing records

## Stack
- Python 3.11+
- Django + Django REST Framework
- SimpleJWT
- React + Vite
- SQLite by default; PostgreSQL can be configured through environment variables

## Run the backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Backend: http://127.0.0.1:8000

## Run the frontend
Open another terminal:
```bash
cd frontend
npm install
npm run dev
```
Frontend: http://localhost:5173

Log in using the superuser credentials created above. The frontend stores the access token in browser local storage for this learning project.

## API endpoints
- `POST /api/token/` — obtain JWT tokens
- `POST /api/token/refresh/` — refresh access token
- `GET/POST /api/categories/`
- `GET/POST /api/products/`
- `GET/PUT/PATCH/DELETE /api/products/<id>/`
- `GET/POST /api/orders/`

Product and category endpoints require authentication. Orders are created by the logged-in user.

## Before publishing
1. Run migrations and test the API locally.
2. Add screenshots to this README after running the application.
3. Replace the sample configuration with production-grade secret management before deployment.
4. Do not commit `.env`, database files, virtual environments, or secrets.
5. Add tests for stock validation, authentication, and order transactions before describing the project as production-ready.

## Resume note
Only describe features as completed after you have run and verified them yourself. This repository is a starter implementation, not evidence of production deployment.
