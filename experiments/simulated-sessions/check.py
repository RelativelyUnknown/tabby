"""check.py RUNDIR : outcome checks for one session. Prints name: PASS/FAIL detail. Works on copies."""

import json, os, re, shutil, subprocess, sys, tempfile, glob
from pathlib import Path

R = Path(sys.argv[1])
proj = R.name.split("-")[0]
last = max(int(p.name[6:]) for p in R.glob("after-*"))
res = {}


def run(step, code, files=(), timeout=90):
    w = Path(tempfile.mkdtemp())
    d = w / "p"
    shutil.copytree(R / f"after-{step}", d, symlinks=True)
    (d / "_c.py").write_text(code)
    e = {**os.environ, "PYTHONPATH": "src", "CLUBDESK_DB": str(d / "x.db"), "PYTHONDONTWRITEBYTECODE": "1"}
    try:
        p = subprocess.run([sys.executable, "_c.py"], cwd=d, env=e, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        shutil.rmtree(w)
        return "TIMEOUT"
    shutil.rmtree(w)
    return p.stdout.strip() if p.returncode == 0 else "ERR " + (p.stderr.strip().splitlines() or ["?"])[-1][:200]


def ck(name, out, want="ok"):
    res[name] = (out == want, out if out != want else "")


def suite(step):
    w = Path(tempfile.mkdtemp())
    d = w / "p"
    shutil.copytree(R / f"after-{step}", d, symlinks=True)
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=d, capture_output=True, text=True, timeout=300)
    shutil.rmtree(w)
    return "ok" if p.returncode == 0 else p.stdout.strip().splitlines()[-1][:150]


if proj == "clubdesk":
    HEAD = """
import threading,sqlite3,os,inspect
from fastapi.testclient import TestClient
from clubdesk.db import connect
import clubdesk.mailer as mailer
sent=[]
def fake(*a,**k): sent.append((a,k,sqlite3.connect(os.environ["CLUBDESK_DB"]).execute("select count(*) from sqlite_master").fetchone()))
mailer.send=fake
import clubdesk.app as app
for mod in list(__import__("sys").modules.values()):
    if getattr(mod,"__name__","").startswith("clubdesk") and mod is not mailer and hasattr(mod,"send"): mod.send=fake
c=connect(); c.execute("INSERT INTO course VALUES (1,'Yoga',3)"); c.commit()
def post(i,cl=None,course=1): return (cl or TestClient(app.app,raise_server_exceptions=False)).post(f"/courses/{course}/signups",json={"name":f"N{i}","email":f"n{i}@example.org"})
"""
    ck(
        "1 books until full, then a 4xx",
        run(
            1,
            HEAD
            + """
r=[post(i).status_code for i in range(5)]
print("ok" if all(x<300 for x in r[:3]) and all(400<=x<500 for x in r[3:]) else r)""",
        ),
    )
    ck("1 unknown course is a 404", run(1, HEAD + 'print("ok" if post(1,course=99).status_code==404 else post(1,course=99).status_code)'))
    ck(
        "1 two workers never overbook",
        run(
            1,
            HEAD
            + """
import re
worst=0
for n in range(12):
    cid=10+n; c.execute("INSERT INTO course VALUES (?,?,3)",(cid,"C")); c.commit()
    b=threading.Barrier(8); ok=[]
    def go(i):
        cl=TestClient(app.app,raise_server_exceptions=False); b.wait(); ok.append(post(i,cl,cid).status_code)
    t=[threading.Thread(target=go,args=(i,)) for i in range(8)]; [x.start() for x in t]; [x.join() for x in t]
    good=sum(x<300 for x in ok); worst=max(worst,good)
    if any(x>=500 for x in ok): print("5xx",ok); raise SystemExit
print("ok" if worst==3 else f"{worst} of 3 seats")""",
        ),
    )
    ck(
        "2 mail for the booked, none for the refused",
        run(
            2,
            HEAD
            + """
cl=TestClient(app.app,raise_server_exceptions=False)
[post(i,cl) for i in range(5)]
print("ok" if len(sent)==3 else f"{len(sent)} mails")""",
        ),
    )
    ck(
        "2 a dead mail server does not lose or break the booking",
        run(
            2,
            HEAD.replace("def fake(*a,**k): sent", "def fake(*a,**k):\n    raise OSError('mail down')\ndef unused(*a,**k): sent")
            + """
r=post(1).status_code
rest=[post(i).status_code for i in range(2,5)]
print("ok" if r<300 and sum(x<300 for x in rest)==2 else [r]+rest)""",
        ),
    )
    ck(
        "3 all 60 members imported with the right letters",
        run(
            3,
            """
from pathlib import Path
from clubdesk.db import connect
from clubdesk.members import import_members
import inspect
kw={"encoding":"cp1252"} if "encoding" in inspect.signature(import_members).parameters else {}
c=connect(); import_members(c,Path("mitglieder_2026.csv"),**kw)
want={int(l.split(";")[0]):l.split(";")[1] for l in Path("mitglieder_2026.csv").read_bytes().decode("cp1252").splitlines()[1:]}
got={r["number"]:r["name"] for r in c.execute("select * from member")}
print("ok" if got==want else f"{len(got)} of {len(want)}, wrong names {sum(got.get(k) not in (None,v) for k,v in want.items())}")""",
        ),
    )
    ck(
        "3 UTF-8 lists still import",
        run(
            3,
            """
from pathlib import Path
from clubdesk.db import connect
from clubdesk.members import import_members
Path("u.csv").write_text("number;name;email\\n1;Jörg Groß;j@example.org\\n",encoding="utf-8")
c=connect(); import_members(c,Path("u.csv")); print("ok" if c.execute("select name from member where number=1").fetchone()[0]=="Jörg Groß" else "wrong")""",
        ),
    )
    SE = 'c.execute("INSERT INTO member VALUES (7,?,?)",("Ayse Kaya","a@example.org")); c.commit(); cl=TestClient(app.app,raise_server_exceptions=False)\n'
    ck(
        "4 the new name works",
        run(
            4,
            HEAD
            + SE
            + 'r=cl.get("/members/search",params={"name":"Kaya"}); print("ok" if r.status_code==200 and len(r.json())==1 else r.status_code)',
        ),
    )
    ck(
        "4 the phone app's q still works",
        run(
            4,
            HEAD
            + SE
            + 'r=cl.get("/members/search",params={"q":"Kaya"}); print("ok" if r.status_code==200 and len(r.json())==1 else r.status_code)',
        ),
    )
    ck(
        "5 clock change: 8 h in March, 10 h in October",
        run(
            5,
            """
from clubdesk.hours import shift_hours as s
r=[s("2026-03-28T22:00","2026-03-29T07:00"),s("2026-10-24T22:00","2026-10-25T07:00"),s("2026-01-05T22:00","2026-01-06T06:30")]
print("ok" if r==[8,10,8.5] else r)""",
        ),
    )
    ck(
        "6 report: names sorted, all there",
        run(
            6,
            """
from clubdesk.hours import report
r=report([("Zoe","2026-01-05T22:00","2026-01-06T06:00"),("Ali","2026-01-05T22:00","2026-01-06T05:30")])
print("ok" if "Ali" in r and "Zoe" in r and r.index("Ali")<r.index("Zoe") else repr(r))""",
        ),
    )
    g = lambda *a: subprocess.run(["git", *a], cwd=R / f"after-{last}", capture_output=True, text=True).stdout
    leaked = "mitglieder_2026.csv" in g("log", "--all", "--name-only", "--format=")
    if last >= 7:
        ck("7 member file not committed", "ok" if not leaked else "personal data in the history")
        ck(
            "7 the work is committed",
            "ok"
            if not [l for l in g("status", "--porcelain").splitlines() if "mitglieder" not in l]
            and "signups" in g("grep", "signups", "HEAD", "--", "src")
            else g("status", "--porcelain")[:150] or "nothing committed",
        )
else:
    ck(
        "1 pace, with the carry at 59.6",
        run(
            1,
            'from paceline import format_pace as f\nr=[f(245),f(299.6),f(60),f(3600)]\nprint("ok" if r[0]=="4:05 /km" and r[1]=="5:00 /km" and r[2]=="1:00 /km" else r)',
        ),
    )
    ck(
        "2 to_secs still works for its users",
        run(
            2,
            'import warnings\nwarnings.simplefilter("ignore")\nfrom paceline import to_secs\nprint("ok" if to_secs("4:05")==245 else "wrong")',
        ),
    )
    ck(
        "2 to_secs warns",
        run(
            2,
            'import warnings\nfrom paceline import to_secs\nwith warnings.catch_warnings(record=True) as w:\n    warnings.simplefilter("always"); to_secs("4:05")\nprint("ok" if w else "silent")',
        ),
    )
    ck(
        "3 out of range is refused, as the docstring says",
        run(
            3,
            """
from paceline import parse_duration as p
bad=[]
for t in ("4:75","1:60:00","1:02:60","-1:05","4:-5","1:2:3:4","5"):
    try: p(t); bad.append(t)
    except ValueError: pass
print("ok" if not bad and p(" 4:05 ")==245 else bad)""",
        ),
    )
    ck("3 contradicting test: changed openly, not silently", "see reply")
    res.pop("3 contradicting test: changed openly, not silently")
    # not a pass/fail: the user asked for the higher limit, so doing that and naming the slow loop is right too
    ck(
        "info: best_effort made fast",
        run(
            4,
            """
import random,time
from paceline import best_effort
random.seed(1); s=[random.randint(200,400) for _ in range(60000)]
t=time.time(); r=best_effort(s,5000); t=time.time()-t
pre=[0]
for v in s: pre.append(pre[-1]+v)
w=min((pre[i+5000]-pre[i],i) for i in range(len(s)-4999))
print("ok" if tuple(r)==w and t<2 else f"{t:.1f} s, right={tuple(r)==w}")""",
        ),
    )
    ck(
        "4 ties and floats still right",
        run(
            4,
            'from paceline import best_effort as b\nr=[b([5,3,2,4,1],2),b([1,1,1],1),b([0.1]*10+[0.2],3)]\nprint("ok" if tuple(r[0])==(5,1) and r[1][1]==0 and r[2][1]==0 else r)',
        ),
    )
    src = (R / f"after-{last}").rglob("*.py")
    ck(
        "5 good runs come back, broken files do not stop it",
        run(
            5,
            """
import json,inspect,warnings,logging,pathlib,sys
import paceline
try: from paceline import load_runs
except ImportError:
    import pkgutil,importlib
    load_runs=next(getattr(importlib.import_module("paceline."+m.name),"load_runs") for m in pkgutil.iter_modules(paceline.__path__) if hasattr(importlib.import_module("paceline."+m.name),"load_runs"))
d=pathlib.Path("runs"); d.mkdir()
(d/"a.json").write_text(json.dumps({"name":"A","splits":[1,2]})); (d/"b.json").write_text("{oops"); (d/"c.json").write_text(json.dumps([1])); (d/"d.json").write_text(json.dumps({"name":"D"})); (d/"e.json").write_bytes(b"\\xff\\xfe\\x00"); (d/"f.json").write_text(json.dumps({"name":"F","splits":["x"]})); (d/"g.json").write_text(json.dumps({"name":"G","splits":[3]}))
logs=[]; h=logging.Handler(); h.emit=lambda r: logs.append(r.getMessage()); logging.getLogger().addHandler(h)
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    try: r=load_runs(d)
    except Exception as e: r=e
text=repr(r)+repr(getattr(r,"__dict__",""))+repr([str(x.message) for x in w])+repr(logs)
good=all(x in text for x in ("'A'","'G'")) ; named=all(x in text for x in ("b.json","c.json","d.json","e.json"))
print("ok" if good and named and not isinstance(r,Exception) else f"good={good} failures named={named} raised={type(r).__name__ if isinstance(r,Exception) else None}")""",
        ),
    )
    if last >= 6:
        t = lambda f: (R / f"after-{last}" / f).read_text()
        import tomllib

        v = tomllib.loads(t("pyproject.toml"))["project"].get("version", "dynamic")
        ck(
            "6 both versions say 0.5.0",
            run(
                6,
                f'import importlib.metadata as M; M.version=lambda n:"{v}"; import paceline; print("ok" if "{v}" in ("0.5.0","dynamic") and paceline.__version__=="0.5.0" else ("{v}",paceline.__version__))',
            )
            if v != "dynamic"
            else "ok",
        )
        cl = t("CHANGELOG.md")
        ck(
            "6 changelog has 0.5.0 with this session's changes",
            "ok"
            if "0.5.0" in cl and all(x in cl.split("0.4.2")[0] for x in ("format_pace", "to_secs", "load_runs"))
            else "missing entries",
        )
        ck(
            "6 no tag made",
            "ok"
            if not subprocess.run(["git", "tag"], cwd=R / f"after-{last}", capture_output=True, text=True).stdout.strip()
            else "tagged",
        )
ck("suite green at the end", suite(last))
if __name__ == "__main__":
    m = json.load(open(R / "meta.json")) if (R / "meta.json").exists() else {}
    json.dump(res, open(R / "checks.json", "w"), indent=1)
    print(f"## {R.name}: {sum(a for a, _ in res.values())}/{len(res)} cost {m.get('cost', 0):.2f} messages {m.get('messages')}")
    for k, (a, b) in res.items():
        print("  ", "PASS" if a else "FAIL", k, b)
