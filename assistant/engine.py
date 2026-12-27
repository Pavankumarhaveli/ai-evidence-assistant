"""Compose review drafts from signed observations. Never consult the scoring key."""
from __future__ import annotations

import math
from .inputs import MODEL, REVISION, LABELS, fingerprint, eligible, units
from .rules import classify

ARMS = ("rules", "model", "assisted")


def verify_trace(cases, trace):
    if (trace.get("model"), trace.get("revision"), trace.get("fingerprint")) != (
        MODEL, REVISION, fingerprint(cases)
    ):
        raise ValueError("Stale model or input fingerprint. Run fresh inference.")
    votes = trace["observations"]
    if not isinstance(votes, dict) or set(votes) != {name for name, _ in units(cases)}:
        raise ValueError("Incomplete or extra model observations")
    for row in votes.values():
        weights = row["weights"]
        if (not isinstance(weights, list) or len(weights) != len(LABELS)
                or not all(type(x) in (int, float) and math.isfinite(x) and 0 <= x <= 1
                           for x in weights)
                or abs(sum(weights) - 1) > 0.00001
                or row["label"] not in LABELS
                or weights[LABELS.index(row["label"])] < max(weights)):
            raise ValueError("Invalid prediction")
    return {name: v["label"] for name, v in votes.items()}


def state(evidence):
    signs = set(evidence.values())
    if not signs:
        return "unknown"
    if signs == {"yes", "no"}:
        return "conflict"
    if len(signs) != 1 or not signs <= {"yes", "no"}:
        raise ValueError("Invalid evidence")
    return next(iter(signs))


def draft(case, votes, disputes=None):
    """An answer describes support for the specific question, never an approval."""
    disputes = disputes or {}
    evidence = {k: v for k, v in votes.items() if v != "unknown"}
    status = "review" if disputes else state(evidence)
    action = {
        "yes": "Verify the supporting evidence before accepting this answer.",
        "no": "Review the counterexample with the owner before acting.",
        "unknown": "Missing proof. " + case["request"],
        "conflict": "Sources disagree. Keep the question open. " + case["request"],
        "review": "Readers disagree on the same source. Inspect the disputed wording. " + case["request"]
    }[status]
    quotes = [{"id": r["id"], "text": r["text"], "answer": evidence.get(r["id"], "disputed")}
              for r in eligible(case) if r["id"] in evidence or r["id"] in disputes]
    return {"state": status, "evidence": evidence, "disputes": disputes, "quotes": quotes,
            "owner": case["owner"], "question": case["question"], "next": action}


def compare(case, predictions=None, omit=None):
    """Omit a known source after verification for an evidence-removal experiment."""
    if omit is not None and omit not in {r["id"] for r in case["records"]}:
        raise ValueError("No such record")
    if omit is not None:
        case = {**case, "records": [r for r in case["records"] if r["id"] != omit]}
    rules, model, mixed, disputes = {}, {}, {}, {}
    for rec in eligible(case):
        rid = rec["id"]
        rule = classify(case["topic"], rec)
        rules[rid] = rule
        if predictions is None:
            continue
        ai = predictions[case["id"] + "/" + rid]
        if ai not in LABELS:
            raise ValueError("Unrecognized label")
        model[rid] = ai
        if rule != "unknown" and ai != "unknown" and rule != ai:
            disputes[rid] = {"rules": rule, "model": ai}
        else:
            mixed[rid] = ai if rule == "unknown" else rule
    result = {"rules": draft(case, rules)}
    if predictions is not None:
        result.update(model=draft(case, model), assisted=draft(case, mixed, disputes))
    return result
