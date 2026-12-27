"""Human review of divergent readings. This path never consults the reference key."""
import argparse
import json
from pathlib import Path

from .engine import compare, draft, verify_trace
from .inputs import LABELS, TRACE, eligible, read_cases


def differences(case, labels):
    views = compare(case, labels)
    delta = []
    for row in eligible(case):
        rid = row["id"]
        rules, ai = (views[side]["evidence"].get(rid, "unknown") for side in ("rules", "model"))
        if rules != ai:
            kind = "new lead" if rules == "unknown" else (
                "model abstained" if ai == "unknown" else "opposite readings")
            delta.append({"id": rid, "text": row["text"], "rules": rules, "model": ai, "kind": kind})
    return delta


def reviewed(case, labels, decisions):
    """Keep all reader differences open until a person explicitly evaluates each one."""
    issues = {d["id"]: d for d in differences(case, labels)}
    if set(decisions) - set(issues) or any(x not in LABELS for x in decisions.values()):
        raise ValueError("Decide only listed records with yes, no or unknown")
    pending = {k: d for k, d in issues.items() if k not in decisions}
    votes = dict(compare(case, labels)["rules"]["evidence"])
    for rid in issues:
        votes.pop(rid, None)
    votes.update(decisions)
    result = draft(case, votes, pending)
    if pending:
        result["next"] = "Read the marked sources and resolve each difference before using the draft."
    result["decisions"] = decisions
    result["scope"] = "Unscored human review. No external action or approval."
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", help="Show one draft, or omit to list every difference")
    parser.add_argument("--trace", type=Path, default=TRACE)
    parser.add_argument("--decide", action="append", default=[], metavar="ID=LABEL",
                        help="Record your reading for this invocation only. May be repeated.")
    opts = parser.parse_args()
    cases = read_cases()
    labels = verify_trace(cases, json.loads(opts.trace.read_text()))
    if not opts.case:
        if opts.decide:
            parser.error("Specify a case when reviewing records")
        for case in cases:
            for r in differences(case, labels):
                print(f"{case['id']}/{r['id']}  {r['kind']}  rules={r['rules']}  model={r['model']}")
                print(f"  {case['question']}\n  {r['text']}")
        return
    case = next((c for c in cases if c["id"] == opts.case), None)
    if case is None:
        parser.error("Unknown case")
    decisions = {}
    for choice in opts.decide:
        key, sep, label = choice.partition("=")
        if not sep or key in decisions:
            parser.error("Provide a single decision per record")
        decisions[key] = label
    try:
        result = reviewed(case, labels, decisions)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
