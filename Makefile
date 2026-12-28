.PHONY: status check preflight prompt cycle goal plan finish proofs
export PYTHONDONTWRITEBYTECODE=1
status:
	@python3 -m research.tools.publication
	@python3 -m research.tools.handoff check

check: status
	@python3 -m research.tools.formal index
	@python3 -m unittest discover -s tests

proofs:
	@lake env python3 -m research.tools.formal replay

preflight: check
	@python3 -m research.tools.study preflight

prompt goal:
	@python3 -m research.tools.study $@

cycle:
	@python3 -m research.tools.publication
	@python3 -m research.tools.study cycle

plan:
	@python3 -m research.tools.handoff plan

finish:
	@python3 -m research.tools.handoff finish
	@$(MAKE) --no-print-directory check
