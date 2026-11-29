# Step 12: Labels, the language-model test and the explanation checks (post-registration)

| | |
|---|---|
| Date | 2026-11-28 to 2026-11-29 |
| Code | unchanged; frozen commit `cb1c56096ee50d6c6f8dcdfde077a5098e4c60c9` (tag `quantumclock-v1.0-frozen`) |
| Status | done |

## Why

A reader of the draft raised three points:

1. **Labels (4A).** The 192 hand labels were made by the AI assistant that also wrote the discovery rules, and the
   planned 40-row human check was not done.
2. **Language-model test (4B).** In the frozen H10 run, 85 of 100 answers were cut off at 2,000 answer tokens.
3. **Explanation checks (4C).** The faithfulness check tests numbers and dates, not meaning, and was only ever shown
   correct sentences.

Each point got its own plan, committed before its run. The pre-registered verdicts do not change (H10 stays REFUTED,
H12 stays CONFIRMED).

## What was done

| Part | Plan (before the run) | Script | Notebook | Results | Evidence |
|---|---|---|---|---|---|
| 4C negative tests | `0632bcb` | `ebec645` | `c69e25e` | `a9be63d` | `d2296ec` |
| 4A label independence | `9a7ac09` | `1d61277` | `b19422d` | `59ae21a` | `984a0b4`, `eea00bb`, `3ff56d4` |
| 4B language-model rerun | `501cd0d` | `f8aea15` | `9368dd4` | `4a77f33` | `2cb3b35` |

```mermaid
flowchart LR
    F["Frozen code and data<br/>(cb1c560)"] --> C["4C · 8 kinds of wrong sentence<br/>frozen vs strict check"]
    F --> A["4A · scores by label source<br/>+ mechanical bytecode check"]
    F --> B["4B · same model, 8,000-token limit<br/>arm A frozen prompt, arm B short answers"]
    A -- "label split used in" --> B
    C & A & B --> R["results/exploratory/"]
```

## Results

**4C, negative tests** (no API calls). Share of wrong sentences rejected:

| Error | Frozen checks | Strict check |
|---|---|---|
| Value not among the cited facts | 100% | 100% |
| Deadline date shifted | 100% | 100% |
| Valid value in the wrong place | 76.6% | 100% |
| Valid citation, different claim | 60.3% | 99.6% |
| Two values swapped / statement reversed / wrong regulation / added reason | 0% | 100% |

Both checks accepted all 781 correct sentences. The strict check accepted none of the 821 sentences reworded by the
language model (frozen checks: 55.4%).

**4A, label independence** (no API calls). F1 of the rules: 0.83 on the 800 bytecode labels, 0.53 on the 192 hand
labels. Frozen language model: 0.18 and 0.11. The mechanical bytecode check found calls to address 0x01 in only 2 of
32 codes (labels and rules: 14), so it failed as an instrument and says nothing about the labels. The 40-row human check
was not done.

**4B, language-model rerun** (same model, checked by fingerprint; temperature 0; 100 calls per arm).

| Run | Unreadable answers | Invented citations | F1 all labels | F1 bytecode labels |
|---|---|---|---|---|
| Rules | – | – | 0.75 | 0.83 |
| Frozen H10 run (2,000 tokens) | 85 of 100 | 0 | 0.16 | 0.18 |
| Arm A, frozen prompt, 8,000 tokens | 0 of 100 | 2 | 0.76 | 0.83 |
| Arm B, short answers, 8,000 tokens | 0 of 100 | 31 | 0.79 | 0.87 |

## What worked

- Each plan was committed before its run; code and rules were unchanged in every run (fingerprint and git).
- The label split shows the hand labels did not favour the rules: the rules score lower on them.
- The negative tests show exactly what the frozen checks catch and miss; exact regeneration catches all tested errors.

## What failed or is limited

- **The frozen H10 result measured the answer limit, not the model.** With room to answer, the same model matched or
  slightly beat the rules. H10 stays REFUTED as pre-registered, but the paper can no longer say that the rules beat the
  language model.
- **Short answers invented more citations** (31 against 2); the citation check dropped them.
- **The frozen faithfulness check does not test meaning:** it accepted every swapped value, reversed statement, wrong
  regulation and added reason.
- **The mechanical bytecode check failed** (fixed before the run and not changed afterwards).
- **The 40-row human check was not done**; it is reported as not done.
- One prompt per surface was not run, for cost.

## Outputs

| File | SHA-256 |
|---|---|
| `docs/EXPLAIN_NEGATIVE_TESTS_PLAN.md` | `c5d7799c88c06555de347bb7d10adc42fcd4f17145fffe5d0cc89bf0883f1933` |
| `tools/explain_negative_tests.py` | `d620f0fb2e78e6f817a5678e0631b5e3aadb9c26833d130a04ef070be68ba992` |
| `results/exploratory/explain_negative_tests.json` | `02a560e8b863885170a591586029d48c30e0edfc00c897c0c0d0955d2392ddcb` |
| `results/exploratory/explain_negative_tests.md` | `b5b1753bb70f89f4be417369aa939a48121ce32a89c4a199b59a6554db28c795` |
| `docs/LABELS_INDEPENDENCE_PLAN.md` | `ac6edfbf24fcbcb5083e72259fc93bd3981f96d6ffff803cd7b3447b77f8129e` |
| `tools/labels_independence.py` | `4d8f3c7c7daec120c36716621fc0aebececc6e1be00b26056b9b612ac39245ff` |
| `results/exploratory/labels_independence.json` | `303667fea1d3dc57a7b106c64f1719a267263cf1687cd16412f833e11878abc7` |
| `results/exploratory/labels_independence.md` | `fba963fae25eb900fce4ae88e76bcbcc959090b50702ee65ae4d7c7bfbcc6089` |
| `docs/LLM_RERUN_PLAN.md` | `eca91433ba74323b5c56528eca6d3952afcf56316a73fec452c8bcd4d437c1bf` |
| `tools/llm_rerun.py` | `bc197423be7cedb47b4d2947e44e2cb6824df24ebaf82fa8d4fa52c092eaf9ce` |
| `results/exploratory/llm_rerun.json` | `7e9271584e66b9133da77c9dce7cddafbf337d744d32fef7185ed978cb25d4c9` |
| `results/exploratory/llm_rerun.md` | `e32dd6a4c3254c881817a295e796ab0abdadef7957d1dd9a1282d66b2f78c744` |
| `results/exploratory/llm_rerun_A.json` | `eb443c6bd880f4fa52077afef08a0f6f16d625b85222a5d525cd3f3c0a5f007d` |
| `results/exploratory/llm_rerun_B.json` | `3c73036c41f8a9f654719422921b0e0356ade42099271664b8869fc909ea51ce` |
| `results/exploratory/llm_rerun_A_log.jsonl` | `09b8e5f578e33bfea68d1b4dd7dac4f5b739c5c69017fed522a71ce00f5331be` |
| `results/exploratory/llm_rerun_B_log.jsonl` | `2f86b6ef3b7e9f615a8f41937bf2be57aba19c8c9e4b7c82b9a954909c2ea06e` |

## Checks

| Check | Result |
|---|---|
| Each plan committed before its script and run | yes |
| `src/` and `kb/` unchanged in every run | yes |
| 4C rebuilt the 781 sentences and all passed before testing | yes |
| 4B used the frozen model (fingerprint) and the frozen evidence (4,921 items, 100 tokens) | yes |
| Committed results match the downloaded files | yes |
| Model name absent from all outputs, logs, notebooks and screenshots | yes |

## What went differently from the plan

1. Two evidence commits used GitHub's default message "Add files via upload" (`d2296ec`, `2cb3b35`).
2. The first 4A screenshot (`eea00bb`) showed the browser and bookmarks bars; it was replaced by a cropped copy
   (`3ff56d4`). The uncropped copy remains in the history.
3. Two run notebooks keep their Colab names (`notebooks/runs/labels_independence.ipynb`, `notebooks/runs/llm_rerun.ipynb`).
4. `notebooks/runs/EthescanCalls.png` (added in `2cb3b35`) is the block-explorer account dashboard, taken on
   2026-11-29 at 00:31 Perth time (2026-11-28 UTC). It shows 641 calls on the free plan that day. It is general
   evidence that the account makes real API calls; it is not tied to any run in this step, none of which called the
   block explorer. The per-contract retrieval records (block and time) are in `data/q1_raw.json`.
