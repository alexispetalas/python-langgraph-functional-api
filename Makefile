include Makefile.cicd

################################################################################
## Variables
################################################################################
APPLICATION_NAME ?= {{.ApplicationName}}
COBERTURA_FILE ?= cobertura.xml
################################################################################
.PHONY: init
init:
	uv sync --all-extras

.PHONY: run
run:
	uv run python -m uvicorn app.main:app --app-dir ./src

.PHONY: test
test:
	uv run pytest ${ARGS}

.PHONY: coverage-test
coverage-test:
	uv run pytest --cov=src --cov-report=xml:${COBERTURA_FILE}

.PHONY: integration-test
integration-test:
	./test/docker/run-preintegration.sh
	uv run pytest -m integration
	./test/docker/run-postintegration.sh

# Building binary and moving it to target directory
.PHONY: run_local
run_local:
	-docker rmi $(APPLICATION_NAME)
	docker-compose build
	docker-compose up -d
	@echo "Waiting for services to start..."
	sleep 15
	@echo "Setting up Ollama models..."
	./scripts/setup-ollama.sh

# Kill and remove all internal docker containers running app locally
.PHONY: tear_down_containers
tear_down_containers:
	echo "Killing docker containers"
	docker-compose kill || echo "No containers to kill"
	echo "Removing docker containers"
	docker-compose rm -f || echo "No containers to remove"
