
from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.database import Base, engine
from app import models
from app.routes.auth import router as auth_router
from app.routes.category import router as category_router
from app.routes.question import router as question_router
from app.routes.quiz import router as quiz_router
from app.routes.leaderboard import router as leaderboard_router


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Hikmah Islamic Quizzes API",
    description="Backend API for the Hikmah Islamic Quizzes mobile application.",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(category_router)
app.include_router(question_router)
app.include_router(quiz_router)
app.include_router(leaderboard_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Hikmah Islamic Quizzes API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "application": "Hikmah Islamic Quizzes",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "unhealthy",
                "application": "Hikmah Islamic Quizzes",
                "database": "disconnected"
            }
        )


@app.get("/database-status")
def database_status():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        database_name = engine.dialect.name

        return {
            "database": (
                "PostgreSQL"
                if database_name == "postgresql"
                else "SQLite"
                if database_name == "sqlite"
                else database_name
            ),
            "status": "connected",
            "tables_created": True
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "database": engine.dialect.name,
                "status": "disconnected"
            }
        )
