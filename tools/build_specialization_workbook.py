# Builds docs/Oracle_Specialization_Build.xlsx: everything needed to build the Oracle HCM Specialization in Oracle Learning
# (see docs/Oracle_Specialization_Build.md), with live links to the HCM Academy site on Vercel.
# Run: python tools/build_specialization_workbook.py   (needs openpyxl)
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))
import course_content as CC, modules as M
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

SITE = "https://hcmacademy-two.vercel.app"
OUT = os.path.join("..", "docs", "Oracle_Specialization_Build.xlsx")
B = {c["slug"]: c for c in CC.COURSES}
BLACK, GOLD, CREAM = "1C1C1C", "CFAE70", "F7F3E8"
HEAD = Font(bold=True, color="FFFFFF"); HFILL = PatternFill("solid", fgColor=BLACK)
LINK = Font(color="1F4E79", underline="single"); THIN = Side(style="thin", color="D9D9D9")
SEC = {1: "Finding people and reading the record in Oracle.", 2: "Positions, requisitions, and hires in Oracle.",
       3: "Students, faculty, non-workers, and multiple assignments.", 4: "Off-cycle and watch list requests, and one-time and recurring payments in Individual Compensation.",
       5: "Assignments, salary, promotions, transfers, and separations.", 6: "Leave requests and absences in Oracle Absence Management.",
       7: "Costing, document records, and Oracle BI reports."}

def clean(s):
    return re.sub(r"\s*[\u2013\u2014]\s*", ", ", re.sub(r"<[^>]+>", "", str(s or ""))).strip()

def first_sentence(c):
    t = clean(c.get("use_when") or (c.get("intro") or [""])[0])
    return t if len(t) < 240 else t[:237].rsplit(" ", 1)[0] + "..."

def sheet(wb, title, headers, rows, widths, links=(), first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    ws.append(headers)
    for c in ws[1]:
        c.font, c.fill = HEAD, HFILL
        c.alignment = Alignment(vertical="center", wrap_text=True)
    for r in rows:
        ws.append(r)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=True)
            c.border = Border(bottom=THIN)
            if c.column in links and isinstance(c.value, str) and c.value.startswith("http"):
                c.hyperlink, c.font = c.value, LINK
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.row_dimensions[1].height = 30
    return ws

# Walk the catalog once.
oracle, everything, soon = [], [], []
# Courses added after the Specialization was built in Oracle (Dec 15, 2026) get the next free code in their section,
# so the codes already in Oracle never change.
ADDED_LATER = {"student-expense-only": "HCMA-ORA-308", "hire-faculty": "HCMA-ORA-309", "create-position-faculty": "HCMA-ORA-310",
               "hire-interns": "HCMA-ORA-311", "additional-compensation": "HCMA-ORA-405",
               "non-exempt-leave": "HCMA-ORA-604", "leave-status-updates": "HCMA-ORA-605", "absence-records": "HCMA-ORA-606", "benefits-pto-eligibility": "HCMA-ORA-607"}
PINNED = {"off-cycle-payment": "HCMA-ORA-404",   # keeps its code after HCMA-ORA-401 to 403 were retired (Dec 16, 2026)
          # keep their codes after HCMA-ORA-505 and 506 were retired (Dec 16, 2026)
          "voluntary-termination": "HCMA-ORA-507", "involuntary-termination": "HCMA-ORA-508",
          "reduction-in-force": "HCMA-ORA-509", "end-assignment-vs-terminate": "HCMA-ORA-510"}
RETIRED_CODES = [("HCMA-ORA-401", "Add a one-time payment"), ("HCMA-ORA-402", "Add a staff supplement"), ("HCMA-ORA-403", "Process grossed-up additional compensation"),
                 ("HCMA-ORA-505", "Promote an employee"), ("HCMA-ORA-506", "Transfer or promote, with or without a requisition")]
for si, s in enumerate(M.SECTIONS, 1):
    k = 0
    for m in s["modules"]:
        for l in m["lessons"]:
            if not isinstance(l, str):
                soon.append((si, s["title"], m["title"], clean(l.get("soon")), clean(l.get("d", ""))))
                continue
            c = B[l]
            title = clean(f"{c['title_pre']} {c['title_em']}")
            page = f"{SITE}/courses/{l}/"
            vid = f"{SITE}/courses/{l}/video/{l}.mp4"
            poster = f"{SITE}/courses/{l}/video/{l}.jpg"
            has_vid = os.path.exists(os.path.join("..", "courses", l, "video", f"{l}.mp4"))
            is_ora = "Oracle" in c.get("system", "")
            mins = int(str(c.get("time", "0")).split()[0] or 0)
            row = dict(si=si, sec=s["title"], mod=m["title"], slug=l, title=title, sys=clean(c.get("system")), mins=mins,
                       page=page, vid=vid if has_vid else "", poster=poster if has_vid else "", has_vid=has_vid,
                       steps=len(c.get("steps", [])), quiz=len(c.get("quiz", [])), desc=first_sentence(c), ora=is_ora)
            if is_ora:
                if l in ADDED_LATER:   # keeps the codes already entered in Oracle; the course is placed in order, numbered last
                    row["code"] = ADDED_LATER[l]; row["order"] = 0
                else:
                    k += 1
                    row["code"] = PINNED.get(l, f"HCMA-ORA-{si}{k:02d}"); row["order"] = k
                oracle.append(row)
            everything.append(row)

import json
BANK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assessment_bank.json'), encoding='utf-8'))
wb = Workbook()

# 1. Read me
ws = sheet(wb, "Read me", ["Item", "Value"], [
    ["Workbook", "Oracle HCM Specialization: build sheet for Oracle Learning"],
    ["Updated", "Dec 16, 2026"],
    ["Retired Dec 16, 2026", "; ".join(f"{c} {t}" for c, t in RETIRED_CODES) + ". HCMA-ORA-401 to 403 are replaced by HCMA-ORA-405 Add additional compensation. HCMA-ORA-505 and 506 are replaced by Transfers and promotions: email PEBC for clearance, a process course outside Oracle with no code. Remove them from the Specialization in Oracle."],
    ["Build guide", "docs/Oracle_Specialization_Build.md (step by step)"],
    ["HCM Academy site", SITE + "/"],
    ["Specialization", f"Oracle HCM Specialization: 7 sections, {len(oracle)} courses, about {sum(r['mins'] for r in oracle)} minutes"],
    ["Structure", "Specialization > Section (complete all) > Course > Self-paced offering > Activity 1 video (tracked), Activity 2 course page web link"],
    ["Sheets", "Read me | Settings | Build checklist | Assessments (Section 0 pre and Section 8 post, SCORM) | one tab per section (1 to 7), each with its modules and every topic"],
    ["Assessments", f"Pre-assessment first (not graded) and post-assessment last ({int(BANK['pass'] * 100)}% to pass), one SCORM file each; the post shows growth from pre to post"],
    ["Video links", "A course with no video link yet has its video in production; the column fills in when the workbook is rebuilt."],
    ["Labels", "Menu names follow standard Oracle Learning (Redwood). Confirm against Vanderbilt's Oracle in the test environment first."],
], [22, 110], links=(2,), first=True)

# 2. Settings
sheet(wb, "Settings", ["Setting", "Value", "Notes"], [
    ["Specialization title", "Oracle HCM Specialization", ""],
    ["Short description", "Every Oracle HCM transaction an HCM at Vanderbilt performs, with a narrated walkthrough, a job aid, and a check for each.", ""],
    ["Status", "Active; hidden from the catalog until testing is done", ""],
    ["Start date", "Launch date", "No end date"],
    ["Completion rule", "Complete all sections", ""],
    ["Section rule", "Complete all courses in the section", "Any order; Section 1 recommended first"],
    ["Audience", "HCMs and HR partners who enter transactions in Oracle HCM", "Confirm the audience rule with HRIS"],
    ["Access", "Self-enroll (Recommended) at launch", ""],
    ["Required assignment", "New HCMs, due 90 days after the role starts", "Learning Assignments > Create > Required"],
    ["Course code", "HCMA-ORA-SNN in Keywords", "S = section, NN = order. Oracle assigns its own course number."],
    ["Offering", "Self-paced, English, no end date, no capacity, no approval", ""],
    ["Activity 1", "Video content item (upload the .mp4)", "Complete when watched (90% if asked)"],
    ["Activity 2", "Web link to the course page", "Learner marks complete (or On launch)"],
    ["Course completion", "All required activities", ""],
    ["Reporting", "OTBI: Learning - Learning Enrollment and Completion Real Time", "Filter on the Specialization title or Keywords HCMA-ORA"],
], [24, 70, 55])

# 3. Build checklist
steps = [
    (1, "Decide the settings", "Settings sheet", "Once"),
    (2, "Load the content: one video and one web link per course", "My Client Groups > Learning > Learning Content > Create", f"{len(oracle)} times, or a bulk load"),
    (3, "Create the courses, each with a self-paced offering and two activities", "My Client Groups > Learning > Courses > Create", f"{len(oracle)} times"),
    (4, "Create the Specialization, its 7 sections plus Section 0 Pre-Assessment and Section 8 Post-Assessment, and add the courses in order", "My Client Groups > Learning > Specializations > Create", "Once"),
    (5, "Set access (self-enroll) and the required assignment for new HCMs", "Specialization > Access; Learning Assignments > Create > Required", "Once"),
    (6, "Test with a test learner, then publish; repeat in production", "Test environment, then production", "Once"),
    (7, "Keep it current as process documents change", "Re-upload a video version only if the video changed", "As needed"),
    (8, "Report on enrollment and completion", "OTBI: Learning - Learning Enrollment and Completion Real Time", "Monthly"),
]
ws = sheet(wb, "Build checklist", ["Step", "What", "Where in Oracle", "How often", "Owner", "Status", "Date done"],
           [[*s, "", "", ""] for s in steps], [7, 60, 60, 22, 18, 14, 12])
dv = DataValidation(type="list", formula1='"Not started,In progress,Done,Blocked"', allow_blank=True)
ws.add_data_validation(dv); dv.add("F2:F9")

# 3b. The two assessments, each its own SCORM file (tools/build_scorm.py writes them to dist/assessments/)
ws = sheet(wb, "Assessments", ["Section", "Course title", "Code", "SCORM file (2004; 1.2 also built)", "Questions", "Completion", "What the LMS gets", "Content loaded", "Course created", "In Specialization", "Tested", "Notes"], [
    ["0 Pre-Assessment", "HCM Academy Pre-Assessment", "HCMA-ORA-PRE", "HCM_Academy_00_Pre-Assessment_SCORM_2004.zip",
     f"{len(BANK['pre'])}: {len(BANK['pre']) // 7} per section", "Completed when submitted; not graded",
     "Score; each answer as an interaction", "", "", "", "", ""],
    ["8 Post-Assessment", "HCM Academy Post-Assessment", "HCMA-ORA-POST", "HCM_Academy_08_Post-Assessment_SCORM_2004.zip",
     f"{len(BANK['final'])}: {len(BANK['final']) // 7} per section", f"Passed at {int(BANK['pass'] * 100)}% ({-(-len(BANK['final']) * int(BANK['pass'] * 100) // 100)} of {len(BANK['final'])}); one retake; a second failure closes it and flags the manager notification",
     "Score, passed or failed, the pre-assessment score, each answer as an interaction; the learner sees growth by section", "", "", "", "", ""],
], [18, 30, 16, 46, 18, 34, 50, 14, 14, 16, 12, 30])
for col in "HIJK":
    dv = DataValidation(type="list", formula1='"Not started,In progress,Done,Blocked"', allow_blank=True)
    ws.add_data_validation(dv); dv.add(f"{col}2:{col}3")

# 4. One tab per section: every module, then every topic in it (live courses and coming-soon lessons).
HDR = ["Module", "Topic", "Status", "In Oracle Specialization", "Code", "Effort (min)", "Steps", "Quiz questions", "What it covers",
       "Course page", "Video", "Cover image", "Video status", "Content loaded", "Course created", "Offering active", "Added to section", "Tested", "Notes"]
WID = [30, 44, 12, 12, 14, 9, 7, 9, 60, 50, 55, 55, 13, 11, 11, 11, 11, 9, 30]
MODFILL, MODFONT = PatternFill("solid", fgColor=GOLD), Font(bold=True, color=BLACK)
for si, s in enumerate(M.SECTIONS, 1):
    rs = [r for r in everything if r["si"] == si]
    ws = wb.create_sheet(f"{si} {s['short']}"[:31])
    ws.append([f"Section {si}: {s['title']}"]); ws["A1"].font = Font(bold=True, size=14)
    ws.append([f"{SEC[si]}  Section page: {SITE}/sections/{s['id']}/  |  {len(s['modules'])} modules, "
               f"{len(rs)} courses ({sum(1 for r in rs if r['ora'])} in the Oracle Specialization), "
               f"{sum(1 for x in soon if x[0] == si)} coming soon"])
    ws["A2"].hyperlink = f"{SITE}/sections/{s['id']}/"
    ws.append([]); ws.append(HDR)
    for c in ws[4]:
        c.font, c.fill = HEAD, HFILL
        c.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[4].height = 30
    for m in s["modules"]:
        ws.append([m["title"]])
        for c in ws[ws.max_row][:len(HDR)]:
            c.fill = MODFILL; c.font = MODFONT
        for l in m["lessons"]:
            if isinstance(l, str):
                r = next(x for x in rs if x["slug"] == l)
                ws.append(["", r["title"], "Live", "Yes" if r["ora"] else "No", r.get("code", ""), r["mins"], r["steps"], r["quiz"],
                           r["desc"], r["page"], r["vid"], r["poster"],
                           ("Live" if r["has_vid"] else "In production"), *([""] * 6)])
            else:
                ws.append(["", clean(l.get("soon")), "Coming soon", "", "", int(str(l.get("time", "0")).split()[0] or 0), "", "",
                           clean(l.get("d", "")), "", "", "", "", *([""] * 6)])
                for c in ws[ws.max_row][:len(HDR)]:
                    c.font = Font(italic=True, color="7F7F7F")
            row = ws[ws.max_row]
            for c in row[:len(HDR)]:
                c.alignment = Alignment(vertical="top", wrap_text=True); c.border = Border(bottom=THIN)
            for c in row[9:12]:
                if isinstance(c.value, str) and c.value.startswith("http"):
                    c.hyperlink, c.font = c.value, LINK
    for i, w in enumerate(WID, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    dv = DataValidation(type="list", formula1='"Not started,In progress,Done,Blocked,N/A"', allow_blank=True)
    ws.add_data_validation(dv); dv.add(f"N5:R{ws.max_row}")
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:{get_column_letter(len(HDR))}{ws.max_row}"

wb.save(OUT)
print(f"wrote {os.path.abspath(OUT)}: {len(oracle)} Specialization courses, {len(everything)} courses, {len(soon)} coming soon")
