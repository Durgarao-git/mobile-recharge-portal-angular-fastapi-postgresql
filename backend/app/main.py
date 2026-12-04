from fastapi import FastAPI
from sqlalchemy import text

from app.database.database import engine

app=FastAPI()

@app.get("/")
def home():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("Select current_database();"))
            database_name=result.scalar()

        return {
            "status":"success",
            "database":database_name

        }
    except Exception as e:
        return {
            "status": "failed",
            "error": str(e)
        }