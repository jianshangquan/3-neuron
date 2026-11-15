PYTHON ?= python3

YEAR ?= 2020
AREA ?= 150

.PHONY: train predict

train:
	$(PYTHON) src/main.py train

predict:
	$(PYTHON) src/main.py predict --year $(YEAR) --area $(AREA)
