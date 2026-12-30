"""Run the experiment lifecycle in a disposable research tree, never the lab."""

import hashlib
import json
from unittest.mock import patch

from research.tools import handoff
from research.tools.models import Record

from tests.handoff_fixture import HandoffFixture


class Validation(HandoffFixture):
    def test_router_covers_eight_actions_and_any_role_can_win(self) -> None:
        from research.tools import next_search

        decision = self.search.return_value | {"routing_version": 1}
        choices = self.proposal["ranked"]
        for verb in ("Benchmark", "Bound", "Diagnose", "Instrument", "Review", "Derive", "Reproduce", "Test"):
            choices.append(choices.pop(0))
            choices[0]["title"] = verb + " a new issue " + verb
            with self.subTest(verb=verb):
                self.assertIn(verb.lower(), next_search.PROMPT.lower())
                self.assertEqual(handoff.validate_decision(decision), "trace-state")

    def test_legacy_rankings_are_readable_but_cannot_be_published_anew(self) -> None:
        for candidate in self.proposal["ranked"]:
            candidate["why"] = "Legacy rationale."
        self.assertEqual(handoff.validate_decision(self.search.return_value), "trace-state")
        with self.assertRaisesRegex(ValueError, "role"):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.plan.read_bytes(), self.original)
        self.assertFalse((self.lab / ".handoff-pending.json").exists())

    def test_rankings_need_distinct_roles_questions_and_outcomes(self) -> None:
        choices = self.proposal["ranked"]
        for change in (
            {"why": "Advance: Is this useful? Fast check."},
            {"why": "Unblock: Is the  SOURCE wrong? Different title, same question."},
            {"why": "Unblock: Just try this."},
            {"title": "Explore the first divergence"},
            {"title": "Test the input"},
        ):
            proposal = self.proposal | {"ranked": [choices[0] | change, *choices[1:]]}
            with self.subTest(change=change), self.assertRaises(ValueError):
                handoff.validate_decision(dict(self.search.return_value, proposal=proposal, routing_version=1))
        self.proposal["fail"] = self.proposal["pass"].upper()
        with self.assertRaisesRegex(ValueError, "outcomes"):
            handoff.complete(self.result, lab=self.lab, search=self.search)

    def test_duplicate_grade_keys_block_cycle_and_closeout_before_search(self) -> None:
        from research.tools import study

        self.legacy_lab()
        grade = dict(self.result, stalled_turns={"rates": 0}, next_papers={"rates": "Try again?"})
        raw = json.dumps(grade).replace('"rates": 0', '"rates": 6, "rates": 0')
        self.receipt.write_text(raw)
        with patch.object(handoff, "ROOT", self.lab.parent):
            with self.subTest("cycle"), self.assertRaisesRegex(ValueError, "duplicate"):
                study.cycle(self.lab)
            with self.subTest("complete"), self.assertRaisesRegex(ValueError, "duplicate"):
                handoff.complete(lab=self.lab, search=self.search)
        with self.subTest("advance"), self.assertRaisesRegex(ValueError, "duplicate"):
            handoff.complete(grade, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse((self.lab.parent / "build/dispatch").exists())
        self.assertEqual(self.receipt.read_text(), raw)
        self.assertEqual(self.plan.read_bytes(), self.original)

    def test_only_an_explicit_grade_for_this_plan_can_advance(self) -> None:
        for changes in [
            {"verdict": "running"},
            {"verdict": "interrupted"},
            {"plan_sha256": "0" * 64},
            {"finding": ""},
        ]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                handoff.complete(
                    self.result | changes, lab=self.lab, search=self.search
                )
            self.assertFalse(self.receipt.exists())
            self.assertEqual(self.original, self.plan.read_bytes())
        self.search.assert_not_called()

    def test_unsafe_or_missing_study_is_not_a_filename(self) -> None:
        for slug in ("../outside", "A", "", "a -->\n<!-- study: b"):
            self.plan.write_text(f"<!-- study: {slug} -->\n")
            with self.subTest(slug=slug), self.assertRaises(ValueError):
                handoff.check(self.lab)

    def test_no_plan_without_a_real_search_and_a_bounded_new_choice(self) -> None:
        (self.studies / "old-result.json").write_text("{}")
        for change in (
            {"study": "control"},
            {"study": "old"},
            {"study": "../outside"},
            {"lead": "https://example.org/invented"},
            {"ranked": self.proposal["ranked"][:2]},
            {"ranked": self.proposal["ranked"][:1] * 3},
            {"budget": ""},
            {"budget": 31},
            {"budget": True},
            {"stop": "missing\n<!-- study: injected -->"},
        ):
            self.search.return_value["proposal"] = self.proposal | change
            with (
                self.subTest(change=change),
                self.assertRaises(ValueError),
            ):
                handoff.complete(self.result, lab=self.lab, search=self.search)
            self.search.assert_called_once()
            self.search.reset_mock()
            self.assertEqual(self.original, self.plan.read_bytes())
            self.assertFalse((self.archive / "control").exists())

    def test_worker_requires_observed_hits_not_just_a_model_claim(self) -> None:
        from research.tools import next_search

        search: Record = {"type": "tool_use", "name": "web_search", "tool_call_id": "q"}
        search["input"] = {"query": "encoder state drift", "limit": 2}
        body = {"success": True, "data": {"web": [{"url": self.proposal["lead"]}]}}
        response = dict(search, type="tool_result", output=json.dumps(body))
        start = {"type": "system", "subtype": "init", "model": next_search.MODEL}
        end = {"type": "result", "exit_code": 0, "text": json.dumps(self.proposal)}
        second = dict(search, tool_call_id="r", input={"query": "decoder initialization", "limit": 2})
        reply = dict(response, tool_call_id="r")
        parsed = next_search.parse([start, search, second, response, reply, end])
        self.assertEqual(parsed["queries"], self.search.return_value["queries"])
        self.assertEqual(parsed["proposal"], self.proposal)
        cases: tuple[list[Record], ...] = (
            [start, end],
            [start, search, response, end],
            [start, search, response, dict(search, tool_call_id="r"), reply, end],
            [start, search, response, dict(second, input={"query": "decoder", "limit": 3}), reply, end],
            [start, search, response, second, reply, search, response, end],
            [start, search, dict(response, is_error=True), end],
            [start, search, dict(response, tool_call_id="wrong"), end],
            [start, search, dict(response, output="{}"), end],
            [start, search, response, dict(end, exit_code=1)],
        )
        for events in cases:
            with self.subTest(events=events), self.assertRaises(ValueError):
                next_search.parse(events)

    def test_legacy_grader_uses_search_and_the_prior_decisions(self) -> None:
        handoff.complete(self.result, lab=self.lab, search=self.search)
        first = self.plan.read_bytes()
        self.search.return_value["proposal"] = self.proposal | {"study": "check-order"}
        handoff.complete(dict(self.result, verdict="blocked", plan_sha256=hashlib.sha256(first).hexdigest()),
                         lab=self.lab, search=self.search)
        self.assertEqual(self.search.call_count, 2)
        self.assertIn("control: reject", self.search.call_args.args[0])
        self.assertEqual((self.archive / "trace-state/next.md").read_bytes(), first)
        self.assertEqual((self.archive / "control/next.md").read_bytes(), self.original)
        self.assertEqual(handoff.check(self.lab), "check-order")

    def test_planner_cannot_raise_the_lab_budget(self) -> None:
        self.proposal["budget"] = "32 GiB, three hours"
        with self.assertRaisesRegex(ValueError, "budget"):
            handoff.complete(self.result, lab=self.lab, search=self.search)
        self.assertEqual(self.original, self.plan.read_bytes())
        self.assertFalse((self.archive / "control").exists())

    def test_router_checks_evidence_and_missing_fact_before_spending(self) -> None:
        (self.lab / "README.md").write_text(self.decision_context())
        for extra in ({}, {"evidence_level": "probably"},
                      {"evidence_level": "none", "verdict": "blocked"},
                      {"evidence_level": "none", "verdict": "blocked", "blocked_on": "trace"},
                      {"evidence_level": "none", "blocked_on": "bad key", "reopen": "trace"}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                handoff.complete(self.result | extra, lab=self.lab, search=self.search)
        self.search.assert_not_called()
        self.assertFalse(self.receipt.exists())

    def test_bad_nested_records_fail_as_schema_errors(self) -> None:
        change: Record
        for change in ({'proposal': []}, {'proposal': {}}, {'queries': [1, 2]},
                       {'proposal': dict(self.proposal, ranked=[None] * 3)},
                       {'queries': [{'query': 'one', 'urls': [self.proposal['lead']], 'extra': 1}]},
                       {'routing_version': True}, {'routing_version': 3}):
            with self.subTest(keys=list(change)), self.assertRaises(ValueError):
                handoff.validate_decision(self.search.return_value | change)
        four: Record | None
        for four in (None, {}, {'arms': [], 'evidence': {}}):
            with self.subTest(four=four), self.assertRaises(ValueError):
                handoff.validate_result(dict(self.result, four=four), self.original)

    def test_ambiguous_tool_response_is_not_a_verified_search(self) -> None:
        from research.tools import next_search
        events = self.planner_events(self.proposal)
        output = events[2]['output']
        events[2]['output'] = '{"success":false,' + output[1:]
        with self.assertRaisesRegex(ValueError, 'unverified'):
            next_search.parse(events)
