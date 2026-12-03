.PHONY: help lint test eval-busqueda eval-agente eval-baseline verificar-claves up down logs bot

PYTHON ?= python

help: ## Muestra los comandos disponibles
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'

lint: ## Corre ruff sobre todo el repositorio (sin red)
	$(PYTHON) -m ruff check .

test: ## Corre la suite de tests unitarios e integración (sin red ni .env)
	$(PYTHON) -m pytest -q

eval-busqueda: ## Evalúa el buscador tolerante sin LLM (129 consultas, US$ 0)
	$(PYTHON) -m internal.evaluar_busqueda --fallas

eval-baseline: ## Corre el baseline determinístico sin LLM sobre pedidos (US$ 0)
	$(PYTHON) -m internal.evaluar_baseline --modo deterministico --set pedidos

eval-agente: ## Evalúa el agente con el LLM real sobre pedidos (usa tu clave en .env)
	$(PYTHON) -m internal.evaluar_agente --set pedidos --repeticiones 3 --max-llamadas 600 --precio 0.10,0.50 --salida data/evaluacion/pedidos.json

verificar-claves: ## Verifica Telegram, LLM y planillas sin mostrar secretos
	docker compose run --rm api python -m internal.verificar_claves

up: ## Levanta API + dashboard, bot de Telegram y MLflow con Docker Compose
	docker compose --profile bot --profile mlflow up -d --build

down: ## Detiene los contenedores de Docker Compose
	docker compose --profile bot --profile mlflow down

logs: ## Muestra los logs del bot de Telegram en Docker
	docker compose logs -f bot

bot: ## Corre el bot de Telegram en Python local (sin Docker)
	$(PYTHON) -m internal.telegram_polling
