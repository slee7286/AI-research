.PHONY: status check preflight prompt cycle goal plan finish proofs parallel parallel-run parallel-status parallel-review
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

parallel:
	@python3 -m research.tools.parallel preview

parallel-run parallel-status parallel-review:
	@python3 -m research.tools.parallel $(@:parallel-%=%)

TEAM_ACTIONS := prompt cycle auto run review preview grade finish verify
TEAM := team-roster $(addprefix team-,$(TEAM_ACTIONS))
LEGACY := $(addprefix four-,$(TEAM_ACTIONS))
.PHONY: $(TEAM) $(LEGACY)
$(TEAM):
	@python3 -m research.tools.team $(@:team-%=%)

# Old recovery instructions must never silently dispatch an expanded roster.
$(LEGACY):
	@python3 -m research.tools.team --legacy $(@:four-%=%)

plan:
	@python3 -m research.tools.handoff plan

finish:
	@python3 -m research.tools.handoff finish
	@$(MAKE) --no-print-directory check

.PHONY: typecheck
MYPY ?= .venv/bin/mypy
typecheck:
	@command -v $(MYPY) >/dev/null || { printf '%s\n' 'Install mypy in .venv (see research/architecture.md)'; exit 1; }
	@$(MYPY) --config-file mypy.ini

.PHONY: test test-fast benchmark quality
test test-fast benchmark:
	@python3 -m research.tools.development $@

quality: typecheck check
