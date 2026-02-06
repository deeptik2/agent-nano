.PHONY: deps
deps:
	@pipenv install --dev

.PHONY: ollama-up
ollama-up:
	docker-compose up -d

.PHONY: ollama-down
ollama-down:
	docker-compose down