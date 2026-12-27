"""Evaluation happens after extraction. Treat the case as the unit of success."""
from .engine import ARMS, state
from .inputs import eligible


def validate_key(cases, key):
    if set(key) != {c["id"] for c in cases}:
        raise ValueError("Reference case mismatch")
    for case in cases:
        target = key[case["id"]]
        if not isinstance(target, dict) or not set(target) <= {r["id"] for r in eligible(case)}:
            raise ValueError("Invalid reference record")
        state(target)


def grade(result, reference):
    predicted = result["evidence"]
    expected = state(reference)
    match = {(k, v) for k, v in predicted.items() if reference.get(k) == v}
    exact = result["state"] == expected and predicted == reference and not result["disputes"]
    return {
        "exact": int(exact),
        "state_correct": int(result["state"] == expected),
        "matched": len(match),
        "missed": len(reference) - len(match),
        "unsupported": len(predicted) - len(match),
        "wrong_definite": int(result["state"] in {"yes", "no"} and result["state"] != expected),
        "missed_conflict": int(expected == "conflict" and result["state"] != "conflict"),
        "disputes": len(result["disputes"]),
    }


def evaluate(cases, results, key):
    validate_key(cases, key)
    if set(results) != set(key):
        raise ValueError("Incomplete comparison")
    totals, outcomes = {}, {}
    for name, ref in key.items():
        line = {}
        for arm in ARMS:
            metrics = grade(results[name][arm], ref)
            line[arm] = metrics
            scores = totals.setdefault(arm, {})
            for metric, count in metrics.items():
                scores[metric] = scores.get(metric, 0) + count
        line["outcome"] = {
            (0, 1): "gain", (1, 0): "regression",
            (1, 1): "both exact", (0, 0): "neither exact"
        }[line["rules"]["exact"], line["assisted"]["exact"]]
        outcomes[name] = line
    return {"totals": totals, "by_case": outcomes}
