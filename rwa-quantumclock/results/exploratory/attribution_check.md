# POST-REGISTRATION: source attribution in explanations

Plan committed before the run: docs/ATTRIBUTION_FIX_PLAN.md. No API calls; frozen code and results unchanged. Not pre-registered.

Code and rules unchanged during the run: True (git lines changed in src/ and kb/: 0).

| Plan | Writer | Sentences | Citation validity | Faithfulness | Attribution failures |
|---|---|---|---|---|---|
| Frozen plan (H12) | frozen | 781 | 1.0 | 1.0 | 75 |
| Frozen plan (H12) | corrected | 899 | 1.0 | 1.0 | 0 |
| S0: Frozen knowledge base | frozen | 781 | 1.0 | 1.0 | 75 |
| S0: Frozen knowledge base | corrected | 899 | 1.0 | 1.0 | 0 |
| S1: Hard deadline 2030 for compliance-critical keys | frozen | 824 | 1.0 | 1.0 | 75 |
| S1: Hard deadline 2030 for compliance-critical keys | corrected | 942 | 1.0 | 1.0 | 0 |
| S2: Hard deadline 2032 for compliance-critical keys | frozen | 824 | 1.0 | 1.0 | 118 |
| S2: Hard deadline 2032 for compliance-critical keys | corrected | 942 | 1.0 | 1.0 | 0 |
| S3: Hard deadline 2030 for all quantum-vulnerable keys | frozen | 856 | 1.0 | 1.0 | 75 |
| S3: Hard deadline 2030 for all quantum-vulnerable keys | corrected | 974 | 1.0 | 1.0 | 0 |
| S4a: Jurisdictions: EU only | frozen | 724 | 1.0 | 1.0 | 75 |
| S4a: Jurisdictions: EU only | corrected | 842 | 1.0 | 1.0 | 0 |
| S4b: Jurisdictions: US only | frozen | 724 | 1.0 | 1.0 | 75 |
| S4b: Jurisdictions: US only | corrected | 842 | 1.0 | 1.0 | 0 |
| S4c: No retention rules | frozen | 610 | 1.0 | 1.0 | 75 |
| S4c: No retention rules | corrected | 728 | 1.0 | 1.0 | 0 |
| S5: EU retention 10 years | frozen | 838 | 1.0 | 1.0 | 75 |
| S5: EU retention 10 years | corrected | 956 | 1.0 | 1.0 | 0 |
| S6: S3 with capacity 1 per issuer | frozen | 856 | 1.0 | 1.0 | 75 |
| S6: S3 with capacity 1 per issuer | corrected | 974 | 1.0 | 1.0 | 0 |

Negative test N5 (wrong regulation named): 75 wrong sentences, 75 rejected by the attribution check.

## Examples of failures

- Frozen plan (H12), frozen: It is deprecated after 2030-12-31 [R:NIST8547-DEPRECATE].
- S0: Frozen knowledge base, frozen: It is deprecated after 2030-12-31 [R:NIST8547-DEPRECATE].
- S1: Hard deadline 2030 for compliance-critical keys, frozen: It is deprecated after 2030-12-31 [R:NIST8547-DEPRECATE].
- S2: Hard deadline 2032 for compliance-critical keys, frozen: It is deprecated after 2030-12-31 [R:NIST8547-DEPRECATE].

## Corrected sentences (frozen plan, first anchor)

- The planner treats 2035-12-31 as a hard deadline for secp256k1-ecdsa (source: NIST IR 8547; disallowed after this date) [R:NIST8547-DISALLOW].
- NIST IR 8547 deprecates secp256k1-ecdsa after 2030-12-31; the planner does not enforce this date [R:NIST8547-DEPRECATE].
- G7 Cyber Expert Group PQC roadmap gives 2035-12-31 as a non-binding target; the planner does not enforce it [R:G7-OVERALL].
- G7 Cyber Expert Group gives 2032-12-31 as a non-binding target; the planner does not enforce it [R:G7-CRITICAL-FIRST].
