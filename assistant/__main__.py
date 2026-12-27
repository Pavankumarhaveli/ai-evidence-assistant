"""Replay a case or withhold one observation without running a model."""
import argparse
import json

from .inputs import read_cases, TRACE
from .engine import compare, verify_trace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", help="Case slug. Omit to list available cases.")
    parser.add_argument("--omit", help="Exclude one record from both readers after validating the snapshot.")
    parser.add_argument("--rules-only", action="store_true", help="Skip the prediction file entirely.")
    args = parser.parse_args()
    cases = read_cases()
    if not args.case:
        for case in cases:
            print(f"{case['id']:<14} {case['title']}")
        return
    case = next((c for c in cases if c["id"] == args.case), None)
    if case is None:
        parser.error("Unknown case. Run without arguments to list case names.")
    votes = None
    if not args.rules_only:
        try:
            votes = verify_trace(cases, json.loads(TRACE.read_text()))
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            parser.error(f"Replay unavailable ({exc}). Use --rules-only or run fresh inference.")
    try:
        views = compare(case, votes, args.omit)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"\n{case['title']}  |  {case['owner']}\n{case['question']}")
    if args.omit:
        print(f"Counterfactual only. Withheld source {args.omit}. No reference scoring.")
    for name, draft in views.items():
        print(f"\n{name.upper()}  |  {draft['state'].upper()}")
        for q in draft["quotes"]:
            print(f"  [{q['id']}] {q['answer']}  {q['text']}")
        print("  " + draft["next"])
    print("\nDraft only. A human must verify the records and authorize any action.")


if __name__ == "__main__":
    main()
