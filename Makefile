.PHONY: setup test security all
PY ?= python3
VENV := .venv

setup:
	$(PY) -m venv $(VENV)
	$(VENV)/bin/pip install -q -r requirements-dev.txt

test: setup
	$(VENV)/bin/python -m pytest -q

security:
	scripts/check_authors.sh
	gitleaks detect --source . --log-opts="--all" --redact --config .gitleaks.toml

all: test security
