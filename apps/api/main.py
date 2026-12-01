
from fastapi import FastAPI

from pi_agent.core.config import get_settings
from pi_agent.core.lifespan import lifespan
from pi_agent.api.routes.health import router as health_router


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        lifespan=lifespan,
    )

    app.include_router(health_router)

    return app


app = create_app()
