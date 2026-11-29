# Step 13: Dependency on rwa-threatlab, and source attribution in explanations (post-registration)

| | |
|---|---|
| Date | 2026-11-29 |
| Code | unchanged; frozen commit `cb1c56096ee50d6c6f8dcdfde077a5098e4c60c9` (tag `quantumclock-v1.0-frozen`) |
| Status | done |

## Why

A reader of the draft raised two points:

1. **Dependency.** QAMP needs the sibling folder `rwa-threatlab/`, the code of an earlier paper in the same research
   line. How it is pinned and installed was not documented.
2. **Source attribution.** The frozen explanation writer words every hard deadline as "… is disallowed after {date}
   under NIST IR 8547", whichever rule set it. In knowledge-base scenario S2 (step 10), 43 sentences named NIST IR 8547
   for a rule taken from the G7 roadmap.

## What was done

**Dependency (documentation only).** Checked that `rwa-threatlab/` is identical to its paper tag `v1.9-cs-submission`
(commit `2003e5f`) and unchanged in the frozen commit (git diff: 0 lines); that all 46 tests pass with it; and that
without it the data cannot be loaded and 13 tests fail or cannot run. The README gained a section "Dependency on
rwa-threatlab": what is reused (the controller classifier, the 25-token census list, sources for five rules), what is
QAMP's own, the pinned version with file fingerprints, and the installation steps (commit `24c4790`).

**Attribution (post-registration).** A corrected writer outside `src/` names each date's source from the inference
trace and states how the planner treats the date; a new check rejects a sentence that names another rule's source or
gives a rule's date without its own source.

| Commit | What |
|---|---|
| `24c4790` | README: dependency on rwa-threatlab |
| `aa9ed86` | Attribution plan (before any run) |
| `748bed8` | `tools/explain_attributed.py`, `tools/attribution_check.py` |
| `faff0c1` | `tests_postreg/test_attribution.py` (4 regression tests, kept apart from the frozen suite) |
| `7372502` | Colab notebook |
| `2b4c0b5` | Results |
| `5a90523` | Screenshot and executed notebook (run on `7372502`) |

```mermaid
flowchart LR
    T["Inference trace<br/>(rule, source, clause)"] --> W["Corrected writer<br/>tools/explain_attributed.py"]
    F["Frozen writer<br/>src/qamp/explain.py (unchanged)"] --> W
    W --> C["Attribution check"]
    F --> C
    C --> R["Frozen plan + scenarios S0-S6<br/>+ negative test N5"]
```

## Results

| Plan | Frozen writer: attribution failures | Corrected writer: attribution failures | Corrected: validity / faithfulness |
|---|---|---|---|
| Frozen plan (H12, 781 sentences) | 75 | 0 | 1.0 / 1.0 |
| Scenarios S0, S1, S3–S6 | 75 each | 0 | 1.0 / 1.0 |
| Scenario S2 | 118 | 0 | 1.0 / 1.0 |

- The 75 failures of the frozen writer are the deprecation sentences ("It is deprecated after 2030-12-31"), which name
  no source; they are not wrong. The extra 43 in S2 are the G7 deadlines credited to NIST IR 8547.
- The corrected writer adds 118 sentences, because the G7 non-binding targets are now stated (899 sentences for the
  frozen plan).
- Negative test N5 (wrong regulation named): 75 of 75 rejected by the attribution check (frozen checks: 0).
- Tests: frozen suite 46 passed; new regression tests 4 passed.

Corrected wording, for example: "The planner treats 2035-12-31 as a hard deadline for secp256k1-ecdsa (source: NIST IR
8547; disallowed after this date)"; "NIST IR 8547 deprecates secp256k1-ecdsa after 2030-12-31; the planner does not
enforce this date"; "G7 Cyber Expert Group PQC roadmap gives 2035-12-31 as a non-binding target; the planner does not
enforce it".

## What worked

- The source of every date is now taken from the rule that set it; no wrong or missing attribution remains, and the
  citation and value checks still pass.
- The frozen writer, the planner, the knowledge base and every frozen result are unchanged.

## What failed or is limited

- The frozen writer, used for H12, names no source for deprecation dates and would misattribute any hard deadline not
  from NIST IR 8547. In the frozen run itself no attribution was wrong.
- The wording states how QAMP treats a date and where it comes from; legal force is only what the rule records.
- The source name is cut from the rule's title, so two G7 rules give slightly different names.

## Outputs

| File | SHA-256 |
|---|---|
| `docs/ATTRIBUTION_FIX_PLAN.md` | `7a8f51c28063c87477836b52b0f5ba431d70933536b53e111e7a32bdd3076c1e` |
| `tools/explain_attributed.py` | `f2c4e644206577a7bd8d8e0ab43474604d287880a1ea1be50c901e5144570afc` |
| `tools/attribution_check.py` | `e66932ae2c4b62913bcbed3858fd32858f068f03a320340f239d92524112eaa3` |
| `tests_postreg/test_attribution.py` | `93416e74d5abc075a9a5d9e3142ba4ca791a5f6b768a759d085971bb8216820f` |
| `results/exploratory/attribution_check.json` | `d716365e2cadbf78c0b34397581b80c892729ddb990d137ca88f40797f79efc6` |
| `results/exploratory/attribution_check.md` | `4199413e16ae66844c7b8f9756f3d14380519186ba08099f90bdfa1860645844` |

## Checks

| Check | Result |
|---|---|
| Plan committed before the code and the run | yes (`aa9ed86`) |
| `src/` and `kb/` unchanged; frozen writer fingerprint `b1e82aee…` | yes |
| Frozen explanation run rebuilt to 781 sentences before comparing | yes |
| Committed results match the downloaded files | yes |

## What went differently from the plan

1. The screenshot was taken while the run was still going (it stops at S4c); the executed notebook has the full output.
