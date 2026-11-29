"""POST-REGISTRATION regression tests: explanations name the right source (docs/ATTRIBUTION_FIX_PLAN.md).

Run from rwa-quantumclock:  python -m pytest tests_postreg
Kept apart from tests/ so that the frozen suite is unchanged."""
import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from qamp import __main__ as cli, planner  # noqa: E402
from qamp.kb import load_kb  # noqa: E402
import explain_attributed as xa  # noqa: E402
import kb_scenarios as kbs  # noqa: E402
from attribution_check import all_sources  # noqa: E402

FROZEN_WRITER_SHA256 = "b1e82aee6cace5553d03642a680747fafafdf09f1f6c3965ff216daa1d035698"


def _rationales(folder=None):
    dep = cli._load(argparse.Namespace())
    kb = kbs.make_kb(folder, ())
    ctx = planner.kb_context(dep, kb)
    for a in dep.anchors:            # the rule sentences do not depend on the start quarter
        inf = ctx[a.anchor_id]["inference"]
        yield a, inf, xa.write(a, 0, inf, [])


def test_date_sentences_name_their_own_source():
    sources = all_sources()
    for _, inf, r in _rationales():
        for s in r.sentences:
            assert xa.attribution_ok(s, inf, sources), s


def test_g7_scenario_is_not_attributed_to_nist():
    for _, _, r in _rationales("S2"):
        for s in r.sentences:
            if "[R:SCN-S2-" in s:
                assert "NIST" not in s and "G7 Cyber Expert Group PQC roadmap" in s, s


def test_wrong_regulation_fails_the_check():
    sources = all_sources()
    _, inf, r = next(iter(_rationales()))
    s = next(x for x in r.sentences if "[R:NIST8547-DISALLOW]" in x)
    assert xa.attribution_ok(s, inf, sources)
    assert not xa.attribution_ok(s.replace("NIST IR 8547", "G7 Cyber Expert Group"), inf, sources)


def test_frozen_writer_unchanged():
    assert hashlib.sha256((ROOT / "src/qamp/explain.py").read_bytes()).hexdigest() == FROZEN_WRITER_SHA256
