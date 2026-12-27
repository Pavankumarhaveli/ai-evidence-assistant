# Evidence and evaluation guide

[Overview](../README.md) · [Case comparison](../reports/comparison.md) · [Input records](../data/records.json) · [Expected evidence](../evaluation/key.json)

## What changes for the analyst

The assistant puts a precise question, a named team, supporting and opposing excerpts, and the next verification step in one place. In the [clearing case](../reports/comparison.md#clearing), the rollout team reports exclusive use of a replacement signer. A verification record points to continued use of the retired one. The useful follow-up is to reconcile the two records before accepting the rollout.

The analyst can inspect the original sentences, mark a reading as inconclusive and return to the original result. No part of the assistant can sign off a finding.

## Where AI contributed

The model surfaced five interpretations on records where the [phrase rules](../assistant/rules.py) found no answer. This breakdown comes from the measured run. It does not replace the scoring contract.

| Source | What the note established | Assessment against the key |
| --- | --- | --- |
| [Clearing D](../reports/comparison.md#clearing) | Verification attributed some outgoing signatures to the retired credential. | Useful. Challenges the claim of exclusive replacement use. |
| [Escrow E](../reports/comparison.md#escrow) | A custodian retrieved the full export from the archive. | Useful. At least one copy remained. |
| [Custody C](../reports/comparison.md#custody) | An external auditor changed and saved a document in place. | Useful. Demonstrates edit access. |
| [Escrow A](../reports/comparison.md#escrow) | The landing folder looked empty. The archive was excluded. | Unsupported. This source alone cannot settle deletion across both locations. |
| [Custody B](../reports/comparison.md#custody) | Auditors could sign in. | Unsupported. Signing in establishes neither permission nor denial of editing. |

These are **three useful leads out of five**. The two unsupported claims prevented exact handovers for escrow and custody. The model also reversed two explicit denials, [trade E](../reports/comparison.md#trade) and [brokerage D](../reports/comparison.md#brokerage). The combined path flagged both for review. It lost two cases that the rules had handled correctly. These seven differences are all visible with `python -m assistant.review`.

The system measures the benefit of this model relative to this specific phrase dictionary. A new phrase rule for retired signers could handle the clearing sentence. Whether AI generalizes to unseen wording better than maintaining those rules is an open question.

## Analyst review

From the repository root, use Python 3.12. These commands need no external dependencies.

```sh
python -m assistant
python -m assistant clearing
python -m assistant clearing --omit D
python -m assistant.review
python -m assistant.review clearing
python -m assistant.review clearing --decide D=no
```

1. Inspect the source wording. The question is whether **only** the replacement signs. Record D provides a counterexample. With D present, the assisted draft flags a conflict. Without D the two readers see only B as decisive. This counterfactual changes the evidence available to the reader. It does not establish that the service is safe.
2. The separate review command holds reader differences open. Enter your reading as `yes`, `no` or `unknown` relative to the question. A decision applies to this invocation only. Check the cited source before deciding.
3. For a second exercise, read `python -m assistant.review custody`. Try `python -m assistant.review custody --decide B=unknown --decide C=yes`. The resulting draft is a human interpretation. It never changes the benchmark scores or writes to the key.

Review is a separate, **unscored** aid added after the experiment. A human must check even agreements. Both readers can make the same mistake. The queue does not detect such errors.

## How the comparison works

* The [input filter](../assistant/inputs.py) accepts 60 fictional records across 12 cases. It admits 22 target checks and attestations. The remaining records are context or concern a different asset. Scope, source type and freshness are supplied assumptions. These are not independently verified by the model.
* The deterministic reader uses six topic dictionaries with positive, negative and uncertainty patterns. It is a bounded text baseline. It cannot model the full range of wording, negation or quantifiers.
* The [model reader](../assistant/infer.py) receives one question, topic, source category and note at a time. It receives no record ID, owner, requested evidence, answer key or rule output. A pinned [Qwen3-4B-Instruct-2507 revision](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554) scores three possible next tokens for yes, no or unknown. The largest score wins. Ties use the first choice in that order. The saved weights are relative to those choices only. High weights accompanied incorrect answers.
* The [combiner](../assistant/engine.py) uses the model when a rule abstains, retains a rule when the model abstains and marks opposing readings of one note for review. Opposite conclusions from different sources yield conflict. Missing decisive evidence yields unknown. The same template renders all three readers. It copies record text verbatim, uses a supplied owner and selects a predefined evidence request for a gap or conflict.
* The [scorer](../assistant/score.py) compares each finished draft to the [frozen key](https://github.com/Pavankumarhaveli/ai-evidence-assistant/blob/9294811050382002763cfe173e912f2ba29ce9d9/evaluation/key.json). One citation means a case, a local record ID and its yes/no interpretation. Reversing a label counts as both a missed citation and an unsupported one. A wrong definite answer means a yes or no when the reference requires another state. An unresolved review is never exact. All 12 cases stay in every denominator for handovers.

The [contract and cases](https://github.com/Pavankumarhaveli/ai-evidence-assistant/commit/9294811050382002763cfe173e912f2ba29ce9d9) preceded [inference](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/runs/52109024003). The cases were visible during development. This is a small synthetic demonstration with authored labels. It is neither blinded nor independently validated. The grade covers the evidence and answer only. It does not score writing quality, operational risk, reviewer workload or cost savings.

## Reproduce the result

```sh
python -m unittest discover -s tests -v
python -m assistant.report --check
```

Open `build/review.html` in a browser. Use **Withhold evidence** to remove one record from both drafts. Predictions for other records stay fixed because the model reads each note separately. All modified views are unscored. The same build produces `comparison.md` and `handovers.json`.

The [replay workflow](../.github/workflows/compare.yml) checks the report against the version in Git, exercises the review commands and runs a JavaScript test of the controls. The [fresh workflow](../.github/workflows/read.yml) installs CPU dependencies, downloads pinned model weights and produces its own output. For fresh inference outside Actions, use the Python and CPU package versions from that workflow, then run the following.

```sh
python -m assistant.infer
python -m assistant.report --trace build/fresh.json
python -m assistant.review --trace build/fresh.json
```

A replay rejects stale inputs, changed model or prompt, missing records and malformed weights. Use `python -m assistant identity --rules-only` if model output is unavailable. A fresh run can vary by hardware and numeric precision. Direct dependency versions are pinned, with no full transitive lock. Compare the [saved trace](../reports/predictions.json) and source revision in Git. Never present replay as a fresh run.

## Boundaries

Use invented data only. The public workflows have read-only repository access. Case records, generated summaries and logs can be public. No credentials, production exports or personal data belong here. Do not rely on these controls as protection against hostile inputs. No live connections to a bank, remediation systems or authority to change access are implemented.
