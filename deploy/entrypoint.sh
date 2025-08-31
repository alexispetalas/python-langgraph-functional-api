#!/bin/sh
echo ">> Running app.main:app"

# Export environment variables for Datadog APM
export DD_SERVICE=$C3_APPLICATION_NAME
export DD_VERSION=$C3_VERSION
export DD_ENV=$C3_ENVIRONMENT
export DD_AGENT_HOST=$NODE_IP
export DD_LLMOBS_ENABLED=1 
export DD_LLMOBS_ML_APP=$C3_APPLICATION_NAME

exec ddtrace-run python3 -m uvicorn app.main:app --port 8080 --host 0.0.0.0 --log-config /home/appuser/app/base_uvicorn_log_config.json
