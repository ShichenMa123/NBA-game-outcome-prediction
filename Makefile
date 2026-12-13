PYTHON ?= python

.PHONY: all install process train test

all: train

install:
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m ipykernel install --user --name nba-predict --display-name "NBA Prediction"

process: install
	$(PYTHON) -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=nba-predict --ExecutePreprocessor.timeout=-1 data_processing.ipynb

train: process
	$(PYTHON) -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=nba-predict --ExecutePreprocessor.timeout=-1 Model.ipynb

test: install
	$(PYTHON) -m pytest tests/ -v