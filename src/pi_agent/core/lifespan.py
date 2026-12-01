
from contextlib import asynccontextmanager

from fastapi import FastAPI

from pi_agent.core.config import get_settings
from pi_agent.infrastructure.database.session import (
    create_database_engine,
    create_session_factory,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()

    engine = create_database_engine(settings.database_url)
    session_factory = create_session_factory(engine)

    app.state.engine = engine
    app.state.session_factory = session_factory

    try:
        yield
    finally:
        await engine.dispose()
