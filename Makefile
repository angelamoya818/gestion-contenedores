.PHONY: install check

install:
	uv sync --locked --no-install-project

check:
	.venv/bin/python -m py_compile gestion_contenedores/*.py
