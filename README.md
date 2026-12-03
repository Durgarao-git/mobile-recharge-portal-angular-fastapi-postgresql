# Mobile Recharge Portal

A full-stack Mobile Recharge Portal built using Angular, FastAPI, and PostgreSQL.

This project allows users to register, authenticate, browse recharge plans, perform mobile recharges, and view recharge history. It also includes an administrative portal for managing users, operators, recharge plans, and reports.

---

## Project Overview

The objective of this project is to build a modern telecom recharge management platform with secure authentication, role-based authorization, and a scalable architecture.

This project is being developed to strengthen skills in:

- Angular
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Role-Based Authorization (RBAC)
- REST APIs
- Full-Stack Development

---

## Tech Stack

### Frontend

- Angular
- TypeScript
- Angular Router
- RxJS
- Angular Material (Planned)

### Backend

- FastAPI
- SQLAlchemy
- Pydantic
- JWT Authentication
- Alembic Migrations

### Database

- PostgreSQL

### Tools

- Git
- GitHub
- VS Code
- Postman
- Docker (Planned)

---

## System Architecture

```text
┌──────────────┐
│   Angular    │
│  Frontend    │
└──────┬───────┘
       │ REST API
       ▼
┌──────────────┐
│   FastAPI    │
│   Backend    │
└──────┬───────┘
       │ SQLAlchemy
       ▼
┌──────────────┐
│ PostgreSQL   │
│  Database    │
└──────────────┘
```

---

## Features

### Authentication

- User Registration
- User Login
- Password Hashing
- JWT Authentication
- Protected Routes
- Role-Based Authorization

### User Module

- View Recharge Plans
- Mobile Recharge
- Recharge History
- Profile Management

### Admin Module

- Admin Login
- User Management
- Operator Management
- Recharge Plan Management
- Reports Dashboard

### Recharge Module

- Select Operator
- View Available Plans
- Initiate Recharge
- Store Recharge History
- Transaction Tracking

---

## Database Design

### Users

```text
User
├── id
├── username
├── email
├── password
├── role
└── created_at
```

### Operators

```text
Operator
├── id
├── name
└── description
```

### Plans

```text
RechargePlan
├── id
├── operator_id
├── amount
├── validity
└── data_limit
```

### Recharges

```text
Recharge
├── id
├── user_id
├── plan_id
├── mobile_number
├── amount
├── status
└── recharge_date
```

---

## Entity Relationships

```text
User
 |
 | 1
 |
 | *
Recharge

Recharge
 |
 | *
 |
 | 1
RechargePlan

Operator
 |
 | 1
 |
 | *
RechargePlan
```

---

## API Endpoints

### Authentication

```http
POST /auth/register
POST /auth/login
```

### Operators

```http
GET    /operators
POST   /operators
PUT    /operators/{id}
DELETE /operators/{id}
```

### Recharge Plans

```http
GET    /plans
POST   /plans
PUT    /plans/{id}
DELETE /plans/{id}
```

### Recharges

```http
POST /recharges
GET  /recharges/history
```

---

## Project Structure

```text
Mobile-Recharge-Portal
│
├── frontend
│   ├── src
│   ├── public
│   └── package.json
│
├── backend
│   ├── app
│   │   ├── routers
│   │   ├── models
│   │   ├── schemas
│   │   ├── services
│   │   └── main.py
│   │
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

---

## Setup Instructions

### Clone Repository

```bash
git clone https://github.com/Durgarao-git/mobile-recharge-portal-angular-fastapi-postgresql.git

cd mobile-recharge-portal-angular-fastapi-postgresql
```

---

### Frontend Setup

```bash
cd frontend

npm install

ng serve
```

Frontend URL:

```text
http://localhost:4200
```

---

### Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Run application:

```bash
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

### PostgreSQL Setup

Create database:

```sql
CREATE DATABASE mobile_recharge_db;
```

Configure database connection in:

```text
.env
```

Example:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/mobile_recharge_db
```

---

## Development Roadmap

### Phase 1

- [x] Angular Project Setup
- [x] FastAPI Project Setup
- [x] GitHub Repository Setup
- [ ] PostgreSQL Integration
- [ ] SQLAlchemy Models

### Phase 2

- [ ] User Registration
- [ ] User Login
- [ ] JWT Authentication
- [ ] Route Guards

### Phase 3

- [ ] Recharge Module
- [ ] Recharge History
- [ ] User Dashboard

### Phase 4

- [ ] Admin Dashboard
- [ ] Operator Management
- [ ] Recharge Plan Management
- [ ] Reports

### Phase 5

- [ ] Dockerization
- [ ] CI/CD Pipeline
- [ ] Azure Deployment

---

## Future Enhancements

- Refresh Token Authentication
- Redis Caching
- Payment Gateway Integration
- Notification Service
- Audit Logging
- Dashboard Analytics
- Airflow Workflow Integration
- PySpark Reporting Layer

---

## Author

**Durga Rao**

GitHub:
https://github.com/Durgarao-git

---

## License

This project is developed for learning, portfolio, and educational purposes.