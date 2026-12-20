# Synthetic projection smoke test. Serhii Khomenko / HomenS.AI. PolyForm Noncommercial 1.0.0.
import json, tempfile, subprocess, shutil, os
from pathlib import Path
from docx import Document
from pypdf import PdfReader

if not __debug__:raise RuntimeError("Run without -O")
rows=[json.loads(line) for line in Path("examples/simulation/journal-2026-10.sample.jsonl").read_text("utf8").splitlines()]
events=[e for r in rows for e in r["events"]]
values={"Revision":rows[-1]["sequence"],"Verified":sum(e["type"]=="sent_verified" for e in events),
        "Responses":sum(e.get("classification")=="substantive_response" for e in events)}
assert values=={"Revision":35,"Verified":4,"Responses":2}
with tempfile.TemporaryDirectory(prefix="jp-reports-") as tmp:
    root=Path(tmp)
    doc=Document("examples/templates/Report_neutral_EN.docx")
    lines=[f"{k} = {v}" for k,v in values.items()]
    doc.paragraphs[0].text=" / ".join(lines)
    dest=root/"check.docx";doc.save(dest)
    html=root/"check.html"
    html.write_text("<html><body>"+"".join("<p>"+s+"</p>" for s in lines)+"</body></html>")
    office=shutil.which("soffice") or os.path.join(os.environ["ProgramFiles"],"LibreOffice","program","soffice.com")
    subprocess.run([office,"-env:UserInstallation="+(root/"profile").as_uri(),"--headless","--convert-to","pdf","--outdir",tmp,str(dest)],check=True,timeout=60,capture_output=True)
    pdf=PdfReader(root/"check.pdf")
    for out in [Document(dest).paragraphs[0].text,html.read_text(),pdf.pages[0].extract_text()]:
        assert all(line in " ".join(out.split()) for line in lines),out[:120]
    print("PASS synthetic projection only",values)
