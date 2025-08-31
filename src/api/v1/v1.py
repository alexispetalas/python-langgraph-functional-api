from fastapi import APIRouter
from app.api.v1.routers import workflows

router = APIRouter(
    prefix="/v1",
)

router.include_router(workflows)
