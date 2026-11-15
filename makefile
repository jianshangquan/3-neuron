PYTHON ?= python3

YEAR ?= 2020
AREA ?= 150

.PHONY: train predict clean

train:
	$(PYTHON) src/main.py train

predict:
	$(PYTHON) src/main.py predict --year $(YEAR) --area $(AREA)

# Remove generated artifacts (keeps dataset/ and source).
clean:
	rm -rf output
	rm -rf src/__pycache__ notebooks/.ipynb_checkpoints
	find . -name '.DS_Store' -delete
	find . -name '*.pyc' -delete
	find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
