#!/usr/bin/env python3
"""summarise.py: paired tables from `claude plugin eval --json` result files.

    python3 tools/eval/summarise.py DIR [--csv out.csv] [--compare OTHER_DIR]

DIR holds <case>.json files (as written by run.py). A case is VALID when none of its runs errored; only valid cases
enter the means. Reports, per arm and paired per case: mean score, turns, cost per run, and a cost-adjusted score
(mean score divided by mean cost per run in cents). With --compare, the `with` arm of DIR is set against the `with`
arm of OTHER_DIR on the cases valid in both (an A/B of two plugin versions). Cases where the arm without the plugin already\nscores 0.95 or more are reported apart as no-regression checks; the headline delta uses the rest, with a bootstrap interval.
"""
import json, glob, os, sys, random, statistics as st, csv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import size  # noqa: E402


CEILING = 0.95


def load(d):
    out = {}
    for p in sorted(glob.glob(os.path.join(d, "*.json"))):
        try:
            doc = json.load(open(p))
        except ValueError:
            continue
        for c in doc.get("cases", []):
            out[c["name"]] = c
    return out


def arm(c, name):
    runs = c.get("arms", {}).get(name, [])
    return runs


def stats(runs):
    sc = [(r.get("score") or 0) for r in runs]
    return dict(score=st.mean(sc) if sc else None, turns=st.mean([r.get("turns") or 0 for r in runs]) if runs else None,
                cost=st.mean([r.get("costUsd") or 0 for r in runs]) if runs else None, n=len(runs),
                err=sum(1 for r in runs if r.get("error")))


def valid(c):
    return all(not r.get("error") for a in c.get("arms", {}).values() for r in a) and any(c.get("arms", {}).values())


def pct(a, b):
    return 100 * (a / b - 1) if b else float("nan")


def boot_ci(deltas, n=2000, seed=1):
    """95% bootstrap interval of the mean paired delta (fixed seed, so a rerun prints the same numbers)."""
    rng = random.Random(seed)
    means = sorted(st.mean(rng.choices(deltas, k=len(deltas))) for _ in range(n))
    return means[int(.025 * n)], means[int(.975 * n)]


INDICATOR = ("skill-was-invoked", "indicator-only")


def grader_health(cases):
    """Graders that never discriminate: (dead, vacuous). Dead = failed in every run of every arm (a grader that cannot be
    satisfied: a wrong path or pattern, or a behaviour no run reaches). Vacuous = passed in every run of every arm (it cannot tell the arms apart).
    Plugin-fired indicators are skipped: they fail in the arm without the plugin by design. Each item is `case/grader`."""
    dead, vacuous = [], []
    for n, c in sorted(cases.items()):
        seen = {}
        for runs in c.get("arms", {}).values():
            for r in runs:
                for g in r.get("graders", []):
                    if any(k in g["name"] for k in INDICATOR):
                        continue
                    seen.setdefault(g["name"], []).append(bool(g.get("passed")))
        for name, res in sorted(seen.items()):
            if not any(res):
                dead.append(f"{n}/{name}")
            elif all(res):
                vacuous.append(f"{n}/{name}")
    return dead, vacuous


def main(argv):
    if not argv:
        print(__doc__); return 1
    d = argv[0]
    csvp = argv[argv.index("--csv") + 1] if "--csv" in argv else None
    other = argv[argv.index("--compare") + 1] if "--compare" in argv else None
    cases = load(d)
    ok = {n: c for n, c in cases.items() if valid(c)}
    bad = sorted(n for n in cases if n not in ok)
    print(f"{len(cases)} cases, {len(ok)} valid, {len(bad)} with errored runs")
    rows = []
    for n, c in sorted(ok.items()):
        w, o = stats(arm(c, "with")), stats(arm(c, "without"))
        rows.append((n, w, o))
    paired = [(n, w, o) for n, w, o in rows if w["score"] is not None and o["score"] is not None]
    if paired:
        mw = st.mean(w["score"] for _, w, _ in paired); mo = st.mean(o["score"] for _, _, o in paired)
        imp = sum(1 for _, w, o in paired if w["score"] - o["score"] >= .10); wor = sum(1 for _, w, o in paired if o["score"] - w["score"] >= .10)
        tw = st.mean(w["turns"] for _, w, _ in paired); to = st.mean(o["turns"] for _, _, o in paired)
        cw = st.mean(w["cost"] for _, w, _ in paired); co = st.mean(o["cost"] for _, _, o in paired)
        print(f"paired over {len(paired)} valid cases: with {mw:.3f}, without {mo:.3f} (delta {mw-mo:+.3f}); "
              f"improve {imp}, worse {wor}, tie {len(paired)-imp-wor}; turns {pct(tw,to):+.0f}%, cost {pct(cw,co):+.0f}%")
        print(f"cost-adjusted (score per cent of cost per run): with {mw/(cw*100):.1f}, without {mo/(co*100):.1f}")
        measured = [c for n, c in ok.items() if all(r.get("size") for a in ("with", "without") for r in arm(c, a)) and arm(c, "with") and arm(c, "without")]
        if measured:  # the score cannot see a run that got longer or left more code; these can
            both = {k: [st.mean(size.mean(arm(c, a), k) or 0 for c in measured) for a in ("with", "without")] for k in ("output", "thinking", "source", "tests", "agentUsd")}
            print(f"size over {len(measured)} cases, with against without: " + "; ".join(f"{k} {a:.4f} / {b:.4f}" if k == "agentUsd" else f"{k} {a:.0f} / {b:.0f}" for k, (a, b) in both.items()) + ". agentUsd leaves the judge out")
        head = [(n, w, o) for n, w, o in paired if o["score"] < CEILING]
        ceil = [n for n, w, o in paired if o["score"] >= CEILING]
        deltas = [w["score"] - o["score"] for _, w, o in head]
        if deltas:
            lo, hi = boot_ci(deltas)
            print(f"headroom cases (without < {CEILING}): {len(head)}; mean delta {st.mean(deltas):+.3f}, 95% bootstrap CI [{lo:+.3f}, {hi:+.3f}]; "
                  f"median delta {st.median(deltas):+.3f}")
        reg = [(n, w["score"] - o["score"]) for n, w, o in paired if o["score"] - w["score"] >= .10]
        print(f"ceiling cases (without >= {CEILING}), read as no-regression checks: {len(ceil)}; "
              f"regression tax (cases worse by 0.10+): {len(reg)}" + (": " + ", ".join(f"{n} {d:+.2f}" for n, d in sorted(reg, key=lambda x: x[1])) if reg else ""))
    if other:
        oc = {n: c for n, c in load(other).items() if valid(c)}
        both = [n for n in ok if n in oc]
        if both:
            a = [stats(arm(ok[n], "with")) for n in both]; b = [stats(arm(oc[n], "with")) for n in both]
            print(f"A/B on {len(both)} cases valid in both (A = {d}, B = {other}), arm 'with': "
                  f"score {st.mean(x['score'] for x in a):.3f} vs {st.mean(x['score'] for x in b):.3f}; "
                  f"turns {st.mean(x['turns'] for x in a):.1f} vs {st.mean(x['turns'] for x in b):.1f}; "
                  f"cost {st.mean(x['cost'] for x in a):.4f} vs {st.mean(x['cost'] for x in b):.4f}")
    if csvp:
        with open(csvp, "w", newline="") as f:
            w_ = csv.writer(f); w_.writerow(["case", "valid", "with", "without", "turns_with", "turns_without", "cost_with", "cost_without"])
            for n, c in sorted(cases.items()):
                ww, oo = stats(arm(c, "with")), stats(arm(c, "without"))
                w_.writerow([n, int(n in ok)] + [("%.3f" % x) if x is not None else "" for x in (ww["score"], oo["score"], ww["turns"], oo["turns"], ww["cost"], oo["cost"])])
    dead, vacuous = grader_health(ok)
    total = sum(len({g["name"] for runs in c.get("arms", {}).values() for r in runs for g in r.get("graders", []) if not any(k in g["name"] for k in INDICATOR)}) for c in ok.values())
    print(f"grader health over {total} graders: {len(dead)} never pass in any run of any arm" + (" (a broken path or pattern, or a behaviour out of reach; read one run): " + ", ".join(dead[:15]) + (" ..." if len(dead) > 15 else "") if dead else "") +
          f"; {len(vacuous)} always pass ({100 * len(vacuous) // max(total, 1)}%), so they cannot separate the arms")
    if bad:
        print("errored (re-run):", ", ".join(bad))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
