"""Create reproducible Markdown and JSON comparisons from an actual model run."""
import argparse
from collections import Counter
import html
import json
import os
from pathlib import Path

from .inputs import ROOT, TRACE, read_cases, eligible
from .engine import ARMS, compare, state, verify_trace
from .score import evaluate
from .view import page

KEY = ROOT / "evaluation" / "key.json"
REPO = "https://github.com/Pavankumarhaveli/ai-evidence-assistant"


def cell(text):
    return html.escape(text, quote=False).replace("|", "&#124;").replace("\n", " ")


def short(draft):
    tags = [f"{k} {v}" for k, v in sorted(draft["evidence"].items())]
    tags.extend(f"{k} disputed" for k in draft["disputes"])
    suffix = " · " + ", ".join(tags) if tags else ""
    return "**" + draft["state"].capitalize() + "**" + suffix


def table(cases, results, scores, trace, key):
    by_case = scores["by_case"]
    counts = Counter(r["outcome"] for r in by_case.values())
    size = len(cases)
    n_proofs = sum(map(len, key.values()))
    n_conflicts = sum(state(v) == "conflict" for v in key.values())
    intro = [
        "# Banking evidence comparison", "",
        f"{size} fictional cases · {sum(len(c['records']) for c in cases)} records · "
        f"{len(trace['observations'])} eligible observations · {n_proofs} reference citations", "",
        f"An exact result requires the correct answer and every supporting or contradicting "
        f"source with the right interpretation. Extra claims fail the case.", "",
        "| Reader | Exact handovers | Correct answers | Matched citations | Missed | Unsupported | Wrong definite answers | Missed conflicts |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    ]
    for arm, label in zip(ARMS, ["Rules", "Model alone", "Rules + AI"]):
        m = scores["totals"][arm]
        intro.append(f"| {label} | {m['exact']}/{size} | {m['state_correct']}/{size} | "
                     f"{m['matched']}/{n_proofs} | {m['missed']} | {m['unsupported']} | "
                     f"{m['wrong_definite']} | {m['missed_conflict']}/{n_conflicts} |")
    intro += [
        "", f"**Rules + AI compared with rules** · {counts['gain']} improved · "
        f"{counts['regression']} regressed · {counts['both exact']} both exact · "
        f"{counts['neither exact']} neither exact", "",
        "## Case results", "",
        "Yes and no answer the specific question. A yes can mean that unwanted access exists. "
        "Letters identify source records within the case. Select a case to inspect its handover.", "",
        "| Scenario | Rules | Model alone | Rules + AI | Reference | Change |",
        "| --- | --- | --- | --- | --- | --- |"
    ]
    details = []
    for case in cases:
        name = case["id"]
        views = results[name]
        label = by_case[name]["outcome"]
        ref = {"evidence": key[name], "state": state(key[name]), "disputes": {}}
        cols = " | ".join(short(views[a]) for a in ARMS)
        intro.append(f"| [{cell(case['title'])}](#{name}) | {cols} | {short(ref)} | {label} |")
        details += [
            "", f"## {name.capitalize()}", "", f"**{cell(case['question'])}**", "",
            f"Owner · {cell(case['owner'])}", "",
            "| Handover | Rules | Rules + AI |", "| --- | --- | --- |",
            f"| Evidence | {short(views['rules'])} | {short(views['assisted'])} |",
            f"| Next step | {cell(views['rules']['next'])} | {cell(views['assisted']['next'])} |", "",
        ]
        assisted = views["assisted"]
        if assisted["quotes"]:
            details.append("**Evidence selected for the assisted draft**")
            details.append("")
            for q in assisted["quotes"]:
                details.append(f"- **[{q['id']}] {q['answer'].capitalize()}** · {cell(q['text'])}")
        else:
            details.append("The assisted draft found no decisive source. Verify the gap with the owner.")
        details += ["", "<details>", "<summary>Inspect every source and compare interpretations</summary>",
                    "", "| ID | Source | Record | Rules | Model | Reference |",
                    "| --- | --- | --- | --- | --- | --- |"]
        candidates = eligible(case)
        for rec in case["records"]:
            rid = rec["id"]
            if rec in candidates:
                cells = [views[a]["evidence"].get(rid, "unknown") for a in ("rules", "model")]
                cells.append(key[name].get(rid, "unknown"))
            else:
                cells = ["other scope" if rec["scope"] == "other" else "context"] * 3
            details.append(f"| {rid} | {rec['source']} | {cell(rec['text'])} | " + " | ".join(cells) + " |")
        details += ["", "</details>", "", "[Back to results](#case-results)"]
    intro += [
        "", "The same evidence and source filters apply to all paths. Unknown means insufficient proof. "
        "Conflict requires opposing records. Review flags two readings of one record. "
        "The model selects evidence by interpreting each note. A template copies verbatim excerpts, "
        "the assigned owner and a prewritten evidence request.", "",
        "These synthetic results measure agreement with the authored key. No live controls, "
        "analyst effort, time savings or business outcomes were tested.", ""
    ]
    if str(trace.get("run", "")).isdigit():
        intro.append(f"[Inference run]({REPO}/actions/runs/{trace['run']}) · [Scoring contract](../evaluation/PROTOCOL.md)")
    return "\n".join(intro + details) + "\n"


def build(cases, trace, key):
    labels = verify_trace(cases, trace)
    results = {c["id"]: compare(c, labels) for c in cases}
    scores = evaluate(cases, results, key)
    return table(cases, results, scores, trace, key), {"drafts": results, "scores": scores}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, default=TRACE)
    parser.add_argument("--out", type=Path, default=Path("build"))
    parser.add_argument("--check", action="store_true", help="Check the committed comparison")
    args = parser.parse_args()
    trace = json.loads(args.trace.read_text())
    report, data = build(read_cases(), trace, json.loads(KEY.read_text()))
    if args.check and report != (ROOT / "reports" / "comparison.md").read_text():
        raise SystemExit("The comparison has changed. Review and regenerate.")
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "comparison.md").write_text(report)
    (args.out / "handovers.json").write_text(json.dumps(data, indent=2) + "\n")
    (args.out / "review.html").write_text(page(read_cases(), trace, data["scores"]), encoding="utf-8")
    print(report)
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(path, "a", encoding="utf-8") as stream:
            stream.write(report)


if __name__ == "__main__":
    main()
