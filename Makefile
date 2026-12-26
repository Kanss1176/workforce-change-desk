.PHONY: setup test
setup:
	python -m venv .venv
	.venv/bin/pip install -r requirements.txt
test:
	.venv/bin/python -m pytest -q
