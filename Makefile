.PHONY: verify-all
verify-all:
	python3 -B tools/verify.py
	python3 -B tools/test_verify.py
	node --check docs/site.mjs
	node --test tools/transfer.test.mjs
	git diff --check
	git diff --cached --check
