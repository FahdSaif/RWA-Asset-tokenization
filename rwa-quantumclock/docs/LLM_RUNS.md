# Language-model runs: model, settings, records and how to reproduce them

Written on 2026-11-29. This is the one file in the repository that names the language model used in the experiments.
Every other file records it only by its SHA-256 fingerprint.

## Model

| | |
|---|---|
| Provider | Anthropic (Messages API) |
| Model | Claude Sonnet 4.6 |
| API model identifier | `claude-sonnet-4-6` |
| Fingerprint used in the repository | `model-sha256:7d811269d13fd7df0fd2cb573cbd1b11679a1ae347c179b3daf22b12408604c4` |
| Checkpoint or revision | Not published by the provider; none can be given |

Check the fingerprint: `python -c "import hashlib; print(hashlib.sha256(b'claude-sonnet-4-6').hexdigest())"` prints
`7d811269d13fd7df0fd2cb573cbd1b11679a1ae347c179b3daf22b12408604c4`.

**How the model was chosen.** For the pre-registered runs (H10, H13) the notebook `notebooks/AI_runs_H10_H13.ipynb`
chose the model on the run day (decision D13): the newest balanced model available to the key that accepts
temperature 0 (`docs/steps/08_ai_runs.md`). The post-registration rerun (`tools/llm_rerun.py`) used only the model
with the same fingerprint and would have stopped otherwise.

## Settings

All calls go through `LLMClassifier._anthropic` in `src/qamp/discovery/classify.py` (frozen code).

| Setting | Value |
|---|---|
| Endpoint and API version | `https://api.anthropic.com/v1/messages`, header `anthropic-version: 2023-06-01` |
| Messages | one user message; no system prompt |
| Temperature | 0 |
| Top-p, top-k, stop sequences | not set (provider defaults) |
| Random seed | none (the API offers no seed) |
| Answer limit (`max_tokens`) | 2,000 in the pre-registered runs (H10 and H13); 8,000 in the rerun (arms A and B) |
| Retries | when the service is busy (HTTP 429, 500, 502, 503, 529 or a timeout), up to 8 tries with waits; the frozen code is not changed (a wrapper around Python's network call, in the notebooks) |
| Prompts | H10 and rerun arm A: `PROMPT` in `src/qamp/discovery/classify.py`; rerun arm B: `COMPACT` in `tools/llm_rerun.py`; H13: `rephrase_with_llm` in `src/qamp/explain.py` |

## Runs and records

Every prompt (with the evidence and definitions it contained) and every raw answer is kept, one line per call, with
its time. The model name in the logs is replaced by the fingerprint.

| Run | Calls | Time (UTC) | Log | Code |
|---|---|---|---|---|
| H10, classifier (pre-registered) | 100 | 2026-11-27 14:06–14:41 | `results/discovery/llm_log.jsonl` | frozen `cb1c560` |
| H13, rewording (pre-registered) | 75 | 2026-11-27 14:41–14:52 | `results/explain/llm_log.jsonl` | frozen `cb1c560` |
| Rerun arm A, frozen prompt, 8,000 tokens | 100 | 2026-11-28 16:35–17:19 | `results/exploratory/llm_rerun_A_log.jsonl` | `tools/llm_rerun.py` (`f8aea15`) |
| Rerun arm B, short answers, 8,000 tokens | 100 | 2026-11-28 17:20–17:50 | `results/exploratory/llm_rerun_B_log.jsonl` | `tools/llm_rerun.py` (`f8aea15`) |

Decisions and scores: `results/ai_runs/decisions.json` (H10, H13) and `results/exploratory/llm_rerun.json` (rerun).

## Reproducing

**Asking the model again.** The notebooks repeat every run if the model is still offered. The provider does not
guarantee identical answers at temperature 0 and may retire the model, so new answers may differ from the recorded ones.

**Rescoring the recorded answers (no key, exact).** `tools/llm_replay.py` feeds the recorded answers back to the
frozen code in place of the API, after checking that each recorded prompt equals the prompt the code builds now. It
must reproduce the published results exactly:

| Run | Must reproduce |
|---|---|
| H10 | F1 0.156 (precision 0.667, recall 0.089); 59 entries kept, 85 dropped |
| H13 | 821 reworded sentences, 455 kept (55.4%) |
| Rerun arm A | F1 0.760; 614 kept, 0 dropped |
| Rerun arm B | F1 0.786; 569 kept, 5 dropped |

`tools/llm_replay.py` is added after this file; its result goes to `results/exploratory/llm_replay.json` and `.md`.
