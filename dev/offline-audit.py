"""Offline contract simulations. No real mail, profile, task or release.
HomenS.AI JobPilot, Serhii Khomenko, PolyForm Noncommercial 1.0.0.
Run from the root with Python 3.11+ and Git Bash on Windows.
"""
from pathlib import Path
import datetime as dt
import hashlib, json, os, re, shutil, subprocess, tempfile, textwrap, unicodedata, uuid, zipfile
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from urllib.parse import urlsplit, unquote

if not __debug__:
    raise RuntimeError("Run without -O")
def read(p):
    return Path(p).read_text(encoding="utf-8")
def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p, data):
    p.write_text(json.dumps(data),encoding="utf-8")
def log(*args):
    print(*args, flush=True)

files=set(subprocess.check_output(["git","ls-files","-z"]).decode().strip("\0").split("\0"))
files.update(["dev/offline-browser.cjs","dev/offline-audit.py","dev/offline-flow.py",
              "dev/offline-projection.py","dev/AUDIT-MATRIX.ru.md","dev/AUDIT.ru.md","docs/ru/prompts.html","prompts.html","docs/de/prompts.html","docs/uk/prompts.html"])
def scenario_ids(f):
    return re.findall(r"^\| (?!ID )([A-Z0-9-]+) \|",read(f),re.M)
ids=scenario_ids("ACCEPTANCE_TESTS.md")
assert len(ids)==len(set(ids))==152
for lang in ["ru","uk","de"]:
    assert set(scenario_ids("docs/"+lang+"/ACCEPTANCE_TESTS.md"))==set(ids)
assert scenario_ids("dev/AUDIT-MATRIX.ru.md")[:152]==ids
assert len(set(scenario_ids("dev/AUDIT-MATRIX.ru.md")[152:]))==65
log("152 scenarios across 4 editions, 65 historical IDs")
n=0
for f in sorted(files):
    p=Path(f)
    if p.suffix in (".md",".html"):
        source=re.sub(r'<!--.*?-->','',read(p),flags=re.S)
        for link in re.findall(r'(?:href="|src="|\]\()([^" )]+)',source):
            a=urlsplit(link)
            if a.scheme or not a.path or '{' in link: continue
            t=(p.parent/unquote(a.path)).resolve().relative_to(Path.cwd()).as_posix()
            assert t in files or Path(t).is_dir(),(p,t)
            n+=1
    if p.suffix==".json":json.loads(read(p))
    if p.suffix==".jsonl":
        for line in read(p).splitlines():json.loads(line)
log("relative paths",n,"JSON/JSONL parsed")
w=json.loads(read("examples/workspace.example.json"))
settings=json.loads(read("examples/settings.example.json"))
assert settings["mail"]["mode"]=="draft_only" and not settings["report"]["daily_email_enabled"]
assert not settings["quota"]["include_external_submissions"]
stages=w["_allowed_values"]["stage"]
for folder in [Path("."),*(Path("docs")/l for l in ("ru","de","uk"))]:
    s=read(folder/"TODO_FOR_AI.md")
    for item in ["AGENTS.md","OPERATING_REQUIREMENTS.md","DATA_CONTRACT.md","ARCHITECTURE.md"]:
        assert len(read(folder/item))>1000
    assert all("**A%d."%i in s for i in range(1,10))
    table=dict(re.findall(r"^\| " + chr(96)+r"(\w+)"+chr(96)+r" \| (A\d).*",s,re.M))
    assert [table.get(k) for k in stages[:-1]]==["A2","A3","A4","A5","A5","A7","A8"],table
    assert all(k in next(l for l in s.splitlines() if "monthly_prompt_recorded" in l) for k in ("asked","confirmed","changed","skipped"))
    assert "R04" in s
log("A1-A9: 4 playbooks, resume tables, default permissions")
rows=[json.loads(l) for l in read("examples/simulation/journal-2026-10.sample.jsonl").splitlines()]
expected=json.loads(read("examples/simulation/quota.sample.json"))
def replay(rows):
    held=set(); used=set(); seen=set(); ids=set(); pending=set(); mail={}
    for i,r in enumerate(rows,1):
        assert r["sequence"]==i and r["action_id"] not in seen
        seen.add(r["action_id"]);uuid.UUID(r["action_id"])
        for e in r["events"]:
            uuid.UUID(e["event_id"]);assert e["event_id"] not in ids;ids.add(e["event_id"])
            t=e["type"];k=e.get("send_attempt_id")
            if t=="quota_reserved":held.add(k)
            if t=="send_started" and e["quota_applies"]:
                assert k in held;pending.add(k)
            if t in ("failed_before_send","sent_verified"):pending.discard(k)
            if t in ("quota_released","quota_consumed"):held.remove(k)
            if t=="quota_consumed":used.add(e["dedup_key"])
            if t=="mail_received":mail[(e["account_id"],e["gmail_message_id"])]=e
    return len(used),len(held),pending,mail
used,held,pending,mail=replay(rows)
assert (len(rows),used,held,len(pending),44-used-held)==(expected["source_revision"],expected["used"],expected["reserved"],0,expected["remaining"])
assert sum(e["classification"]=="substantive_response" for e in mail.values())==2
for i in range(1,len(rows)+1):
    _,h,p,_=replay(rows[:i])
    assert len(p)<=h
log("journal prefixes",len(rows),"verified",used,"remaining",44-used,"incoming",len(mail))
def decision(used=43,reserved=0,uncertain=False,approved=True,account=True,previous="",target="a@example.org",daily=0,limit=1,write=True,readback=True,proof=True):
    if uncertain:return "reconcile"
    if not approved or not account:return "stop"
    if used+reserved>=44 or daily>=limit:return "limit"
    if previous.strip().casefold()==target.strip().casefold():return "duplicate"
    if not write or not readback:return "stop"
    return "verified" if proof else "uncertain"
for args,out in [
    ({},"verified"),({"used":44},"limit"),({"reserved":1},"limit"),({"daily":1},"limit"),
    ({"previous":" A@example.org "},"duplicate"),({"approved":False},"stop"),({"account":False},"stop"),
    ({"write":False},"stop"),({"readback":False},"stop"),({"proof":False},"uncertain"),
    ({"used":0,"uncertain":True},"reconcile")]:
    assert decision(**args)==out
for length in [50,51]:
    subject="e\u0301 "+"x"*(length-2)
    assert (len(unicodedata.normalize("NFC",subject))<=settings["mail"]["subject_max_unicode_characters"])==(length==50)
def scan(pages):
    messages=set()
    for page,token in pages:
        messages.update(page)
        if token is None:return len(messages),"complete"
    return len(messages),"incomplete"
assert scan([([1,2],"next"),([2,3],None)])==(3,"complete")
assert scan([([1,2],"next")])==(2,"incomplete")
log("model: 11 send decisions, NFC 50/51, pagination + dedup")
def prepare(answer,plan):
    if answer not in ("confirmed","changed"):return "wait"
    return "eligible for send checks" if plan else "draft"
assert [prepare(a,False) for a in ("asked","skipped","changed","confirmed")]==["wait","wait","draft","draft"]
assert prepare("confirmed",True)=="eligible for send checks"
days=[dt.date(2026,12,i) for i in range(1,32)]
allowed=[d for d in days if d.isoweekday()<6 and d.day not in (24,25)]
for cadence,series in {
    "immediate":allowed[:1],"allowed_workdays":allowed,"selected_weekdays":[d for d in allowed if d.isoweekday()==1],
    "every_second_allowed_workday":allowed[::2],"every_n_calendar_days":[d for d in days[::3] if d in allowed],
    "every_n_allowed_workdays":allowed[::3],"on_request":[]}.items():
    assert cadence in read("DATA_CONTRACT.md") and all(d in allowed for d in series)
    log(cadence,[d.day for d in series])

with tempfile.TemporaryDirectory(prefix="jp-offline-") as tmp:
    root=Path(tmp)
    workspace=root/"workspace.json"
    for stage in stages:
        w.update(stage=stage,run_id=str(uuid.uuid4()))
        save(workspace,w)
        assert json.loads(read(workspace))["stage"]==stage
    lock=root/"writer.lock"; barrier=Barrier(2)
    def attempt(num):
        barrier.wait()
        try:
            with lock.open("x") as f:f.write(str(num))
            return True
        except FileExistsError:return False
    with ThreadPoolExecutor(2) as pool:
        assert sum(pool.map(attempt,[1,2]))==1
    journal=root/"transactions-2026-10.jsonl"
    part=root/"transactions-2026-10-p2.jsonl"
    for i in range(1,502):
        if i==501:closed=digest(journal)
        with (journal if i<=500 else part).open("a") as f:
            f.write(json.dumps({"sequence":i,"action_id":str(uuid.uuid4())})+"\n")
    assert closed==digest(journal)
    assert [json.loads(l)["sequence"] for l in (read(journal)+read(part)).splitlines()]==list(range(1,502))
    before=part.read_bytes()
    with part.open("ab") as f:f.write(b'{"sequence":')
    try:json.loads(read(part).splitlines()[-1])
    except json.JSONDecodeError:assert part.read_bytes().startswith(before)
    else:raise AssertionError("truncation")
    fixture=Path("examples/simulation/journal-2026-10.sample.jsonl")
    backup=root/"archive.zip"
    with zipfile.ZipFile(backup,"w") as z:z.write(fixture,"journal.jsonl")
    with zipfile.ZipFile(backup) as z:z.extractall(root/"restored")
    restored=root/"restored/journal.jsonl"
    assert digest(restored)==digest(fixture)
    assert replay([json.loads(l) for l in read(restored).splitlines()])==replay(rows)
    restored.write_bytes(b"damaged")
    assert digest(restored)!=digest(fixture)
    log("8 states, 2 simultaneous writers, 500+1 lines, truncation, restore + damage")
    bash=Path(os.environ.get("ProgramFiles",""))/"Git/bin/bash.exe"
    shell=str(bash) if bash.exists() else "bash"
    def run(script,cwd):
        return subprocess.run([shell,"--noprofile","--norc","-c",script],cwd=cwd,
            env={**os.environ,"GITHUB_ENV":"test-env","GIT_CONFIG_GLOBAL":os.devnull},
            capture_output=True,encoding="utf8",errors="replace")
    repo=root/"gate";repo.mkdir()
    def git(*args):
        subprocess.run(["git","-C",str(repo),*args],check=True,capture_output=True)
    git("init","-q")
    for f in files:
        dest=repo/f;dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(f,dest)
    git("add","-f",".")
    gate=textwrap.dedent(read(".github/workflows/privacy-gate.yml").split("run: |\n",1)[1])
    result=run(gate,repo)
    assert result.returncode==0,(result.stdout,result.stderr)
    for f,body,reason in [("Local_Data/Put_Here/cv.docx","DEMO","Personal materials"),("sample.txt","ghp_"+"X"*36,"GitHub token"),("persons/test/note.txt","DEMO","Private paths")]:
        p=repo/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(body)
        git("add","-f",f)
        result=run(gate,repo)
        assert result.returncode==1 and reason in result.stdout,(result.stdout,result.stderr)
        git("rm","-q","-f","--",f)
    log("privacy workflow clean + 3 rejected fixtures")
    release=read(".github/workflows/release.yml")
    code=textwrap.dedent(release.split("Validate the changelog version",1)[1].split("run: |\n",1)[1].split("      - name:",1)[0])
    assert "git push" not in code and "gh release" not in code
    src=read("CHANGELOG.md")
    for prefix,ok in [("",True),("## bad\n",False),("## 0.1.0\n",False),("## "+read("VERSION").strip()+"\n",False),("## 99.0.0\n",True)]:
        (repo/"CHANGELOG.md").write_bytes((prefix+src).encode())
        result=run(code,repo)
        assert (result.returncode==0)==ok,(prefix,result.stdout,result.stderr)
    log("release version validation 5 cases")
log("PASS offline checks")
