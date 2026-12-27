"""CPU inference. Never reads the evaluation key, stored predictions or rule output."""
import argparse
import json
import os
import platform
import time
from pathlib import Path

from .inputs import MODEL, REVISION, PROMPT, LABELS, read_cases, units, fingerprint


def run(cases):
    import torch
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer

    torch.set_num_threads(min(os.cpu_count() or 1, 4))
    options = dict(revision=REVISION, trust_remote_code=False)
    tokenizer = AutoTokenizer.from_pretrained(MODEL, **options)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL, **options, use_safetensors=True, dtype=torch.bfloat16
    ).eval()
    tokens = [tokenizer.encode(x, add_special_tokens=False) for x in "ABC"]
    if len(set(map(tuple, tokens))) != 3 or any(len(x) != 1 for x in tokens):
        raise RuntimeError("Expected three unique single-token choices")
    indexes = [x[0] for x in tokens]
    out = {}
    start = time.monotonic()
    for name, doc in units(cases):
        msgs = [{"role": "system", "content": PROMPT},
                {"role": "user", "content": json.dumps(doc, sort_keys=True)}]
        inputs = tokenizer.apply_chat_template(
            msgs, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt"
        )
        if inputs["input_ids"].shape[-1] > 1024:
            raise ValueError("Input too long")
        with torch.inference_mode():
            logits = model(**inputs, use_cache=False, logits_to_keep=1).logits[0, -1, indexes].float()
            if not torch.isfinite(logits).all():
                raise ValueError("Invalid logits")
            vote = LABELS[int(logits.argmax())]
            out[name] = {"label": vote, "weights": [round(x, 6) for x in logits.softmax(-1).tolist()]}
        print(name, vote, flush=True)
    return {
        "model": MODEL, "revision": REVISION, "fingerprint": fingerprint(cases),
        "commit": os.environ.get("GITHUB_SHA", "local"),
        "run": os.environ.get("GITHUB_RUN_ID", "local"),
        "python": platform.python_version(), "torch": str(torch.__version__),
        "transformers": transformers.__version__, "dtype": "bfloat16",
        "inference_seconds": round(time.monotonic() - start, 2), "observations": out
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("build/fresh.json"))
    args = parser.parse_args()
    trace = run(read_cases())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(trace, indent=2) + "\n")
    print("EVIDENCE_TRACE " + json.dumps(trace, separators=(",", ":")))


if __name__ == "__main__":
    main()
