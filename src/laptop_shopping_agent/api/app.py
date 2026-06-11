from fastapi import FastAPI

from laptop_shopping_agent.api.routes.health import router as health_router
from laptop_shopping_agent.config import get_settings

settings = get_settings()

app = FastAPI(title=settings.app_name, debug=settings.debug)
app.include_router(health_router)

