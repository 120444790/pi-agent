
from fastapi import APIRouter, Request
from sqlalchemy import text

router = APIRouter(tags=["health"])


@router.get("/health/live")
async def liveness():
    return {"status": "alive"}


@router.get("/health/ready")
async def readiness(request: Request):
    engine = request.app.state.engine

    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))

    return {
        "status": "ready",
        "database": "connected",
    }
