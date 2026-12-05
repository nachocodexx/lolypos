.PHONY: teotl-next teotl-prompt
teotl-next:
	python3 scripts/spec_next.py

teotl-prompt:
	@python3 scripts/spec_next.py --prompt