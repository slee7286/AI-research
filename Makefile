.PHONY: status check preflight prompt cycle goal finish
export PYTHONDONTWRITEBYTECODE=1
status:
	@python3 -m research.tools.publication
	@python3 -m research.tools.handoff check

check: status
	@python3 -m unittest discover -s tests

preflight: check
	@python3 -m research.tools.study preflight

prompt goal:
	@python3 -m research.tools.study $@

cycle:
	@python3 -m research.tools.publication
	@python3 -m research.tools.study cycle

finish:
	@python3 -m research.tools.handoff finish
	@$(MAKE) --no-print-directory check
