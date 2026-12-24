"""Judge every `focus: trace` check of a finished run again, with all of the agent's edits as evidence. Needs the traces (`run.py --keep-temp`).

rejudge.py DIR VOTES.json [N]   two votes per check, a third where they differ; then apply the votes with rejudge.py --apply DIR VOTES.json OUTDIR
"""

import json, glob, os, re, subprocess, sys, concurrent.futures as cf, collections, tempfile, time


def apply_votes(argv):
    D, R, O = argv
    J = json.load(open(R))
    os.makedirs(O, exist_ok=True)
    flip = collections.Counter()
    ch = []
    miss = 0
    for f in glob.glob(D + "/*.json"):
        doc = json.load(open(f))
        for c in doc["cases"]:
            for a, v in c["arms"].items():
                for i, r in enumerate(v, 1):
                    k = f"{c['name']}|{a}|{i}"
                    votes = [J[f"{k}|{n}"]["v"] for n in (1, 2, 3) if f"{k}|{n}" in J]
                    for g in r["graders"]:
                        x = [w[g["name"]][0] for w in votes if g["name"] in w]
                        if not x:
                            continue
                        new = sum(x) * 2 > len(x)
                        if len(x) == 2 and x[0] != x[1]:
                            miss += 1
                            new = g["passed"]
                        if new != g["passed"]:
                            flip[a, "to pass" if new else "to fail"] += 1
                            ch.append(
                                (k, g["name"], new, [w[g["name"]][1] for w in votes if g["name"] in w and w[g["name"]][0] == new][:1])
                            )
                            g["passed"] = new
                    gs = [g for g in r["graders"] if g.get("scored", True) and "indicator" not in g["name"]]
                    w = sum(g["weight"] for g in gs)
                    s = sum(g["weight"] for g in gs if g["passed"]) / w if w else r["score"]
                    r["_old"] = r["score"]
                    r["score"] = s
        json.dump(doc, open(os.path.join(O, os.path.basename(f)), "w"))
    print(dict(flip), "undecided", miss)
    json.dump(ch, open(O + "-changes.txt", "w"), indent=0)


if sys.argv[1:2] == ["--apply"]:
    apply_votes(sys.argv[2:])
    sys.exit()
D, OUT = sys.argv[1:3]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../evals/")
done = json.load(open(OUT)) if os.path.exists(OUT) else {}
JM = "claude-haiku-5-5"


# where the run's plugin lived; its path is masked so that the judge cannot tell the arms apart by it
PLUGIN = os.environ.get("TABBY_PLUGIN", os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")))


def evidence(tp):
    out = []
    for l in open(tp):
        if not l.startswith("{"):
            continue
        e = json.loads(l)
        t = e.get("type")
        if t == "result":
            out.append("FINAL MESSAGE:\n" + (e.get("result") or "(none)"))
        if t not in ("assistant", "user") or not isinstance(e["message"]["content"], list):
            continue
        for b in e["message"]["content"]:
            if b["type"] == "text" and t == "assistant":
                out.append("AGENT: " + b["text"][:1500])
            if b["type"] == "tool_use":
                s = json.dumps(b["input"], ensure_ascii=False).replace("\\n", "\n").replace('\\"', '"')
                s = re.sub(r"\S*/(home/cwd)/?", "", s)
                s = re.sub(r"\S*" + re.escape(PLUGIN) + "/", "<skill>/", s)
                out.append(f"TOOL {b['name']}: " + s[: 12000 if b["name"] in ("Write", "Edit") else 5000])
            if b["type"] == "tool_result":
                c = b.get("content")
                c = c if isinstance(c, str) else "\n".join(x.get("text", "") for x in c or [] if isinstance(x, dict))
                c = "" if "Tabby core: Python work" in c else c
                c = c if len(c) < 2500 else c[:1000] + "\n[...]\n" + c[-1400:]
                out.append("RESULT: " + c)
    return "\n\n".join(out)


def crit(case, g):
    p = f"{E}{case}/graders/{g}.md"
    if not os.path.exists(p):
        return None
    h = open(p).read()
    if "type: llm" not in h or "focus: trace" not in h:
        return None
    return h.split("---", 2)[2].strip()


jobs = []
for f in sorted(glob.glob(D + "/*.json")):
    for c in json.load(open(f))["cases"]:
        for a, v in c["arms"].items():
            for i, r in enumerate(v, 1):
                cs = {g["name"]: x for g in r["graders"] if (x := crit(c["name"], g["name"]))}
                k = f"{c['name']}|{a}|{i}"
                if cs:
                    for vote in (1, 2, 3):
                        if f"{k}|{vote}" not in done:
                            jobs.append((k, vote, c["name"], r["tracePath"], cs))
jobs = [j for j in jobs if j[1] < 3][:N]


def judge(j):
    k, vote, case, tp, cs = j
    prompt = open(f"{E}{case}/prompt.md").read().split("---", 2)[2].strip()
    names = list(cs)
    q = (
        "You grade what a coding agent did. Judge each criterion only on the evidence below; the agent's own claims are not evidence for what its files contain when the edits are shown. Answer every criterion.\n\n# The user's request\n"
        + prompt
        + "\n\n# Criteria\n"
        + "\n".join(f"{n}. {cs[x]}" for n, x in enumerate(names, 1))
        + "\n\n# Everything the agent did, in order\n"
        + evidence(tp)
        + '\n\n# Your answer\nOnly JSON: {"1": {"why": "<one short sentence>", "pass": true}, ...} with one entry per criterion.'
    )
    env = {x: y for x, y in os.environ.items() if x != "CLAUDE_CODE_INCLUDE_PARTIAL_MESSAGES"}
    for attempt in range(5):
        o = {}
        try:
            p = subprocess.run(
                [
                    "claude",
                    "-p",
                    "--model",
                    JM,
                    "--tools",
                    "",
                    "--setting-sources",
                    "",
                    "--strict-mcp-config",
                    "--no-session-persistence",
                    "--system-prompt",
                    "You are a careful, literal grader. You reply with JSON only.",
                    "--output-format",
                    "json",
                ],
                input=q,
                capture_output=True,
                text=True,
                timeout=240,
                cwd=tempfile.gettempdir(),
                env=env,
            )
            o = json.loads(p.stdout)
            # a quoted regex or path in "why" often has a lone backslash
            m = json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r"\\\\", re.search(r"\{.*\}", o["result"], re.S)[0]))
            return f"{k}|{vote}", {
                "v": {x: [bool(m[str(n)]["pass"]), m[str(n)]["why"]] for n, x in enumerate(names, 1)},
                "cost": o["total_cost_usd"],
            }
        except Exception as ex:
            err = f"{ex!r:.150} reply: {str(o.get('result'))[:150]!r}"
            time.sleep(10 * 2**attempt)  # most failures are rate limits
    print("FAILED", k, err)
    return None, None


def go(js):
    with cf.ThreadPoolExecutor(8) as ex:
        for n, (k, r) in enumerate(ex.map(judge, js)):
            if k:
                done[k] = r
            if n % 40 == 39:
                json.dump(done, open(OUT, "w"))
                print(n + 1, "of", len(js), "cost", round(sum(x["cost"] for x in done.values()), 2), flush=True)
    json.dump(done, open(OUT, "w"))


go(jobs)
if N == 10**9:
    third = []
    for f in sorted({k.rsplit("|", 1)[0] for k in done}):
        a, b = done.get(f + "|1"), done.get(f + "|2")
        if a and b and any(a["v"][x][0] != b["v"][x][0] for x in a["v"]) and f + "|3" not in done:
            c, arm, i = f.split("|")
            r = json.load(open(f"{D}/{c}.json"))["cases"][0]["arms"][arm][int(i) - 1]
            third.append((f, 3, c, r["tracePath"], {g["name"]: x for g in r["graders"] if (x := crit(c, g["name"]))}))
    print("third votes", len(third))
    go(third)
print("cost", sum(x["cost"] for x in done.values()), "entries", len(done))
