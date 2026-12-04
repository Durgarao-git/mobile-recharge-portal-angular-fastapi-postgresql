---

# PostgreSQL Setup

## Objective

Install PostgreSQL and create the database required for the Mobile Recharge Portal backend.

---

## Database Name

```sql
mobile_recharge_db
```

---

## Create Database

Connected to PostgreSQL and executed:

```sql
CREATE DATABASE mobile_recharge_db;
```

---

## Verify Database

Executed:

```sql
SELECT datname
FROM pg_database;
```

Verified:

```text
mobile_recharge_db
```

exists in PostgreSQL.

---

## Why PostgreSQL?

Selected PostgreSQL because:

- Open source relational database
- Widely used in production applications
- Excellent SQL support
- Supports complex relationships
- Works seamlessly with SQLAlchemy
- Popular choice for FastAPI applications

---

## Project Database Architecture

```text
Angular Frontend
        |
        |
        v
FastAPI Backend
        |
        |
 SQLAlchemy ORM
        |
        |
        v
PostgreSQL Database
```

---

## Planned Database Tables

### Users

```text
id
username
email
password_hash
phone_number
role
is_active
created_at
```

---

### Operators

```text
id
name
description
```

Examples:

```text
Jio
Airtel
Vi
BSNL
```

---

### Recharge Plans

```text
id
operator_id
amount
validity_days
data_limit
```

---

### Recharges

```text
id
user_id
plan_id
mobile_number
status
recharge_date
```

---

### Transactions

```text
id
recharge_id
amount
payment_mode
status
transaction_date
```

---

## Planned Relationships

### User -> Recharge

```text
User 1 ----- * Recharge
```

One user can perform multiple recharges.

---

### Operator -> Recharge Plans

```text
Operator 1 ----- * RechargePlan
```

One operator can have multiple recharge plans.

---

### Recharge Plan -> Recharge

```text
RechargePlan 1 ----- * Recharge
```

One recharge plan can be used in many recharges.

---

### Recharge -> Transaction

```text
Recharge 1 ----- 1 Transaction
```

Each recharge creates a single transaction record.

---

## Lessons Learned

### What is PostgreSQL?

PostgreSQL is an open-source relational database management system used to store and retrieve application data.

### What is SQLAlchemy?

SQLAlchemy is the ORM layer that allows Python classes to interact with PostgreSQL tables without writing SQL for every operation.

### Why Create Database First?

Creating the database first helps establish the foundation before implementing:

- SQLAlchemy Models
- Database Relationships
- API Development
- Authentication


# FastAPI ↔ PostgreSQL Connection

## Objective

Connect FastAPI application to PostgreSQL database using SQLAlchemy.

## Files Created

backend/.env

backend/app/database/database.py

backend/app/core/config.py

backend/app/main.py

## Database Configuration

```env
DATABASE_URL=postgresql+psycopg2://postgres:******@localhost:5432/mobile_recharge_d**```

## SQLAlchemy Components Lea**ed

### Engine

Responsible for c**necting to PostgreSQL.

```python**ngine = create_engine(DATABASE_UR**
```

---

### SessionLocal

Resp**sible for creating database sessi**s.

```python
SessionLocal = sess**nmaker(...)
```

---

### Base

P**ent class for ORM models.

```pyt**n
Base = declarative_base()
```

**-

### get_db()

Provides databas**session for APIs.

```python
def **t_db():
```

---

## Test Query

**ecuted:

```sql
SELECT current_da**base();
```

Response:

```json
{** "status":"success",
  "database"**mobile_recharge_db"
}
```

## Lea**ing

FastAPI
↓
SQLAlchemy Engine
**Database Session
↓
PostgreSQL
