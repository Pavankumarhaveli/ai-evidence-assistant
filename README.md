# AI Evidence Assistant

[![Compare handovers](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/workflows/compare.yml/badge.svg)](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/workflows/compare.yml)
[![Read evidence](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/workflows/read.yml/badge.svg)](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/workflows/read.yml)

Review conflicting security evidence, identify missing proof and draft a handover with the original source text. Compare phrase rules, a language model and both together on **12 fictional banking scenarios**.

[Side-by-side results](reports/comparison.md) · [Source records](data/records.json) · [Run on GitHub](#run-on-github) · [Evaluation method](docs/method.md)

## What AI caught

A clearing gateway was supposed to sign outgoing instructions with its replacement key alone. Its configuration report said it did. A separate check attributed **one in ten instructions to the retired credential**.

| [Clearing gateway](reports/comparison.md#clearing) | Evidence selected | Draft for the analyst |
| --- | --- | --- |
| Rules | Configuration report B | Yes, the replacement is the only signer. |
| Rules + AI | Configuration report B and verification record D | The records conflict. Ask Clearing Integration to reconcile the signatures with the live configuration. |

The model recognized indirect evidence of continued use. It also misread explicit denials in [trade finance](reports/comparison.md#trade) and [brokerage](reports/comparison.md#brokerage). Those disagreements need human review.

## Results

| Approach | Exact handovers | Correct citations | Unsupported citations | Wrong definite answers |
| --- | ---: | ---: | ---: | ---: |
| Rules | 9/12 | 9/12 | 0 | 1 |
| Model alone | 8/12 | 10/12 | 4 | 2 |
| Rules + AI | 8/12 | 10/12 | 2 | 0 |

An exact handover requires the correct answer and the complete supporting evidence. **AI improved one case and reduced quality in two.** Seven cases were exact for both approaches and two for neither.

Use AI to surface leads for review. [Three of five new leads](docs/method.md#where-ai-contributed) matched the reference key. The experiment measures evidence selection on these examples. Analyst productivity remains untested.

## Run on GitHub

Open [Compare handovers](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/workflows/compare.yml) and select a successful run. Download the **handover-comparison** artifact and open `review.html`. Select **Clearing gateway cutover** and withhold record **D** to see why the conflict disappears. For a missing-evidence example, open [KYC guest access](reports/comparison.md#identity).

For a fresh model run, use **Actions → Read evidence → Run workflow** on a fork with Actions enabled. No model API key is required.

## Quick start

Replay the recorded predictions with Python 3.12 and the standard library.

```sh
python -m assistant clearing
python -m assistant clearing --omit D
python -m assistant.review
python -m assistant.report --check
```

Open `build/review.html` for the interactive comparison. The [review guide](docs/method.md#analyst-review) explains how to assess a suggestion and keep the original predictions intact.

[Inference run](https://github.com/Pavankumarhaveli/ai-evidence-assistant/actions/runs/52109024003) · [Model predictions](reports/predictions.json) · [Scoring contract](evaluation/PROTOCOL.md) · [Tests](tests/test_assistant.py)

**Synthetic data only.** This assistant quotes source text and prepares drafts. It cannot scan infrastructure, grant access, send tickets or close findings.
