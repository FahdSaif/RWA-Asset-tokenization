"""POST-REGISTRATION: explanation writer that names the source of each date, and a check for wrong attribution.

Plan: docs/ATTRIBUTION_FIX_PLAN.md. Same inputs and sentences as the frozen writer (src/qamp/explain.py), except
for sentences from rules that give a date: these now name the rule's own source and say how the planner treats the
date. The frozen writer, the planner and every frozen result are unchanged."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qamp import explain  # noqa: E402

DATE_KEYS = ("deadline_hard", "deadline_soft", "target_date")


def short_source(title: str) -> str:
    """The source title up to its first comma, bracket or semicolon, e.g. 'NIST IR 8547'."""
    return re.split(r"[,(;]", title, maxsplit=1)[0].strip()


def is_scenario(step: dict) -> bool:
    return "scenario" in step.get("source", "").lower() or step.get("clause", "").lower().startswith("scenario")


def date_sentence(step: dict, algorithm: str) -> str | None:
    then, rid, src = step["then"], step["rule"], short_source(step.get("source", ""))
    if "deadline_hard" in then:
        basis = ("scenario assumption" if is_scenario(step)
                 else "disallowed after this date" if "disallow" in step.get("clause", "").lower()
                 else "as encoded in the rule")
        return f"The planner treats {then['deadline_hard']} as a hard deadline for {algorithm} (source: {src}; {basis}) [R:{rid}]."
    if "deadline_soft" in then:
        return f"{src} deprecates {algorithm} after {then['deadline_soft']}; the planner does not enforce this date [R:{rid}]."
    if "target_date" in then:
        return f"{src} gives {then['target_date']} as a non-binding target; the planner does not enforce it [R:{rid}]."
    return None


def write(anchor, start_q, inference, evidence_ids, guard_result=None):
    """The frozen rationale with the date sentences replaced (same order: plan, rules, evidence, guard)."""
    base = explain.write(anchor, start_q, inference, evidence_ids, guard_result)
    plan = [s for s in base.sentences if "[P:" in s]
    rest = [s for s in base.sentences if "[E:" in s or "[G:" in s]
    rules = []
    for step in inference.trace:
        tag = f"[R:{step['rule']}]"
        new = date_sentence(step, anchor.algorithm) if any(k in step["then"] for k in DATE_KEYS) else None
        rules += [new] if new else [s for s in base.sentences if tag in s]
    return explain.Rationale(base.anchor_id, plan + rules + rest, base.allowed, base.facts)


def known_sources(kb) -> dict[str, str]:
    """Rule id -> short source name, for every rule the check should know about."""
    return {r.id: short_source(r.source.get("title", "")) for r in kb.rules}


def attribution_ok(sentence: str, inference, sources: dict[str, str]) -> bool:
    """False if a sentence citing a rule names another rule's source, or gives that rule's date without its own source."""
    steps = {s["rule"]: s for s in inference.trace}
    for kind, rid in explain.CITE.findall(sentence):
        if kind != "R" or rid not in steps:
            continue
        own = short_source(steps[rid].get("source", ""))
        others = {n for n in sources.values() if n and n not in own and own not in n}
        if any(n in sentence for n in others):
            return False
        gives_date = any(str(steps[rid]["then"][k]) in sentence for k in DATE_KEYS if k in steps[rid]["then"])
        if gives_date and own not in sentence:
            return False
    return True
