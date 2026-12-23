"""HCM Academy in Oracle Learning, current state. One source for everything the Learning Administrator needs:
  docs/HCM_Academy_Oracle_Setup.xlsx            every link, code, file, what changed, checklist (tick-off columns)
  docs/Oracle_Specialization_Setup_SCORM.md     the course tables and the what-changed table (between the markers)
  completion/catalog.js                         the dashboard's course list
  docs/architecture/*.html                      the architecture visuals (print to PNG and PDF with tools/architecture_shots.cjs)
From modules.py, course_content.py, oracle_codes.py and vimeo_links.csv. Compares with tools/oracle_baseline_dec18.json,
the list in the Dec 18, 2026 guide. Run: python3 tools/build_oracle_setup.py   (needs openpyxl)"""
import os, re, sys, json, html, datetime
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T); os.chdir(T)
import course_content as CC, modules as M, vimeo
from oracle_codes import CODES, PREFIX, scorm_name
from build_scorm import course_minutes
SITE = "https://hcmacademy-two.vercel.app"
TODAY = datetime.date.today(); DAY = f"{TODAY:%b} {TODAY.day}, {TODAY.year}"
BASE = json.load(open("oracle_baseline_dec18.json")); V = vimeo.links(); B = {c["slug"]: c for c in CC.COURSES}
BANK = json.load(open("assessment_bank.json", encoding="utf-8"))
SECOND = {"what-is-an-hcm": "who-owns-what", "hcm-structure": "data-integrity", "quick-actions-person-info": "workflow-worklists"}
FOLDERS = {1: "01_HCM_Foundations", 2: "02_Hiring_Position_Management", 3: "03_Special_Employee_Populations", 4: "04_Payroll_Compensation",
           5: "05_Employee_Changes", 6: "06_Leave_Administration", 7: "07_Costing_Records_Reporting"}
clean = lambda s: html.unescape(re.sub(r"\s*[\u2013\u2014]\s*", ", ", re.sub(r"<[^>]+>", "", str(s or "")))).strip()

ROWS = []
for si, s in enumerate(M.SECTIONS, 1):
    k = 0
    for m in s["modules"]:
        for l in m["slugs"]:
            if l not in B: continue
            c = B[l]; k += 1; code = CODES[l]; old = BASE.get(code)
            r = dict(sec=si, place=k, code=code, slug=l, title=clean(c["name"]), module=clean(m["title"]), mslug=m["slug"],
                     min=int(re.match(r"\d+", str(c.get("time", "0")))[0]), page=f"{SITE}/courses/{l}/", mpage=f"{SITE}/modules/{m['slug']}/",
                     video=V[l], video2=V.get(SECOND.get(l, ""), ""), f2004=scorm_name(l, "2004"), f12=scorm_name(l, "1.2"), folder=f"courses/{FOLDERS[si]}/",
                     desc=clean(c.get("use_when") or (c.get("intro") or [""])[0]))
            ch = []
            if not old: ch.append("New course: create it and add it to the section")
            else:
                if old["section"] != si: ch.append(f"Moved from Section {old['section']} to Section {si} (keeps its code)")
                if old["title"] != r["title"]: ch.append(f"Renamed (was: {old['title']})")
                if old["min"] != r["min"]: ch.append(f"Minutes {old['min']} to {r['min']}")
                if old["section"] == si and old["place"] != k: ch.append(f"Place in section {old['place']} to {k}")
            r["change"] = ch; r["old"] = old; ROWS.append(r)
N, MIN = len(ROWS), sum(r["min"] for r in ROWS)
assert {r["code"] for r in ROWS} == set(CODES.values()) and N == len(CODES)
SECS = [dict(n=i, s=s, rows=[r for r in ROWS if r["sec"] == i]) for i, s in enumerate(M.SECTIONS, 1)]
PRE, POST = len(BANK["pre"]), len(BANK["final"]); PASS = int(BANK["pass"] * 100); NEED = -(-POST * PASS // 100)
ENROLL = V.get("how-to-enroll", "")
ASSESS = [("PRE", "HCM Academy Pre-Assessment", "HCM_Academy_00_Pre-Assessment_SCORM_", f"{SITE}/assessment/pre/", 5, f"Submitted ({PRE} questions, 3 per section, not graded)"),
          ("POST", "HCM Academy Post-Assessment", "HCM_Academy_08_Post-Assessment_SCORM_", f"{SITE}/assessment/final/", 15, f"Submitted. Passed at {PASS}% ({NEED} of {POST}), otherwise Failed. One retake.")]
OPEN = [("Specialization page, My Learning page and the first-launch button: compare the enroll video with your live Oracle (these three were drawn from Oracle's documentation, not from a Vanderbilt screenshot)", "Learning Administrator, in the test environment"),
        ("Three course merges raised in the final review are undecided: VU Payroll Calendar into Payroll cadence; Background checks into Worker types; Add a document record with What to attach. Each would retire a code", "Course owner"),
        ("Edition label: files say V.02 draft. Rebuild with the final label before the production load", "Course owner"),
        ("SCORM 2004 or 1.2: whether Oracle reads completion, pass or fail, and the score from the 2004 files", "Test environment"),
        ("Whether a relaunch resumes the same attempt (saved progress, and the one-retake limit)", "Test environment"),
        ("Whether the Vimeo videos play inside Oracle", "Test environment"),
        ("The rule that defines the HCM audience", "HRIS / Employee Records"),
        ("Whether HCM Data Loader can bulk load the content and courses", "HRIS"),
        ("How a new content version, or a new course in a live section, affects learners in progress", "Test environment"),
        ("Whether Section 8 can be locked until Sections 1 to 7 are complete", "HRIS")]
RETIRED = [("Rehire eligibility", "Course retired before the SCORM set; no file or code"), ("Three-digit codes (HCMA-ORA-101 to 799)", "Used only in the Dec 15 to 17 lists. Replaced by HCMA-ORA-SS-NN"),
           ("Files named by place (HCM_Academy_01-1_...)", "Replaced Dec 23 by files named by code (HCM_Academy_01-01_...), so a moved course keeps its file name")]

# ---------- workbook
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
wb = Workbook(); HF, HB = PatternFill("solid", fgColor="1C1C1C"), Font(bold=True, color="FFFFFF"); LINK = Font(color="7A5A1E", underline="single"); LN = Border(bottom=Side(style="thin", color="D9D9D9"))
def sheet(title, head, rows, widths, tick=(), first=False, freeze="A2"):
    ws = wb.active if first else wb.create_sheet(); ws.title = title; ws.append(head)
    for r in rows: ws.append(list(r))
    for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows():
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True); c.border = LN
            if c.row == 1: c.font, c.fill = HB, HF
            elif isinstance(c.value, str) and c.value.startswith("https://"): c.hyperlink, c.font = c.value, LINK
    ws.freeze_panes = freeze; ws.auto_filter.ref = ws.dimensions; ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = "1:1"
    for col in tick:
        dv = DataValidation(type="list", formula1='"Not started,In progress,Done,Blocked"', allow_blank=True); ws.add_data_validation(dv); dv.add(f"{col}2:{col}{ws.max_row}")
    return ws
sheet("Read me", ["Item", "Value"], [
    ("What this is", "HCM Academy in Oracle Learning: the current setup, with every link, code and file"), ("Updated", DAY),
    ("Structure", f"One Specialization, HCM Academy > Sections 0 to 8 > {N} courses plus the pre- and post-assessment > one self-paced offering each > one SCORM 2004 file each"),
    ("Total time", f"{MIN} minutes of courses (about {MIN / 60:.1f} hours), plus 20 minutes of assessments"),
    ("Files to upload", f"~/Downloads/HCM_Academy_SCORM/Oracle_Upload_SCORM_2004/ ({N + 2} files). Do not also load the whole-academy or section files: they would count the same courses twice"),
    ("Step-by-step guide", "docs/Oracle_Specialization_Setup_SCORM.md"),
    ("How to enroll (learner video)", ENROLL or "Uploading"), ("How to enroll (page with steps)", SITE + "/enroll/"), ("HCM Academy site", SITE + "/"), ("Completion dashboard", SITE + "/completion/"), ("Dashboard upload page", SITE + "/completion/admin/"),
    ("Codes", "HCMA-ORA-SS-NN goes in each course's Keywords. A code never changes, even when the course moves. Executive and external search keeps 02-08 although it now sits in Section 3"),
    ("Sheets", "What changed | Courses and links | Sections | Assessments | Settings | Build checklist | Open items | Retired")], [30, 120], first=True)
sheet("What changed", ["Code", "Course", "Section now", "Place", "What to do in Oracle", "SCORM file to load", "Status", "Date done"],
      [(PREFIX + r["code"], r["title"], r["sec"], r["place"], "; ".join(r["change"] + ([] if not r["old"] else ["Replace the SCORM file"])), r["f2004"], "", "") for r in sorted(ROWS, key=lambda r: (bool(r["old"]), not any("Moved" in x or "Renamed" in x for x in r["change"]), r["sec"], r["place"]))]
      + [(PREFIX + a[0], a[1], 0 if a[0] == "PRE" else 8, 1, "Replace the SCORM file", a[2] + "2004.zip", "", "") for a in ASSESS], [17, 52, 10, 8, 62, 62, 14, 12], tick="G")
sheet("Courses and links", ["Section", "Place", "Code (Keywords)", "Course title", "Module", "Minutes", "Course page", "Vimeo video", "Second Vimeo video", "Module page", "SCORM 2004 file (load this)", "SCORM 1.2 file (fallback)", "Folder", "Short description", "Content loaded", "Course created", "In section", "Tested"],
      [(r["sec"], r["place"], PREFIX + r["code"], r["title"], r["module"], r["min"], r["page"], r["video"], r["video2"], r["mpage"], r["f2004"], r["f12"], r["folder"], r["desc"], "", "", "", "") for r in ROWS],
      [9, 7, 17, 48, 34, 9, 48, 44, 44, 48, 58, 58, 40, 70, 12, 12, 12, 12], tick="OPQR", freeze="E2")
sheet("Sections", ["Section", "Name in Oracle", "Description", "Courses", "Minutes", "Completion rule", "Section page", "Section SCORM file (other LMSs only, not Oracle)"],
      [(0, "Pre-Assessment", "What you know before you start. Not graded: your results show the sections to focus on.", 1, 5, "Complete all", f"{SITE}/assessment/pre/", "")]
      + [(x["n"], clean(x["s"]["title"]), clean(x["s"]["blurb"]), len(x["rows"]), sum(r["min"] for r in x["rows"]), "Complete all", f"{SITE}/sections/{x['s']['id']}/", f"HCM_Academy_{FOLDERS[x['n']]}_SCORM_2004.zip") for x in SECS]
      + [(8, "Post-Assessment", f"The final check: {POST} questions across all seven sections. {PASS}% to pass, with one retake.", 1, 15, "Complete all", f"{SITE}/assessment/final/", "")], [9, 34, 80, 9, 9, 16, 56, 62])
sheet("Assessments", ["Code (Keywords)", "Course title", "Section", "Completes when", "Page", "SCORM 2004 file (load this)", "SCORM 1.2 file (fallback)", "Content loaded", "Course created", "In section", "Tested"],
      [(PREFIX + a[0], a[1], 0 if a[0] == "PRE" else 8, a[5], a[3], a[2] + "2004.zip", a[2] + "1.2.zip", "", "", "", "") for a in ASSESS], [17, 34, 9, 56, 48, 52, 52, 12, 12, 12, 12], tick="HIJK")
sheet("Settings", ["Setting", "Value"], [("Specialization title", "HCM Academy"),
    ("Short description", f"Everything an HCM at Vanderbilt does, in {N} short courses: the role, Oracle HCM, UKG, and the rules behind each transaction. Each course has a narrated video, the steps, a job aid, and a check."),
    ("How to enroll link", ENROLL or "Uploading"), ("Audience", "HCMs and HR partners who enter transactions in Oracle HCM (confirm the rule with HRIS)"),
    ("Assignment", "Recommended (self-enroll) at launch. Required for new HCMs, with a due date"), ("Section order", "Section 0 first, 1 to 7 in any order (1 recommended first), 8 last"),
    ("Section rule", "Complete all courses in the section"), ("Specialization rule", "Complete all sections"), ("Offering", "Self-paced, English, no end date, no capacity, no approval"),
    ("Activity", "The course's SCORM 2004 file, required, the only activity"), ("SCORM completion", "Let the content set the status"), ("SCORM relaunch", "Resume the same attempt"), ("SCORM window", "New window, or the largest size offered"),
    ("Keywords", "The course code, the module name, HCM Academy"), ("Report", "OTBI: Learning - Learning Enrollment and Completion Real Time, Keywords contains HCMA-ORA")], [28, 120])
sheet("Build checklist", ["Step", "What", "Where in Oracle", "How often", "Owner", "Status", "Date done"], [
    (1, "Decide the settings", "Settings sheet", "Once", "", "", ""),
    (2, "Load the SCORM 2004 files (new version where the content already exists)", "My Client Groups > Learning > Learning Content", f"{N + 2} files", "", "", ""),
    (3, "Create any course that is not there yet, each with a self-paced offering and its SCORM file. Rename the renamed ones", "My Client Groups > Learning > Courses", "See What changed", "", "", ""),
    (4, "Specialization: Sections 0 to 8, courses in the order of Courses and links. Move Executive and external search to Section 3", "My Client Groups > Learning > Specializations", "Once", "", "", ""),
    (5, "Set access (self-enroll) and the required assignment for new HCMs", "Specialization > Access; Learning Assignments", "Once", "", "", ""),
    (6, "Test with three learners: one course, a pass, two failures", "Test environment", "Once", "", "", ""),
    (7, "Compare the enroll video with the live pages, then share its link", "Learning Hub", "Once", "", "", ""),
    (8, "Publish, then repeat in production", "Production", "Once", "", "", ""),
    (9, "Run the completion report and load it on the dashboard", "OTBI, then the dashboard upload page", "Daily or weekly", "", "", "")], [7, 80, 56, 20, 18, 14, 12], tick="F")
sheet("Open items", ["Item", "Who decides or checks", "Answer"], [(*o, "") for o in OPEN], [110, 44, 50])
sheet("Retired", ["Item", "Note"], RETIRED, [50, 100])
wb.save("../docs/HCM_Academy_Oracle_Setup.xlsx")

# ---------- guide tables
def tables():
    o = [f"#### Section 0: Pre-Assessment\nWhat you know before you start. Not graded: your results show the sections to focus on.\n\n| Code | Course title | Minutes | Completes when | File (in assessments/) |\n|---|---|---|---|---|\n| {PREFIX}PRE | {ASSESS[0][1]} | 5 | {ASSESS[0][5]} | {ASSESS[0][2]}2004.zip |"]
    for x in SECS:
        o.append(f"#### Section {x['n']}: {clean(x['s']['title'])}\n{clean(x['s']['blurb'])}\n\n| Code | Course title | Module | Minutes | File (in courses/{FOLDERS[x['n']]}/) |\n|---|---|---|---|---|\n" + "\n".join(f"| {PREFIX}{r['code']} | {r['title']} | {r['module']} | {r['min']} | {r['f2004']} |" for r in x["rows"]))
    o.append(f"#### Section 8: Post-Assessment\nThe final check: {POST} questions across all seven sections. {PASS}% to pass, with one retake.\n\n| Code | Course title | Minutes | Completes when | File (in assessments/) |\n|---|---|---|---|---|\n| {PREFIX}POST | {ASSESS[1][1]} | 15 | {ASSESS[1][5]} | {ASSESS[1][2]}2004.zip |")
    return "\n\n".join(o)
BIG = [r for r in ROWS if not r["old"] or any("Moved" in c or "Renamed" in c for c in r["change"])]
changed = "| Code | Course | What to do in Oracle |\n|---|---|---|\n" + "\n".join(f"| {PREFIX}{r['code']} | {r['title']} | {'; '.join(c for c in r['change'])} |" for r in BIG)
P = "../docs/Oracle_Specialization_Setup_SCORM.md"; g = open(P, encoding="utf-8").read()
for name, body in (("COURSES", tables()), ("CHANGES", changed)):
    g, n = re.subn(rf"(<!-- {name}:START.*?-->\n).*?(\n<!-- {name}:END -->)", lambda m: m[1] + body + m[2], g, flags=re.S); assert n == 1, name
open(P, "w", encoding="utf-8").write(g)

# ---------- dashboard list
P = "../completion/catalog.js"; g = open(P, encoding="utf-8").read(); q = lambda t: "'" + t.replace("\\", "\\\\").replace("'", "\\'") + "'"
rows = ",\n".join(f"    ['{r['code']}', {q(r['title'])}, {r['min']}" + (f", {r['sec']}" if int(r["code"][:2]) != r["sec"] else "") + "]" for r in ROWS)
g, n = re.subn(r"courses: \[\n.*?\n  \]\.map\(.*?\n", lambda m: "courses: [\n" + rows + "\n  ].map(function (c) { return { code: c[0], title: c[1], min: c[2], sec: c[3] || parseInt(c[0], 10) }; })   // 4th value: the section, when a moved course kept its code\n", g, flags=re.S); assert n == 1
open(P, "w", encoding="utf-8").write(g)

# ---------- architecture visuals
os.makedirs("../docs/architecture", exist_ok=True)
E = html.escape
CSS = """@font-face{font-family:Inter;src:url(../../assets/fonts/inter-latin-400-normal.woff2) format('woff2');font-weight:400}
@font-face{font-family:Inter;src:url(../../assets/fonts/inter-latin-600-normal.woff2) format('woff2');font-weight:600 800}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{margin:0;width:1920px;min-height:1080px;background:#F7F4EE;color:#1C1C1C;font:400 17px/1.4 Inter,Arial,sans-serif}
header{background:#000;color:#fff;padding:30px 60px;display:flex;align-items:center;gap:36px}header img{height:54px}header h1{margin:0;font-size:36px;font-weight:700;letter-spacing:-.6px}header p{margin:4px 0 0;color:#D9D3C7;font-size:18px}
main{padding:34px 60px 30px}footer{padding:0 60px 26px;font-size:15px;color:#55514A}h2{font-size:20px;margin:0}.g{color:#7A5A1E}
.box{background:#fff;border:1px solid #D8D0C0;border-radius:10px;padding:16px 18px}.bk{background:#1C1C1C;color:#fff;border-color:#1C1C1C}.gd{background:#CFAE70;border-color:#CFAE70}
"""
def page(name, title, sub, css, body, foot):
    open(f"../docs/architecture/{name}.html", "w", encoding="utf-8").write(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}{css}</style></head><body><header><img src="../../assets/img/vu-lockup-white.png" alt="Vanderbilt University"><div><h1>{E(title)}</h1><p>{E(sub)}</p></div></header><main>{body}</main><footer>{E(foot)}</footer></body></html>\n')
cols = "".join(f'<div class="col"><div class="hd"><small>Section {x["n"]}</small><b>{E(clean(x["s"]["title"]))}</b><i>{len(x["rows"])} courses, {sum(r["min"] for r in x["rows"])} min</i></div>' +
    "".join(f'<div class="mod"><h3>{E(clean(m["title"]))}</h3>' + "".join(f'<p><span>{r["code"]}</span>{E(r["title"])}</p>' for r in x["rows"] if r["mslug"] == m["slug"]) + "</div>" for m in x["s"]["modules"] if any(r["mslug"] == m["slug"] for r in x["rows"])) + "</div>" for x in SECS)
page("1-academy-structure", "HCM Academy: what is in it", f"7 sections, {len({r['mslug'] for r in ROWS})} modules, {N} courses, {MIN} minutes, with an assessment at each end", """
.bar{padding:12px 20px;font-size:18px;text-align:center;font-weight:600}.cols{display:grid;grid-template-columns:repeat(7,1fr);gap:12px;margin:14px 0}.col{background:#fff;border:1px solid #D8D0C0;border-radius:10px;overflow:hidden}
.hd{background:#1C1C1C;color:#fff;padding:14px 16px;min-height:126px}.hd small{color:#CFAE70;font-size:15px;font-weight:600}.hd b{display:block;font-size:19px;line-height:1.2;margin:3px 0 5px}.hd i{font-style:normal;font-size:14px;color:#D9D3C7}
.mod{padding:11px 14px 9px;border-top:1px solid #E6DFD1}.mod h3{margin:0 0 7px;font-size:15px;line-height:1.25;color:#7A5A1E}.mod p{margin:0 0 7px;font-size:14px;line-height:1.3;padding-left:46px;position:relative}.mod span{position:absolute;left:0;font-weight:700;font-size:13px;top:1px}
""", f'<div class="box gd bar">Start: Pre-Assessment, {PRE} questions, not graded</div><div class="cols">{cols}</div><div class="box gd bar">Finish: Post-Assessment, {POST} questions, {PASS}% to pass, one retake</div>', f"Numbers are the Oracle course codes (HCMA-ORA-01-01). A course keeps its code when it moves, so 02-08 sits in Section 3. Updated {DAY}.")
nine = [("0", "Pre-Assessment", "1 file")] + [(str(x["n"]), clean(x["s"]["title"]), f"{len(x['rows'])} courses") for x in SECS] + [("8", "Post-Assessment", "1 file")]
arrow = '<div class="ar">&#8594;</div>'
page("2-oracle-learning-setup", "HCM Academy in Oracle Learning", "One Specialization. Learners enroll once, and Oracle tracks every course", """
.sp{padding:20px 26px;display:flex;justify-content:space-between;align-items:center}.sp b{font-size:27px}.sp span{color:#D9D3C7;font-size:18px}.nine{display:grid;grid-template-columns:repeat(9,1fr);gap:10px;margin:14px 0 40px}.nine .box{padding:14px;min-height:146px}.nine small{font-weight:700;font-size:15px}.nine b{display:block;margin:4px 0 6px;font-size:17px;line-height:1.22}.nine i{font-style:normal;font-size:15px}
.ch{display:grid;grid-template-columns:1fr 34px 1fr 34px 1fr 34px 1fr;align-items:stretch;margin:14px 0 40px}.ch .box{min-height:182px}.ch b{font-size:20px;display:block;margin-bottom:6px}.ar{display:flex;align-items:center;justify-content:center;font-size:26px;color:#7A5A1E}
""", f'<div class="box bk sp"><b>Specialization: HCM Academy</b><span>Complete all sections. {N + 2} SCORM files: {N} courses and 2 assessments</span></div><div class="nine">' + "".join(f'<div class="box {"gd" if n in "08" else ""}"><small>Section {n}</small><b>{E(t)}</b><i>{c}</i></div>' for n, t, c in nine) +
    '</div><h2>Inside every section: how one course is built</h2><div class="ch">' + arrow.join(f'<div class="box"><b>{a}</b>{b}</div>' for a, b in [
        ("Course", "Title, short description and minutes. The code, such as HCMA-ORA-03-06, goes in Keywords."), ("Offering", "Self-paced, English, no end date, no approval. One per course."),
        ("Activity", "The course's SCORM 2004 file, required. It holds the page, steps, job aid and questions, and plays the video from Vimeo."), ("Completion", "The file reports Completed when every question is right. The post-assessment reports Passed or Failed, with the score.")]) +
    '</div><h2>What the learner does</h2><div class="ch" style="margin-bottom:0">' + arrow.join(f'<div class="box" style="min-height:150px"><b>{a}</b>{b}</div>' for a, b in [
        ("Enroll once", "Learning Hub, search HCM Academy, open the Specialization, Enroll."), ("Pre-assessment", f"{PRE} questions, not graded. Results show the sections to focus on."),
        ("Seven sections", "Watch, follow the steps, save the job aid, answer the questions. Save and Close keeps their place."), ("Post-assessment", f"{POST} questions, {PASS}% to pass, one retake.")]) + "</div>",
    f"Load the per-course files only. The whole-academy and section files are for other systems and would count courses twice. Updated {DAY}.")
def nd(x, y, w, h, t, d, cls=""): return f'<div class="box nd {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><b>{t}</b><p>{d}</p></div>'
DASH = ' stroke-dasharray="9 7"'
def ar(d, lx, ly, t, dash=False): return f'<path d="{d}" fill="none" stroke="#7A5A1E" stroke-width="3" marker-end="url(#a)"{DASH if dash else ""}/>' + f'<text x="{lx}" y="{ly}">{E(t)}</text>'
page("3-how-it-connects", "HCM Academy: how the pieces connect", "One source of content feeds the site and Oracle. Vimeo plays the videos in both", """
main{position:relative;height:840px;padding:0}.nd{position:absolute;padding:20px 22px}.nd b{font-size:23px;display:block;margin-bottom:6px}.nd p{margin:0;font-size:17px;line-height:1.4}svg{position:absolute;inset:0}text{font:600 16px Inter,Arial;fill:#5E4614}
""", '<svg width="1920" height="840"><defs><marker id="a" markerUnits="userSpaceOnUse" markerWidth="16" markerHeight="16" viewBox="0 0 9 9" refX="7" refY="4.5" orient="auto"><path d="M0 0 L9 4.5 L0 9 z" fill="#7A5A1E"/></marker></defs>' +
    ar("M440 330 H512 V120 H592", 466, 100, "Publishes") + ar("M440 400 H592", 462, 388, "Builds files") + ar("M250 500 V640 H592", 268, 628, "Upload the videos", True) + ar("M1000 400 H1092", 1006, 384, "Upload", True) +
    ar("M1000 640 H1250 V528", 1018, 628, "Plays inside each course") + ar("M1290 270 V218", 1312, 250, "OTBI report") + ar("M1490 135 H1562", 1500, 118, "Export", True) + "</svg>" +
    nd(60, 290, 380, 210, "Content source", "GitHub repository: course text, steps, images, questions, codes and the build tools. Every change starts here.", "bk") +
    nd(600, 50, 400, 160, "HCM Academy site", "hcmacademy-two.vercel.app. Open reference: pages, job aids, search.") +
    nd(600, 300, 400, 210, "SCORM files", f"{N} course files and 2 assessment files. Each one carries its page, steps, job aid and questions.") +
    nd(600, 560, 400, 160, "Vimeo", "Every video, unlisted. Plays on the site and inside each course. Replacing a video keeps its link.") +
    nd(1100, 270, 390, 250, "Oracle Learning", "The HCM Academy Specialization. Enrollment, progress, completion and scores live here. This is the record.", "bk") +
    nd(1100, 50, 390, 160, "HCM Academy Results", "The completion report, filtered on Keywords containing HCMA-ORA.") +
    nd(1570, 50, 290, 200, "Completion dashboard", "On the site, for leaders. An administrator loads the export.") +
    nd(1570, 300, 290, 190, "Learners", "Enroll and learn in Oracle. Come back to the site any time for reference.", "gd") +
    '<svg width="1920" height="840" style="pointer-events:none">' + ar("M1562 395 H1500", 0, -20, "") + "</svg>",
    f"Dashed line: someone uploads or exports. Solid line: automatic, or built by the tools. Updated {DAY}.")
print(f"{N} courses, {MIN} min; changes: {len(BIG)} to create, move or rename; enroll link: {ENROLL or 'not yet'}")
for r in BIG: print(r["code"], r["title"], "|", "; ".join(r["change"]))
