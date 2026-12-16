PYTHON ?= python

.PHONY: evidence

evidence:
	$(PYTHON) scripts/update_portfolio_evidence.py
