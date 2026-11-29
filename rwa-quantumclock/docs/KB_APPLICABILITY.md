# What each knowledge-base rule rests on, and whom it binds

Written on 2026-11-29, after the held-out run. This note changes no rule: the files in `kb/` are the frozen rules,
used as they are. It states, for each rule that gives a date or a retention period, what kind of source it comes from,
whom that source binds, and how QAMP uses it. Sources were re-checked on 2026-11-29.

## Kinds of source

| Kind | Meaning here |
|---|---|
| Cryptographic standard or transition requirement | A standards body's schedule for retiring algorithms within its own standards and guidelines |
| Legally binding obligation | Law or regulation that binds the entities within its scope |
| Non-binding recommendation | A standard for countries, or guidance, that binds no issuer by itself |
| Institutionally adopted deadline | A date an issuer has adopted for itself (none observed in our data) |
| Modelling assumption | A choice made for the experiment |

## Rules that give a date

| Rule | Source and kind | Whom it binds | How QAMP uses it |
|---|---|---|---|
| `NIST8547-DISALLOW` | NIST IR 8547 (final, October 2026): quantum-vulnerable public-key algorithms are disallowed under NIST standards and guidelines after 2035. **Cryptographic standard / transition requirement.** | US federal agencies, through federal policy that directs them to align with it; not private token issuers directly. | **Modelling assumption:** 2035 is applied to every quantum-vulnerable anchor as a hard planning constraint (first quarter after 2035). It never bound in the held-out run. |
| `NIST8547-DEPRECATE` | NIST IR 8547: deprecated after 2030. **Cryptographic standard / transition requirement.** | As above. | Explanations only; not enforced by the planner. |
| `G7-OVERALL`, `G7-CRITICAL-FIRST` | G7 Cyber Expert Group roadmap (January 2026): 2035 overall, 2030–32 example for critical systems. **Non-binding recommendation.** | No one directly. | Explanations only; flagged non-binding; not enforced. |

## Rules that give a retention period

| Rule | Source and kind | Whom it binds | How QAMP uses it |
|---|---|---|---|
| `RET-FATF-R11` | FATF Recommendation 11: at least five years. **Non-binding for issuers** (a standard that countries implement in national law). | Financial institutions (and virtual-asset service providers under R.15), through national law. | **Modelling assumption** (see below). |
| `RET-EU-AMLD-40` | Directive (EU) 2015/849, Article 40: five years, with a possible further five. **Legally binding** for obliged entities through national law. The directive is repealed from 10 July 2027; its successor, Regulation (EU) 2024/1624, Article 77(3), keeps five years with a possible further five years and applies directly from 10 July 2027. The period QAMP uses does not change. | Obliged entities in the EU. | **Modelling assumption** (see below). |
| `RET-US-SEC-17A4` | SEC Rule 17a-4(a): six years for listed broker-dealer records. **Legally binding** for entities within scope. | Registered brokers and dealers. | **Modelling assumption** (see below). |

**Assumption.** The data do not show an issuer's jurisdictions or whether it is an obliged entity or a broker-dealer.
QAMP therefore applies both the US and the EU rules to every anchor that signs records (`kb_context` default
jurisdictions `("US", "EU")`), so each receives the longest period, six years. This is a conservative planning
assumption, not a finding that the rules apply to any issuer. A deployment would supply each issuer's jurisdictions and
entity type as facts. The effect of the whole records term is bounded by the exploratory run with no records loss
(`results/exploratory/loss_sensitivity.md`) and by scenarios S4a–S4c (`results/exploratory/kb_scenarios.md`).

## Other rules

The exposure rules (`EXP-*`) rest on the threat model, the census and published cryptanalysis. They classify keys and
are not legal requirements.

## Sources checked

- NIST IR 8547 (final): https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- FATF Recommendations (R.11, R.15): https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html
- Directive (EU) 2015/849, Article 40, and Regulation (EU) 2024/1624, Article 77: https://eur-lex.europa.eu/eli/reg/2024/1624/oj
- SEC Rule 17a-4: https://www.law.cornell.edu/cfr/text/17/240.17a-4
- G7 Cyber Expert Group roadmap: see `kb/10_standards.yaml` (source URL)
