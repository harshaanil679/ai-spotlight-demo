.PHONY: install run dev test

install:
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

run:
	.venv/bin/uvicorn backend.app.main:app --port 8000

dev:
	.venv/bin/uvicorn backend.app.main:app --port 8000 --reload

test:
	.venv/bin/pytest backend/tests -v
