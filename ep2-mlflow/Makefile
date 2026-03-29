# Makefile for Python Project

# .PHONY: all clean

PYTHON := python3
UV := uv
# PIP := pip
# REQ_FILE := requirements.txt
SRC := src
PROJECT_NAME := mlflow
# TESTS := tests
MAIN := main.py
MLFLOW_CLI := mlflow

# all: setup test run

# setup: $(REQ_FILE)
#     @echo "Setting up the Python environment..."
#     $(PIP) install -r $(REQ_FILE)

# test: setup $(TESTS)/*.py
#     @echo "Running tests..."
#     $(PYTHON) -m pytest $(TESTS)

# run: setup $(SRC)/$(MAIN)
#     @echo "Launching the magical Python application..."
#     $(PYTHON) $(SRC)/$(MAIN)

# clean:
#     @echo "Cleaning up..."
#     rm -rf __pycache__ *.pyc

run:
	$(UV) run $(SRC)/$(PROJECT_NAME)/$(MAIN)
# 	$(PYTHON) $(SRC)/$(PROJECT_NAME)/$(MAIN)

mrun:
	$(MLFLOW_CLI) run . -b kubernetes
# 	$(MLFLOW_CLI) run . -b kubernetes --no-conda
# 	mlflow run [your/where/MLproject Folder] --no-conda # if you don't want use conda env