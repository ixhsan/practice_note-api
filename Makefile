format:
	uv run isort .
	
dev:
	PYTHONPATH=. uv run uvicorn app.main:app --reload