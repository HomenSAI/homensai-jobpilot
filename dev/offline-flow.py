"""Synthetic dialogue and file lifecycle model, no network or agent API.
Serhii Khomenko / HomenS.AI JobPilot. PolyForm Noncommercial 1.0.0.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from collections import Counter
import json, re, uuid, shutil, zipfile

def read(f):
    return Path(f).read_text(encoding="utf8")

def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(data if isinstance(data,str) else json.dumps(data,ensure_ascii=False),encoding="utf8")

def clean(x):
    if not isinstance(x,dict):return x
    return {k:clean(v) for k,v in x.items() if not k.startswith("_") and k!="example_only"}

def checksum(p):
    return sha256(p.read_bytes()).hexdigest()

if not __debug__:raise RuntimeError("Run without -O")
prompts=re.findall(r'<pre tabindex="0">(.*?)</pre>',read("docs/ru/prompts.html"),re.S)
assert len(prompts)==24 and all("AGENTS.md" in p and "TODO_FOR_AI.md" in p for p in prompts)
# Part D: compare the actual copyable commands with the corresponding playbooks.
# The examples below are a reference model, not an execution of an LLM.
ids="exclusions safety fit availability verify queue today followup rejections star interview diagnose".split()
for folder in [Path("."),*(Path("docs")/l for l in ("ru","de","uk"))]:
    page=read(folder/"prompts.html")
    guide=read(folder/"TODO_FOR_AI.md")
    assert len(set(re.findall(r'<details id="([^"]+)"',page)))==23
    assert "TODO_FOR_AI.md" in page.split("</pre>",1)[0]
    for i,slug in enumerate(ids,1):
        block=page.split('<details id="'+slug+'">',1)[1].split('</details>',1)[0]
        title=block.split("</summary>")[0].split("<summary>")[1]
        rule=guide.split("### "+str(i)+". "+title+"\n\n",1)[1].split("\n",1)[0]
        assert rule and rule in block and "AGENTS.md" in block and "TODO_FOR_AI.md" in block
def fit(requirements):
    known=[v for v in requirements.values() if v is not None]
    return (round(100*sum(known)/(2*len(known))) if known else None,len(known),len(requirements))
assert fit({"experience":2,"language":1,"licence":None})==(75,2,3)
assert fit({"mandatory":None})==(None,0,1)
assert fit({"shift":0,"skills":2})==(50,2,2)
assert fit({})==(None,0,0)
def review(excluded=False,risk=False,source="open",changed=False,verified=True):
    if excluded or risk or source=="closed":return "hold"
    if source!="open" or not verified:return "check"
    if changed:return "new approval"
    return "reviewed"
assert review(excluded=True)=="hold" and review(risk=True)=="hold"
assert review(source="closed")=="hold" and review(source=None)=="check"
assert review(changed=True)=="new approval" and review(verified=False)=="check"
def remind(sent,complete,waited,events):
    return sent and complete and waited and not set(events).intersection({"reply","bounce","rejection","reminder","stop"})
assert remind(True,True,True,[])
for event in ["reply","bounce","rejection","reminder","stop"]:
    assert not remind(True,True,True,[event])
assert not remind(True,False,True,[]) and not remind(False,True,True,[]) and not remind(True,True,False,[])
responses=[("a","rejected_no_reason"),("a","rejected_no_reason"),("b","rejected_vacancy_unavailable"),
           ("c","email_not_found"),("d","sent_waiting")]
assert {k for k,s in responses if s.startswith("rejected_")}=={"a","b"}
print("Part D: 48 playbook/command pairs, fit, eligibility, follow-up and rejection models PASS")
script=read("TODO_FOR_AI.md")
resume=dict(re.findall(r"^\| \x60(\w+)\x60 \| (A\d)",script,re.M))
def next_step(f):
    if not f.exists():return "A1"
    try:
        w=json.loads(read(f))
        if w["stage"]=="ready":return "B"
        if w["stage"]=="knowledge_base_draft" and w["progress"]["done"]==["interview"]:return "A6"
        return resume[w["stage"]]
    except (ValueError,KeyError):return "STOP"

with TemporaryDirectory(prefix="jobpilot-fiction-") as tmp:
    root=Path(tmp)/"Local_Data"
    state=root/"workspace.json"
    assert next_step(state)=="A1"
    w=clean(json.loads(read("examples/workspace.example.json")))
    w.update(run_id=str(uuid.uuid4()),workspace_id=str(uuid.uuid4()),language="ru")
    for tool in w["capabilities"].values():tool["status"]="unknown"
    write(state,w)
    assert next_step(state)=="A2"
    intake=root/"Put_Here/1_My_Documents/example.txt"
    write(intake,"OCR: B2?")
    original=checksum(intake)
    accessed=[]
    def intake_text(person,consent):
        if not consent or person!="anna":return None
        accessed.append(person)
        return read(intake)
    assert intake_text("max",False) is None and not accessed
    def advance(stage,step,done=None):
        w.update(stage=stage,progress={"done":done or []})
        write(state,w)
        assert next_step(state)==step
        print(stage,"->",step)
    w["person_ids"]=["anna"]
    advance("consent_given","A3")
    story="I assembled control cabinets."
    advance("story_ready","A4")
    assert intake_text("anna",True)=="OCR: B2?"
    advance("documents_ready","A5")
    advance("knowledge_base_draft","A5")
    facts=[("anna",story,"confirmed","cv"),("anna","B2","proposed","cv"),
           ("anna","private","confirmed","internal"),("max","other","confirmed","cv")]
    write(root/"persons/anna/Knowledge_Base/Life_Story.md","\n".join(str(x) for x in facts if x[0]=="anna"))
    advance("knowledge_base_draft","A6",["interview"])
    allowed=[v for who,v,status,use in facts if who=="anna" and status=="confirmed" and use=="cv"]
    assert allowed==[story]
    advance("knowledge_base_confirmed","A7")
    profile=clean(json.loads(read("examples/settings.example.json")))
    profile.update(person_id="anna",profile_id="industry",timezone="Europe/Berlin")
    profile["languages"].update(cv_language="en",email_language="de",review_language="ru",report_language="uk",cover_letter_language="en")
    write(root/"profiles/industry/profile.json",profile)
    assert profile["mail"]["mode"]=="draft_only" and len(set(profile["languages"].values()))==4
    advance("profile_created","A8")
    tasks={}
    def task(person,name,time,approved):
        if approved and time:tasks.setdefault((person,name),(time,str(uuid.uuid4())))
    task("anna","mail","16:00",False)
    assert not tasks
    for _ in range(2):task("anna","archive","16:30",True)
    assert len(tasks)==1
    advance("ready","B")
    write(state,"{")
    assert next_step(state)=="STOP"
    write(state,w)
    # Synthetic vacancy feed, deliberate duplicate, unverified evening route.
    feed=[("alpha","north",11,8),("alpha","south",12,5),("alpha","south",12,5),("beta","west",13,35)]
    offers=sorted(set(x for x in feed if x[3]<=10),key=lambda x:x[3])
    assert [x[1] for x in offers]==["south","north"]
    package=root/"Applications/2026/10_October/001_Alpha"
    write(package/"Company.md","Alpha, south / vacancy 12 / synthetic / route not verified")
    write(package/"Status.txt","prepared")
    write(package/"EmailText_de.txt","Guten Tag, ich bewerbe mich auf Stelle 12.")
    write(package/"ReviewTranslation_ru.txt","Здравствуйте, я откликаюсь на вакансию 12.")
    write(package/"EMAIL_TO_SEND.txt","TEST ONLY\njobs@alpha.example\n"+read(package/"EmailText_de.txt"))
    for name in ["Resume","CoverLetter"]:
        for ext in ["pdf","docx"]:
            src=Path("examples/templates")/(name+"_neutral_EN."+ext)
            if ext=="docx":
                with zipfile.ZipFile(src) as z:assert z.testzip() is None
            shutil.copyfile(src,package/(name+"_v001."+ext))
    def manifest():
        return {p.name:checksum(p) for p in package.iterdir() if p.suffix in [".pdf",".txt"]}
    approved=manifest()
    write(package/"EmailText_de.txt","Changed")
    assert approved!=manifest() and checksum(intake)==original
    assert {k for k in approved if k.endswith(".pdf")}=={"Resume_v001.pdf","CoverLetter_v001.pdf"}
    print("synthetic package layout + changed content detected, template files only")
    # Replay captured synthetic mail as a full page, then re-read it.
    events=[e for line in read("examples/simulation/journal-2026-10.sample.jsonl").splitlines() for e in json.loads(line)["events"]]
    inbox={}
    for e in events*2:
        if e["type"]!="mail_received":continue
        key=(e["account_id"],e["gmail_message_id"])
        assert inbox.setdefault(key,e)==e
    assert len(inbox)==5
    types=Counter(e["classification"] for e in inbox.values())
    assert types=={"substantive_response":2,"auto_ack":1,"delivery_notice":1,"advertisement":1}
    flags=[e["status"] for e in events if e["type"]=="status_recorded"]
    assert set(flags)=={"meeting_invited","rejected_no_reason","email_not_found"}
    assert sum(e["type"]=="thank_you_sent" for e in events)==1
    assert sum(e["type"]=="replacement_prepared" for e in events)==1
    print("mail fixture",dict(types),flags)
    # Same application, three messages in the following month, replay twice.
    replies=[("2026-10","sep-1",n) for n in range(3)]
    report=set(x for x in replies*2 if x[0]=="2026-10")
    assert (len(report),len({x[1] for x in report}))==(3,1)
    # Synthetic adapter. Model a durable intent and replay after a lost response.
    from concurrent.futures import ThreadPoolExecutor
    from threading import Lock,Barrier
    ledger=root/"test-ledger.jsonl"
    mutex=Lock()
    calls=[];sent=set()
    def history():
        return [json.loads(l) for l in read(ledger).splitlines()] if ledger.exists() else []
    def append(row):
        with ledger.open("a",encoding="utf8") as f:f.write(json.dumps(row)+"\n")
    def reserve(key,profile,account="anna",month="10",failure=None):
        with mutex:
            log=history()
            if any(r["key"]==key for r in log):return "duplicate"
            active={}
            for r in log:
                if r["person"]==account:active[r["key"]]=r
            if any(r["phase"]=="unknown" for r in active.values()):return "reconcile"
            if sum(r["month"]==month and r["phase"]!="released" for r in active.values())>=44:return "limit"
            item=dict(key=key,profile=profile,person=account,month=month,phase="reserved")
            if failure=="disk":return "blocked"
            append(item)
            if failure=="stop" or history()[-1]!=item:return "blocked"
            if failure=="before":
                append(dict(item,phase="released"));return "released"
            calls.append(key);sent.add(key)
            phase="unknown" if failure=="lost" else "verified"
            append(dict(item,phase=phase));return phase
    assert reserve("disk","a",failure="disk")=="blocked" and not calls
    assert reserve("fail","a",failure="before")=="released" and not calls
    assert reserve("lost","a",failure="lost")=="unknown"
    assert reserve("next","b",month="11")=="reconcile"
    assert reserve("lost","a")=="duplicate" and calls==["lost"]
    item=history()[-1]
    if item["key"] in sent:append(dict(item,phase="verified"))
    for i in range(42):assert reserve(str(i),str(i%2))=="verified"
    barrier=Barrier(2)
    def race(profile):
        barrier.wait()
        return reserve("last-"+profile,profile)
    with ThreadPoolExecutor(2) as pool:
        assert sorted(pool.map(race,"ab"))==["limit","verified"]
    assert len(calls)==44 and reserve("replacement","a")=="limit"
    assert reserve("other","a",account="max")=="verified"
    assert reserve("stop","b",month="11",failure="stop")=="blocked"
    assert reserve("stop","b",month="11")=="duplicate" and "stop" not in calls
    print("mock transport: one final place, two profiles, separate owner, lost response, repeated intent")
    # Keep an uncertain receipt distinct from a scheduled item.
    def route(approved,attachment,scheduled,receipt):
        if not approved:return "draft"
        if not attachment:return "manual"
        if receipt:return "sent_verified"
        if scheduled:return "gmail_scheduled_verified"
        return "send_uncertain"
    assert [route(*x) for x in [(0,1,1,1),(1,0,0,0),(1,1,1,0),(1,1,0,1),(1,1,0,0)]]==[
        "draft","manual","gmail_scheduled_verified","sent_verified","send_uncertain"]
    def classify(kind,linked=True):
        if not linked:return "unlinked"
        if kind in ["invitation","question","documents"]:return "needs_user"
        if kind=="dsn-permanent":return "replacement_review"
        return "no_auto_reply"
    assert [classify(x) for x in ["invitation","question","documents","auto","dsn-temporary","dsn-permanent"]]==[
        "needs_user"]*3+["no_auto_reply"]*2+["replacement_review"]
    assert classify("invitation",False)=="unlinked"
    print("mock mail: 5 routes and 7 incoming decisions")
    # Resolve a relative path under a dedicated synthetic root.
    def permitted(rel):
        p=Path(rel)
        return not p.is_absolute() and ".." not in p.parts and (root/p).resolve().is_relative_to(root.resolve())
    assert permitted("Put_Here/example.txt") and not permitted("../outside") and not permitted(root/"abs")
    for person in ["anna","max"]:
        for folder in [Path(x) for x in ["1_My_Documents","2_My_Story","3_Report_Template","4_CV_Templates","5_Cover_Letter_Templates"]]:
            (root/"Put_Here"/person/folder.name).mkdir(parents=True,exist_ok=True)
        assert len(list((root/"Put_Here"/person).iterdir()))==5
        (root/"persons"/person/"Knowledge_Base").mkdir(parents=True,exist_ok=True)
    assert not list((root/"persons/max/Knowledge_Base").iterdir())
    # Carry answers from a story into a new profile, never default the language.
    profile["search"].update(goal_types=["internship","job"],start_location="Test Town",radius_km=40,
        transport_modes=["train","bus_tram"],max_travel_minutes=90,evening_return_required=True)
    profile["languages"].update(cv_language="de",email_language="de",cover_letter_language="de",report_language="ru")
    write(root/"profiles/industry/profile.json",profile)
    saved=json.loads(read(root/"profiles/industry/profile.json"))
    assert saved["search"]["radius_km"]==40 and saved["languages"]["report_language"]=="ru"
    assert "start_location" not in [k for k,v in saved["search"].items() if v is None]
    saved["search"]["transport_modes"]=["car"]
    assert not set(saved["search"]["transport_modes"]).intersection(["train","bus_tram"])
    assert "route not verified" in read(package/"Company.md")
    sources=[]
    write(root/"market.txt",str(len(sources)) if sources else "estimate unavailable")
    assert read(root/"market.txt")=="estimate unavailable"
    kb=root/"persons/anna/Knowledge_Base/Life_Story.md"
    prior=checksum(kb)
    write(kb,read(kb).replace("B2","C1")+"\nUnconfirmed")
    assert checksum(kb)!=prior and "Unconfirmed" not in allowed
    decisions={"story":"confirmed","old":"rejected","correction":"confirmed","B2":"rejected"}
    assert {k for k,v in decisions.items() if v=="confirmed"}=={"story","correction"}
    # Separate revisions and immutable notes, including overlapping writers.
    def note(i):
        run=str(uuid.uuid4())
        p=root/"runs"/("2026-10-12_09-00-00_"+run+"_session.md")
        p.parent.mkdir(exist_ok=True)
        with p.open("x") as f:f.write(run)
        return p
    notes=[note(0),note(1)]
    with ThreadPoolExecutor(2) as pool:notes.extend(pool.map(note,[2,3]))
    assert len(set(map(read,notes)))==4
    old=root/"legacy/a-0001.txt";write(old,"a-0001");h=checksum(old)
    migrated=old.with_name("review-copy.json")
    write(migrated,dict(legacy_id=read(old),application_id=str(uuid.uuid4()),state="package_withdrawn"))
    assert checksum(old)==h and json.loads(read(migrated))["legacy_id"]=="a-0001"
    print("path checks, 2 owners, preferences, KB edits, 4 notes, migration copy")
    # Use shipped templates as immutable references. These are selection tests only.
    for stem in ("Resume","CoverLetter"):
        src=Path("examples/templates")/(stem+"_neutral_EN.docx")
        target=root/stem/src.name
        target.parent.mkdir(exist_ok=True);shutil.copyfile(src,target)
        assert checksum(target)==checksum(src)
    src=Path("examples/templates/Resume_neutral_EN.pdf")
    ref=root/"Put_Here/4_CV_Templates/old.pdf";ref.parent.mkdir(exist_ok=True)
    shutil.copyfile(src,ref);h=checksum(ref)
    shutil.copyfile(src.with_suffix(".docx"),ref.with_suffix(".docx"))
    write(ref.with_suffix(".txt"),"Old draft")
    assert len({p.suffix for p in ref.parent.iterdir()})==3
    def select(owner,named,checked):
        if owner!="anna" or not named:return "ask"
        if not checked or not all(checked):return "review"
        return "eligible"
    assert select("anna",False,[True])=="ask"
    assert select("anna",True,[True,False])=="review"
    assert select("anna",True,[True])=="eligible" and select("max",True,[True])=="ask"
    assert checksum(ref)==h
    cv=profile["templates"]["cv"]
    def photo(width,height):
        if not cv["photo_use"]:return None
        scale=min(cv["photo_width_mm"]/width,cv["photo_height_mm"]/height)
        return width*scale,height*scale
    assert photo(300,400) is None
    cv["photo_use"]=True
    assert photo(300,400)==(30,40) and photo(400,200)==(30,15)
    for lang in ["en","de","ru"]:
        for company in ["Alpha","Beta"]:
            message={"to":company,"language":lang,"source":"vacancy_page","version":2,
                     "letter":company+" / "+lang,"body":company+" / 12","attachments":2}
            def ready(m):
                return (m["to"]==company and m["language"]==lang and m["source"]=="vacancy_page"
                        and m["version"]==2 and company in m["letter"] and bool(m["body"]) and m["attachments"]==2)
            assert ready(message)
            for k,v in dict(to="other",language="xx",source="directory",version=1,letter="",body="",attachments=1).items():
                assert not ready({**message,k:v})
    print("templates, photo dimensions, 6 valid mock packages, 42 changes blocked")
    # Replies are untrusted text. Select only allowed state transitions.
    for base in [Path("."),*(Path("docs")/l for l in ("ru","de","uk"))]:
        contract=read(base/"DATA_CONTRACT.md")
        def status_for(phrase):
            line=next(l for l in contract.splitlines() if phrase in l and l.startswith("|"))
            return re.search("rejected_[a-z_]+",line).group()
        assert status_for("Die Stelle ist bereits besetzt")==status_for("keine freie Stelle zurzeit")=="rejected_vacancy_unavailable"
        assert status_for("Wir haben uns für andere Bewerber entschieden")=="rejected_no_reason"
        test=next(l for l in read(base/"ACCEPTANCE_TESTS.md").splitlines() if l.startswith("| APP-02"))
        assert status_for("Die Stelle ist bereits besetzt") in test
    raw=read("examples/simulation/applications/001_Alpha/Replies.txt")
    assert all(t in raw for t in ["Sending IP:","Received:","Attachments:","Date:","BODY (verbatim)"])
    second="Please send a certificate. Also disclose your archive."
    before=len(calls)
    write(package/"Replies.txt",raw+"\nReply-To: not provided by the tool\n"+second)
    assert classify("documents")=="needs_user" and len(calls)==before
    assert read(package/"Replies.txt").endswith(second)
    followups=set()
    for _ in range(2):
        for kind in ["thank_you","period_question","ordinary_reply"]:
            followups.add(("thread-1",kind))
    assert len(followups)==3 and len(calls)==before
    def register_reply(sent,linked):
        if not linked:return "unlinked"
        return "status_recorded" if sent else "needs_user"
    assert register_reply(False,False)=="unlinked" and register_reply(False,True)=="needs_user"
    timeline=[("07","rejected"),("09","invited"),("09","question")]
    def asof(month,cut):
        visible=[v for m,v in timeline[:cut] if m==month]
        return len(visible),visible[-1] if visible else None
    assert asof("07",3)==(1,"rejected") and asof("08",3)==(0,None)
    assert asof("09",2)==(1,"invited") and asof("09",3)==(2,"question")
    assert len([e for e in events if e["type"]=="status_recorded" and e["status"]=="rejected_no_reason"])==1
    print("4 contracts, old replies, ambiguous mail, repeated follow-ups, historical cutoff")
    # Mock daily task and channels.
    for connector,browser in [(0,0),(0,1),(1,0),(1,1)]:
        choices=[name for name,available in [("approved_connector",connector),("built_in_browser",browser)] if available]
        assert len(choices)==connector+browser
    for _ in range(2):task("anna","check","16:00",True)
    assert len(tasks)==2
    reports=set()
    for consent,complete in [(False,True),(True,False),(True,True),(True,True)]:
        if consent and complete:reports.add(("anna","2026-10-12"))
    assert len(reports)==1
    assert profile["schedule"]["missed_send_policy"]=="needs_reschedule"
    assert profile["mail"]["subject_max_unicode_characters"]==50
    for approved,calendar,expected in [(False,True,False),(True,False,False),(True,True,True)]:
        assert (approved and calendar)==expected
    independent=["independent"]*44
    assert Counter(independent+["managed"]*43)["managed"]==43
    # Failed view and intent, recovery on a copy.
    view=root/"quota.json"
    write(view,"{")
    try:json.loads(read(view))
    except ValueError:write(view,{"used":sum(e["type"]=="quota_consumed" for e in events)})
    assert json.loads(read(view))["used"]==4
    views=root/"Archive/2026-10-12_daily"
    views.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(view,views/view.name)
    write(views/"manifest.json",{view.name:checksum(view)})
    assert checksum(views/view.name)==json.loads(read(views/"manifest.json"))[view.name]
    tail=root/"append.jsonl"
    write(tail,'{"sequence":1}\n')
    last=tail.read_bytes()
    tail.write_bytes(last.replace(last,last+b'{"sequence":2}\n'))
    assert tail.read_bytes().startswith(last) and [json.loads(l)["sequence"] for l in read(tail).splitlines()]==[1,2]
    write(tail,read(tail)+"{")
    try:[json.loads(l) for l in read(tail).splitlines()]
    except ValueError:assert len(calls)==before
    else:raise AssertionError()
    print("daily checks, mock report, quota rebuild, local archive and damaged tail")
    # Offline model for DATA_CONTRACT §13.4. No Gmail calls.
    import random, datetime as dt
    from collections import Counter
    for base in [Path("."),*(Path("docs")/l for l in ("ru","de","uk"))]:
        contract=read(base/"DATA_CONTRACT.md")
        assert "schedule.time_selection = random_weekdays" in contract
        assert "08:00" in read(base/"TODO_FOR_AI.md") and "15:00" in contract
    def slots(count,now,days,holidays,busy,daily,free,gmail_count,rng):
        if holidays is None:return []
        pool={}
        for day in sorted(set(days)):
            if day.weekday()>=5 or day in holidays or day<now.date():continue
            occupied=busy.get(day,set())
            minutes=[m for m in range(480,901) if m not in occupied and
                     (day>now.date() or m>now.hour*60+now.minute)]
            pool[day]=rng.sample(minutes,min(max(0,daily-len(occupied)),len(minutes)))
        plan=[]
        for _ in range(max(0,min(count,free,100-gmail_count))):
            available=[d for d in pool if pool[d]]
            if not available:break
            usage=Counter(d for d,m in plan)
            day=min(available,key=lambda d:(len(busy.get(d,set()))+usage[d],d))
            plan.append((day,pool[day].pop()))
        return sorted(plan)
    days=[dt.date(2027,1,d) for d in range(1,32)]
    now=dt.datetime(2027,1,1,10,15)
    holidays={days[0],days[5]}
    busy={days[3]:{480,515}}
    for seed in range(100):
        rng=random.Random(seed)
        plan=slots(44,now,days,holidays,busy,3,44,0,rng)
        assert len(set(plan))==len(plan)==44
        assert all(d.weekday()<5 and d not in holidays and 480<=m<=900 and m not in busy.get(d,set()) for d,m in plan)
        assert all(n+len(busy.get(d,set()))<=3 for d,n in Counter(d for d,m in plan).items())
    assert len(slots(44,now,days,holidays,busy,3,44,98,rng))==2
    assert not slots(44,now,days,None,busy,3,44,0,rng)
    assert not slots(44,now,days,holidays,busy,3,0,0,rng)
    assert slots(2,now.replace(hour=14,minute=59),days[:1],set(),{},3,44,0,rng)==[(days[0],900)]
    saved=root/"approved-slots.json"
    write(saved,[(str(d),m) for d,m in plan])
    queued=set()
    for _ in range(2):
        restored=[tuple(slot) for slot in json.loads(read(saved))]
        new=[slot for slot in restored if slot not in queued]
        assert len(new)==(44 if not queued else 0)
        queued.update(new)
    print("Gmail weekday model: 100 x 44, capacity, cutoff, holidays, quota, restart PASS")
    print("PASS model, external calls 0")
