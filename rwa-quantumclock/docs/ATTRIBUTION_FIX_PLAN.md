# Source attribution in explanations: plan (post-registration)

Written and committed on 2026-11-29, **before** any change is run.
This is post-registration work. The frozen code (`src/`, `kb/`), the frozen results and the pre-registered
verdicts (H12 CONFIRMED) stay as they are.

## Why

The frozen explanation writer (`src/qamp/explain.py`, line 53) words every hard deadline as "The algorithm … is
disallowed after {date} under NIST IR 8547", whichever rule produced it. In the frozen run this is correct, because
the only hard deadline comes from NIST IR 8547. In the post-registration knowledge-base scenarios it is not: in S2,
43 sentences name NIST IR 8547 for a rule taken from the G7 roadmap, and in S1 and S3 a deprecation date treated as
binding is called "disallowed". The writer also names no source for deprecation dates and says nothing about G7
target dates. The inference trace already records each fired rule's source title and clause; the writer does not
use them.

## Ground rules

1. No change to `src/`, `kb/`, the frozen tests or any frozen result. The planner is not involved: it reads only the
   deadline quarter and the retention years.
2. The corrected writer lives in `tools/explain_attributed.py` with the same inputs as the frozen writer.
3. No API calls; everything is deterministic.
4. Everything is reported, whatever the result.

## Corrected writer

Identical to the frozen writer except for sentences from rules that give a date:

| Rule conclusion | Sentence |
|---|---|
| `deadline_hard` | "The planner treats {date} as a hard deadline for {algorithm} (source: {source}; {basis}) [R:id]." |
| `deadline_soft` | "{source} deprecates {algorithm} after {date}; the planner does not enforce this date [R:id]." |
| `target_date` | "{source} gives {date} as a non-binding target; the planner does not enforce it [R:id]." |

- **{source}**: the rule's source title up to its first comma, bracket or semicolon (for example "NIST IR 8547",
  "G7 Cyber Expert Group PQC roadmap").
- **{basis}**: "scenario assumption" if the rule is marked as a scenario; otherwise "disallowed after this date" if the
  rule's source clause says "disallow"; otherwise "as encoded in the rule".

The wording states what QAMP does with a date and where the date comes from. It does not claim legal force beyond
what the rule records.

## Attribution check (new)

A sentence that cites a rule `[R:id]` and names a source fails if it names any rule's source other than its own, or if
it gives a date from that rule without naming its own source.

## What we measure

1. **Frozen plan** (the 781-sentence explanation run behind H12): sentences, citation validity, faithfulness and
   attribution failures, for the frozen and the corrected writer.
2. **Knowledge-base scenarios S0–S6** (as in `tools/kb_scenarios.py`): the same measures for both writers.
3. **Negative test N5** (wrong regulation named, from `tools/explain_negative_tests.py`): the share rejected by the
   attribution check.

## Regression tests

In `tests_postreg/test_attribution.py`, run with `python -m pytest tests_postreg`, so the frozen suite (`tests/`,
46 tests) is unchanged:

- each rule-date sentence names its own rule's source, and no other;
- in scenario S2, no sentence names NIST IR 8547 for a G7 rule;
- a sentence with the wrong regulation fails the attribution check;
- the frozen writer is unchanged (SHA-256 of `src/qamp/explain.py`).

## Outputs

- `tools/explain_attributed.py`, `tools/attribution_check.py`, `tests_postreg/test_attribution.py`
- `notebooks/attribution_check.ipynb`, its executed copy and a cropped screenshot in `notebooks/runs/`
- `results/exploratory/attribution_check.json` and `.md`
- Manuscript: a short note in Supplementary S8 and S10, the guideline on explanations and the limitations, labelled
  post-registration.
