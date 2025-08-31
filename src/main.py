from fastapi import FastAPI
from prometheusrock import PrometheusMiddleware, metrics_route

from app.api.handlers.health.health import healthz, readyz
from app.api.v1.v1 import router as v1_router
from app.internal.logger.logger import get_logger

logger = get_logger(__name__)

APP_NAME = "{{.ApplicationName}}"

logger.info("Starting %s API", APP_NAME)

app = FastAPI(
    title="{{.ApplicationName}}",
    description="API for {{.ApplicationName}}",
    version="0.1.0",
)

app.add_middleware(
    PrometheusMiddleware,
    app_name=APP_NAME,
    skip_paths=["/metrics", "/healthz", "/readyz"],
    remove_labels=["headers"],
)

app.include_router(v1_router)

app.get("/healthz", tags=["health"])(healthz)
app.get("/readyz", tags=["health"])(readyz)
app.add_route("/metrics", metrics_route)

