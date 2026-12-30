.PHONY: verify-all
verify-all:
	python3 -B tools/verify.py
	node --check docs/site.js
	git diff --check
	git diff --cached --check
