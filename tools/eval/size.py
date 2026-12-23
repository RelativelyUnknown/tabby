#!/usr/bin/env python3
"""size.py: what a run cost in tokens and left behind in code, and how that code is divided over files. No LLM.

    python3 tools/eval/size.py DIR [--cases a,b]     per case and arm: tokens, agent cost, lines, files and their division

run.py calls `measure` after each case and stores the result in every run as `size`; summarise.py prints the means. Runs without
it are measured here from their kept folders (`run.py --keep-temp`). `kind` names are files called after a sort of code
(services.py, schemas.py) and not after a subject. A small shared errors, models or _module is not counted as one.
"""
import json, os, re, subprocess, sys, statistics as st

CODE = re.compile(r"\.(py|rs|js|ts|html|css|zig|c|h|cpp|sql)$")
TEST = re.compile(r"(^|/)tests?/|(^|/)(test_[^/]*|conftest)\.py$")
JUNK = re.compile(r"__pycache__|egg-info|\.lock$|_cache/|(^|/)\.venv/|/versions/")
KIND = re.compile(r"(^|/)(services?|schemas?|routers?|routes|utils?|helpers?|common|deps|dependencies|crud|repositor(y|ies)|handlers|managers?|views|controllers|constants)(\.py$|/)")
KEYS = ["output", "thinking", "agentUsd", "source", "tests", "files", "largest", "tiny", "folders", "kind"]


def measure(run):
    out = {"agentUsd": round((run.get("costUsd") or 0) - (run.get("judgeCostUsd") or 0), 5)}
    trace = run.get("tracePath") or ""
    try:
        for line in open(trace):
            if '"type":"result"' in line:
                u = json.loads(line).get("usage", {})
                out.update(output=u.get("output_tokens", 0), thinking=u.get("output_tokens_details", {}).get("thinking_tokens", 0))
    except (OSError, ValueError):
        return out
    cwd = os.path.join(os.path.dirname(trace), "..", "home", "cwd")
    if not os.path.isdir(os.path.join(cwd, ".git")):
        return out
    subprocess.run(["git", "add", "-A", "-N"], cwd=cwd, capture_output=True)
    num = subprocess.run(["git", "diff", "--numstat", "HEAD"], cwd=cwd, capture_output=True, text=True).stdout
    source = tests = 0
    for line in num.splitlines():
        n, _, path = line.split("\t")[:3]
        if n.isdigit() and CODE.search(path) and not JUNK.search(path):
            if TEST.search(path):
                tests += int(n)
            else:
                source += int(n)
    listed = subprocess.run(["git", "ls-files"], cwd=cwd, capture_output=True, text=True).stdout.split("\n")
    py = [p for p in listed if p.endswith(".py") and not TEST.search(p) and not JUNK.search(p) and os.path.isfile(os.path.join(cwd, p))]
    size = {p: sum(1 for l in open(os.path.join(cwd, p), errors="ignore") if l.strip()) for p in py}
    real = {p: n for p, n in size.items() if n and not p.endswith("__init__.py")}
    out.update(source=source, tests=tests, files=len(real), largest=max(real.values(), default=0), tiny=sum(n < 15 for n in real.values()),
               folders=len({os.path.dirname(p) for p in real}), kind=sum(bool(KIND.search(p)) for p in real), tree=sorted(f"{p}:{n}" for p, n in real.items()))
    return out


def mean(runs, key):
    vals = [r["size"][key] for r in runs if key in r.get("size", {})]
    return st.mean(vals) if vals else None


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    only = argv[argv.index("--cases") + 1].split(",") if "--cases" in argv else None
    print(f"{'case':40} {'arm':8} " + " ".join(f"{k:>8}" for k in KEYS))
    for name in sorted(os.listdir(argv[0])):
        if not name.endswith(".json"):
            continue
        for c in json.load(open(os.path.join(argv[0], name))).get("cases", []):
            if only and c["name"] not in only:
                continue
            for arm, runs in c["arms"].items():
                for r in runs:
                    r.setdefault("size", measure(r))
                if runs:
                    print(f"{c['name']:40} {arm:8} " + " ".join(f"{'' if mean(runs, k) is None else round(mean(runs, k), 4 if k == 'agentUsd' else 1):>8}" for k in KEYS))
                    if "--tree" in argv:
                        for r in runs:
                            print("     ", " ".join(r["size"].get("tree", [])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
