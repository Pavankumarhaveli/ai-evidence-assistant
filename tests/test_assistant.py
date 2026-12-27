import copy
import json
import unittest

from assistant.inputs import (MODEL, REVISION, fingerprint, read_cases,
                              units, eligible, validate)
from assistant.rules import classify
from assistant.engine import compare, state, verify_trace
from assistant.score import evaluate, grade, validate_key
from assistant.report import KEY, build

CASES = read_cases()
CASES_BY_ID = {c["id"]: c for c in CASES}
KEYS = json.loads(KEY.read_text())


def stub():
    """A test double that abstains everywhere. Never used for benchmark results."""
    return {"model": MODEL, "revision": REVISION, "fingerprint": fingerprint(CASES),
            "observations": {n: {"label": "unknown", "weights": [0, 0, 1]}
                             for n, _ in units(CASES)}}


class Boundaries(unittest.TestCase):
    def test_duplicates(self):
        altered = copy.deepcopy(CASES)
        altered[0]["records"][1]["id"] = "A"
        with self.assertRaises(ValueError):
            validate(altered)
        with self.assertRaises(ValueError):
            validate(CASES + CASES[:1])

    def test_key_separation(self):
        for _, bundle in units(CASES):
            self.assertEqual(set(bundle), {"question", "source_type", "topic", "text"})
        with self.assertRaises(ValueError):
            validate([{**CASES[0], "key": {}}])

    def test_scope_and_context(self):
        for case in CASES:
            for record in eligible(case):
                self.assertEqual(record["scope"], "target")
                self.assertIn(record["source"], ("check", "attestation"))
        self.assertNotIn("identity/D", dict(units(CASES)))

    def test_bad_reference(self):
        with self.assertRaises(ValueError):
            validate_key(CASES, {**KEYS, "identity": {"D": "yes"}})
        with self.assertRaises(ValueError):
            validate_key(CASES, {})

    def test_stale_content(self):
        altered = copy.deepcopy(CASES)
        altered[0]["records"][2]["text"] += " Amended."
        with self.assertRaises(ValueError):
            verify_trace(altered, stub())

    def test_bad_provenance(self):
        for field in ("model", "revision", "fingerprint"):
            with self.assertRaises(ValueError):
                verify_trace(CASES, {**stub(), field: "wrong"})

    def test_missing_and_extra_votes(self):
        trace = stub()
        trace["observations"].popitem()
        with self.assertRaises(ValueError):
            verify_trace(CASES, trace)
        trace = stub()
        trace["observations"]["ghost/A"] = {}
        with self.assertRaises(ValueError):
            verify_trace(CASES, trace)

    def test_invalid_weight_or_label(self):
        for row in ({"label": "yes", "weights": [0, 0, 1]},
                    {"label": "unknown", "weights": [0, 0, float("nan")]},
                    {"label": "grant", "weights": [0, 0, 1]}):
            trace = stub()
            trace["observations"]["trade/A"] = row
            with self.assertRaises(ValueError):
                verify_trace(CASES, trace)


class Handover(unittest.TestCase):
    def test_conflicting_sources(self):
        result = compare(CASES_BY_ID["trade"])["rules"]
        self.assertEqual(result["state"], "conflict")
        self.assertEqual(result["evidence"], {"A": "yes", "E": "no"})

    def test_no_evidence(self):
        case = CASES_BY_ID["identity"]
        result = compare(case)["rules"]
        self.assertEqual(result["state"], "unknown")
        self.assertIn(case["request"], result["next"])
        self.assertEqual(result["quotes"], [])

    def test_disagreement_on_one_record(self):
        votes = verify_trace(CASES, stub())
        votes["trade/A"] = "no"
        draft = compare(CASES_BY_ID["trade"], votes)["assisted"]
        self.assertEqual(draft["state"], "review")
        self.assertEqual(draft["disputes"]["A"], {"rules": "yes", "model": "no"})

    def test_abstention_preserves_rules(self):
        votes = verify_trace(CASES, stub())
        for case in CASES:
            outputs = compare(case, votes)
            self.assertEqual(outputs["rules"], outputs["assisted"])

    def test_extraction_copies_quote(self):
        votes = verify_trace(CASES, stub())
        votes["custody/C"] = "yes"
        case = CASES_BY_ID["custody"]
        draft = compare(case, votes)["assisted"]
        self.assertEqual(draft["quotes"][0]["text"], case["records"][2]["text"])
        self.assertEqual(draft["state"], "yes")

    def test_removal_and_recovery(self):
        case = CASES_BY_ID["lending"]
        self.assertEqual(compare(case, omit="B")["rules"]["state"], "unknown")
        self.assertEqual(compare(case)["rules"]["state"], "no")
        self.assertEqual(compare(case, omit="E"), compare(case))
        with self.assertRaises(ValueError):
            compare(case, omit="Z")

    def test_planned_change(self):
        self.assertEqual(classify("patch", {"text": "Patch installed on all hosts is the proposed goal."}), "unknown")

    def test_absence_of_model_is_explicit(self):
        self.assertEqual(set(compare(CASES[0])), {"rules"})


class Scoring(unittest.TestCase):
    def test_answer_without_right_evidence_fails(self):
        fake = {"state": "yes", "evidence": {"A": "yes"}, "disputes": {}}
        gradebook = grade(fake, {"B": "yes"})
        self.assertEqual(gradebook["exact"], 0)
        self.assertEqual((gradebook["missed"], gradebook["unsupported"]), (1, 1))

    def test_unsupported_definite(self):
        row = {"state": "no", "evidence": {"A": "no"}, "disputes": {}}
        ref = {"A": "yes", "B": "no"}
        metrics = grade(row, ref)
        self.assertEqual((metrics["wrong_definite"], metrics["missed_conflict"]), (1, 1))
        self.assertEqual(metrics["matched"], 0)

    def test_every_case_counted(self):
        _, data = build(CASES, stub(), KEYS)
        self.assertEqual(len(data["scores"]["by_case"]), len(CASES))
        self.assertEqual(data["scores"]["totals"]["rules"], data["scores"]["totals"]["assisted"])
        with self.assertRaises(ValueError):
            evaluate(CASES, {}, KEYS)

    def test_key_cannot_change_drafts(self):
        _, first = build(CASES, stub(), KEYS)
        _, second = build(CASES, stub(), {k: {} for k in KEYS})
        self.assertEqual(first["drafts"], second["drafts"])
        self.assertNotEqual(first["scores"], second["scores"])

    def test_html_contains_counterfactuals(self):
        from assistant.view import page
        trace = stub()
        _, data = build(CASES, trace, KEYS)
        rendered = page(CASES, trace, data["scores"])
        payload = json.loads(rendered.split('type="application/json">')[1].split("</script>")[0])
        self.assertEqual(len(payload["cases"]), len(CASES))
        for item in payload["cases"]:
            self.assertEqual(set(item["views"]), set("ABCDE") | {"all"})
            for withheld, panels in item["views"].items():
                if withheld != "all":
                    self.assertNotIn(f"<b>{withheld} ·", panels["assisted"])

    def test_evidence_escaped_in_view(self):
        from assistant.view import page
        trace = stub()
        cases = copy.deepcopy(CASES)
        cases[0]["records"][2]["text"] += " </script><script>alert(123)</script>"
        trace["fingerprint"] = fingerprint(cases)
        _, data = build(cases, trace, KEYS)
        self.assertNotIn("<script>alert(123)", page(cases, trace, data["scores"]))


class Review(unittest.TestCase):
    def test_no_silent_acceptance(self):
        from assistant.review import differences, reviewed
        case = CASES_BY_ID["clearing"]
        votes = verify_trace(CASES, stub())
        votes["clearing/B"] = "yes"
        votes["clearing/D"] = "no"
        self.assertEqual([d["id"] for d in differences(case, votes)], ["D"])
        self.assertEqual(reviewed(case, votes, {})["state"], "review")
        self.assertEqual(reviewed(case, votes, {"D": "no"})["state"], "conflict")
        self.assertEqual(reviewed(case, votes, {"D": "unknown"})["state"], "yes")
        self.assertEqual(reviewed(case, votes, {})["state"], "review")

    def test_cannot_add_off_scope_claim(self):
        from assistant.review import reviewed
        with self.assertRaises(ValueError):
            reviewed(CASES_BY_ID["identity"], verify_trace(CASES, stub()), {"D": "yes"})

    def test_disputed_negation(self):
        from assistant.review import reviewed
        case = CASES_BY_ID["trade"]
        votes = verify_trace(CASES, stub())
        votes.update({"trade/E": "yes", "trade/A": "yes"})
        result = reviewed(case, votes, {"E": "no"})
        self.assertEqual(result["state"], "conflict")
        self.assertEqual(len(result["quotes"]), 2)

    def test_snapshot_and_report(self):
        from assistant.inputs import TRACE
        trace = json.loads(TRACE.read_text())
        report, data = build(CASES, trace, KEYS)
        self.assertEqual(report, (TRACE.parent / "comparison.md").read_text())
        self.assertEqual(len(data["drafts"]), len(CASES))
