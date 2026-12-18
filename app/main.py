
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.v1.student_routes import router as student_router
from app.api.v1.auth_routes import router as auth_router
from app.api.v1.student_review_routes import router as student_review_router

app = FastAPI(
    title="Student Review System",
    version="1.0.0"
)

# Register API routers
app.include_router(
    auth_router
)

app.include_router(
    student_router,
    prefix="/api/v1"
)

app.include_router(
    student_review_router,
    prefix="/api/v1/reviews"
)

@app.get("/")
def home():
    return {
        "message": "Student Review System API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "UP"
    }


@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "UP",
            "database": "MySQL",
            "connection": "Successful"
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        ) from exc
