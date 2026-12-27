"""Generate one self-contained review page. All answers come from the Python readers."""
from html import escape
import json
from pathlib import Path
from .engine import compare, verify_trace
from .inputs import eligible


def panel(row, arm):
    names = {"rules": "Rules", "model": "Model alone", "assisted": "Rules + AI"}
    parts = [f'<article class="{arm}"><div class="arm">{names[arm]}'
             f'<span class="pill {row["state"]}">{row["state"].upper()}</span></div>']
    for q in row["quotes"]:
        parts.append(f'<p class="quote"><b>{q["id"]} · {q["answer"].upper()}</b>'
                     + escape(q["text"]) + '</p>')
    if not row["quotes"]:
        parts.append('<p class="empty">No decisive source selected.</p>')
    parts.append('<p class="action">' + escape(row["next"]) + '</p></article>')
    return "".join(parts)


def page(cases, trace, scores):
    labels = verify_trace(cases, trace)
    entries = []
    totals = scores["totals"]
    for case in cases:
        item = {"id": case["id"], "title": case["title"], "owner": case["owner"],
                "question": case["question"], "sources": [], "views": {},
                "outcome": scores["by_case"][case["id"]]["outcome"]}
        for record in case["records"]:
            kind = ("other scope" if record["scope"] == "other" else
                    "eligible" if record in eligible(case) else "context")
            item["sources"].append({**record, "kind": kind})
        for omit in [None] + [r["id"] for r in case["records"]]:
            output = compare(case, labels, omit)
            item["views"][omit or "all"] = {
                arm: panel(row, arm) for arm, row in output.items()
            }
        entries.append(item)
    payload = {"cases": entries, "rules": totals["rules"]["exact"],
               "assisted": totals["assisted"]["exact"]}
    template = Path(__file__).with_name("viewer.html").read_text()
    return template.replace("DATA_PLACEHOLDER", json.dumps(payload).replace("<", "\\u003c"))
