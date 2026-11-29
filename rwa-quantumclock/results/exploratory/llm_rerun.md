# POST-REGISTRATION: language-model classifier with a larger answer limit

Plan committed before the run: docs/LLM_RERUN_PLAN.md. Same model as the frozen H10 run (checked by fingerprint), same evidence and scoring. H10 stays REFUTED. Not pre-registered.

| Run | Answer limit | Unreadable answers | Entries kept / dropped | Invented citations |
|---|---|---|---|---|
| Frozen H10 run | 2,000 | 85 of 100 | 59 / 85 | 0 |
| Arm A (frozen prompt) | 8,000 | 0 of 100 | 614 / 0 | 2 |
| Arm B (compact prompt) | 8,000 | 0 of 100 | 569 / 5 | 31 |

F1 (precision / recall)

| Labels | Unit | Rules | Frozen H10 run | Arm A | Arm B |
|---|---|---|---|---|---|
| all | token | 0.75 (0.67 / 0.852) | 0.156 (0.667 / 0.089) | 0.76 (0.668 / 0.88) | 0.786 (0.716 / 0.872) |
| all | code | 0.741 (0.649 / 0.865) | 0.366 (0.667 / 0.252) | 0.757 (0.662 / 0.883) | 0.776 (0.709 / 0.856) |
| bytecode | token | 0.831 (0.714 / 0.996) | 0.177 (0.675 / 0.102) | 0.825 (0.704 / 0.996) | 0.869 (0.775 / 0.989) |
| bytecode | code | 0.806 (0.681 / 0.988) | 0.397 (0.676 / 0.28) | 0.818 (0.698 / 0.988) | 0.854 (0.767 / 0.963) |
| hand | token | 0.532 (0.534 / 0.529) | 0.108 (0.636 / 0.059) | 0.592 (0.565 / 0.622) | 0.586 (0.562 / 0.613) |
| hand | code | 0.517 (0.517 / 0.517) | 0.27 (0.625 / 0.172) | 0.557 (0.531 / 0.586) | 0.533 (0.516 / 0.552) |

Arm A: code and rules unchanged True (git lines changed in src/ and kb/: 0); run time 2707.0 s.

Arm B: code and rules unchanged True (git lines changed in src/ and kb/: 0); run time 1843.5 s.
