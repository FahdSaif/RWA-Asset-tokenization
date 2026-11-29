"""POST-REGISTRATION: wrong source attribution in explanations, frozen writer vs corrected writer.

Plan written before the run: docs/ATTRIBUTION_FIX_PLAN.md. No API calls. Changes no code in src/ or kb/ and no frozen
result. Not part of the pre-registration.

Run from rwa-quantumclock:  python tools/attribution_check.py
Writes results/exploratory/attribution_check.json and .md."""
import argparse
import hashlib
import subprocess
import sys
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from qamp import __main__ as cli, config, evaluate, explain, planner, scenarios  # noqa: E402
from qamp.kb import load_kb  # noqa: E402
from qamp.kb.engine import KnowledgeBase  # noqa: E402
import explain_attributed as xa  # noqa: E402
import explain_negative_tests as neg  # noqa: E402
import kb_scenarios as kbs  # noqa: E402


def hashes():
    files = sorted(list((ROOT / "src").rglob("*.py")) + list((ROOT / "kb").glob("*.yaml")))
    h = hashlib.sha256()
    for p in files:
        h.update(str(p.relative_to(ROOT)).encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def git_changed_lines():
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "diff", "--numstat", "HEAD", "--", "src", "kb"],
                           capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return sum(int(a) + int(b) for a, b, *_ in (ln.split("\t") for ln in r.stdout.splitlines()) if a.isdigit())


def all_sources():
    # every rule the check should know: the frozen rules and the scenario rules
    rules = load_kb().rules + [r for f in ("S1", "S2", "S3", "S5") for r in load_kb(kbs.SCN / f).rules]
    return xa.known_sources(KnowledgeBase(rules))


def measure(dep, ctx, starts, evidence, sources):
    out = {}
    for name, writer in (("frozen", explain.write), ("corrected", xa.write)):
        rats, bad, examples = [], 0, []
        for a in dep.anchors:
            inf = ctx[a.anchor_id]["inference"]
            r = writer(a, starts[a.anchor_id], inf, evidence[a.anchor_id])
            rats.append(r)
            for s in r.sentences:
                if not xa.attribution_ok(s, inf, sources):
                    bad += 1
                    if len(examples) < 2 and s not in examples:
                        examples.append(s)
        sc = explain.scores(rats)
        out[name] = dict(sentences=sc["sentences"], citation_validity=round(sc["citation_validity"], 3),
                         faithfulness=round(sc["faithfulness"], 3), attribution_failures=bad, examples=examples)
    return out


def main():
    t0 = time.time()
    h_before = hashes()
    sources = all_sources()
    dep = cli._load(argparse.Namespace())
    evidence = kbs.evidence_for(dep)
    res = {}

    # 1. the frozen plan behind H12 (as in the frozen explanation run)
    kb = load_kb()
    ctx = planner.kb_context(dep, kb)
    ss = scenarios.sample(5_000, len(dep.anchors), seed=config.DEV_SEED_BASE + 21)
    starts = planner.plan(dep, kb, ss, ctx=ctx).starts
    res["frozen_plan"] = measure(dep, ctx, starts, evidence, sources)
    if res["frozen_plan"]["frozen"]["sentences"] != 781:
        raise SystemExit("stop: the frozen explanation run did not rebuild to 781 sentences")
    print("frozen plan", {k: v["attribution_failures"] for k, v in res["frozen_plan"].items()}, flush=True)

    # 2. knowledge-base scenarios (as in tools/kb_scenarios.py)
    res["scenarios"] = {}
    for sid, (label, folder, exclude, juris, cap1) in kbs.SCENARIOS.items():
        kbx = kbs.make_kb(folder, exclude)
        ctx_s = planner.kb_context(dep, kbx, jurisdictions=juris)
        rc = evaluate.RunConfig(seed_base=config.HELD_OUT_SEED_BASE, oracle=False)
        d = dep
        if cap1:
            import copy
            d = copy.deepcopy(dep)
            d.group_capacity = {g: 1 for g in {a.issuer_group for a in dep.anchors}}
            rc = evaluate.RunConfig(seed_base=config.HELD_OUT_SEED_BASE, oracle=False,
                                    pp=planner.PlanParams(**{**rc.pp.as_dict(), "capacity": 1}))
        r = evaluate.run_policies(d, kbx, rc, ctx=ctx_s, include=("qamp_stochastic",))
        res["scenarios"][sid] = dict(label=label, **measure(d, ctx_s, r["plans"]["qamp_stochastic"]["starts"], evidence, sources))
        print(sid, {k: v["attribution_failures"] for k, v in res["scenarios"][sid].items() if isinstance(v, dict)}, flush=True)

    # 3. negative test N5 (wrong regulation named) on the frozen sentences
    n = rej = 0
    for a in dep.anchors:
        inf = ctx[a.anchor_id]["inference"]
        r = explain.write(a, starts[a.anchor_id], inf, evidence[a.anchor_id])
        for s in r.sentences:
            m = neg.mutate("N5", s, r)
            if m is None or m == s:
                continue
            n += 1
            rej += not xa.attribution_ok(m, inf, sources)
    res["negative_N5"] = dict(wrong_sentences=n, rejected_by_attribution_check=rej)

    res["meta"] = dict(post_registration=True, plan="docs/ATTRIBUTION_FIX_PLAN.md", runtime_s=round(time.time() - t0, 1),
                       env=evaluate.environment(), frozen_writer_sha256=hashlib.sha256((ROOT / "src/qamp/explain.py").read_bytes()).hexdigest(),
                       src_kb_unchanged=h_before == hashes(), git_lines_changed_src_kb=git_changed_lines())
    out = ROOT / "results" / "exploratory"
    out.mkdir(parents=True, exist_ok=True)
    (out / "attribution_check.json").write_text(json.dumps(res, indent=1))

    md = ["# POST-REGISTRATION: source attribution in explanations", "",
          "Plan committed before the run: docs/ATTRIBUTION_FIX_PLAN.md. No API calls; frozen code and results unchanged. "
          "Not pre-registered.", "",
          f"Code and rules unchanged during the run: {res['meta']['src_kb_unchanged']} "
          f"(git lines changed in src/ and kb/: {res['meta']['git_lines_changed_src_kb']}).", "",
          "| Plan | Writer | Sentences | Citation validity | Faithfulness | Attribution failures |", "|---|---|---|---|---|---|"]
    rows = [("Frozen plan (H12)", res["frozen_plan"])] + [(f"{k}: {v['label']}", v) for k, v in res["scenarios"].items()]
    for name, v in rows:
        for w in ("frozen", "corrected"):
            x = v[w]
            md.append(f"| {name} | {w} | {x['sentences']} | {x['citation_validity']} | {x['faithfulness']} | {x['attribution_failures']} |")
    md += ["", f"Negative test N5 (wrong regulation named): {n} wrong sentences, {rej} rejected by the attribution check.", "",
           "## Examples of failures", ""]
    for name, v in rows[:4]:
        for w in ("frozen", "corrected"):
            for e in v[w]["examples"][:1]:
                md.append(f"- {name}, {w}: {e}")
    corr = [s for s in (res["frozen_plan"]["corrected"]["examples"])]
    if not corr:
        md += ["", "## Corrected sentences (frozen plan, first anchor)", ""]
        a = dep.anchors[0]
        r = xa.write(a, starts[a.anchor_id], ctx[a.anchor_id]["inference"], evidence[a.anchor_id])
        md += [f"- {s}" for s in r.sentences if any(k in s for k in ("hard deadline", "deprecates", "non-binding"))]
    (out / "attribution_check.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
