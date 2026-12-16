#!/usr/bin/env python3
"""Build docs/HCM_Academy_Open_Questions.xlsx: every open item from the courses, as questions grouped by the owner team that
answers them, with repeats merged (one question, every course it affects). Same items as the Section Audit's
"Open items to confirm" column. Sheets: How to use, Summary, one per team, Needs a source.
Run: python3 tools/build_open_questions.py (after build_courses.py)."""
import html, os, re, sys
from collections import Counter, OrderedDict
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from course_content import COURSES, VERIFY  # noqa: E402
import governance as G  # noqa: E402
ROOT = os.path.dirname(HERE)
SITE = "https://hcmacademy-two.vercel.app/"
OUT = os.path.join(ROOT, "docs", "HCM_Academy_Open_Questions.xlsx")
BY = {c["slug"]: c for c in COURSES}
BLACK, GOLD, CREAM, SAND = "1C1C1C", "CFAE70", "F5F3EF", "E0D5C0"

# course topics in landing page order (as in build_section_audit.py)
landing = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
ROWS = []
for m in re.finditer(r'<section class="card[^"]*" id="([a-z]+)" data-short="([^"]*)">(.*?)</section>', landing, re.S):
    body = m.group(3)
    sec = html.unescape(re.search(r'<span class="no"[^>]*>(\d+)</span>', body).group(1) + " " + re.search(r"<h3>(.*?)</h3>", body).group(1))
    for li in re.finditer(r'<li([^>]*)><span class="nm"><span class="tt">(.*?)</span>', body, re.S):
        attrs, title = li.group(1), html.unescape(li.group(2))
        if "data-see" in attrs or "data-assess" in attrs: continue
        slug = (re.search(r'data-course="([^"]+)"', attrs) or [None, None])[1]
        ROWS.append(dict(sec=sec, title=title, slug=slug))


def before_items(slug):
    b = G.before(slug)
    if not b: return []
    out = [b[k] for k in ("docs_gap", "confirm") if b.get(k)]
    if "To confirm" in b["approves"]: out.append("The approval chain for this transaction")
    if b["docs"]: out.append("Which of these are required and which optional: " + "; ".join(d for d, _ in b["docs"]))
    return out


def items(c):
    raw = [w.replace("Open item: ", "") for w in c["watch"] if w.startswith("Open item")] + VERIFY.get(c["slug"], []) + before_items(c["slug"])
    out = []
    for i in G.fold_items(list(dict.fromkeys(raw))):
        i = i.strip().rstrip(".")
        out.append(i[0].upper() + i[1:])
    return out


# owner text -> teams, in the order named; the first named team answers, the rest are listed as also involved
TEAMS = OrderedDict([
    ("HRIS", ("HRIS",)),
    ("Payroll", ("Payroll",)),
    ("Talent Acquisition", ("Internal Talent Acquisition",)),
    ("Compensation", ("Compensation",)),
    ("Leave and Benefits", ("Leave team", "Benefits and Leave")),
    ("EC and Employee Relations", ("EC", "Employee Relations")),
    ("Background checks and I-9", ("PEBC", "People Solutions Desk")),
    ("DSA and VUIT", ("DSA", "VUIT")),
    ("Needs an owner", ()),
])


def teams_of(owner):
    owner = owner or ""
    hits = []
    for team, keys in TEAMS.items():
        pos = [owner.find(k) for k in keys if re.search(r"\b" + re.escape(k) + r"\b", owner)]
        if pos: hits.append((min(pos), team))
    return [t for _, t in sorted(hits)] or ["Needs an owner"]


SCREEN = ("super-user", " path", " label", "page", "screen", "section names", "list values", "field", "recording")
def kind(q):
    if re.match(r"(Add|Bring back|Explain|Publish)\b", q): return "Content to add"
    return "Screen check" if any(k in q.lower() for k in SCREEN) else "Rule or owner"


def norm(q):
    q = re.sub(r"\(.*?\)", "", q.lower())
    q = re.sub(r"\b(confirm|that|the|a|an|this|your|vanderbilt's|vanderbilt)\b", " ", q)
    return re.sub(r"[^a-z0-9]+", " ", q).strip()


Q, NEED = OrderedDict(), []
for r in ROWS:
    c = BY.get(r["slug"]) if r["slug"] else None
    if not c:
        NEED.append(r); continue
    owner = G.owner(c)
    tms = teams_of(owner)
    for q in items(c):
        k = norm(q)
        e = Q.setdefault(k, dict(q=q, courses=[], secs=[], slugs=[], votes=Counter(), also=set()))
        e["courses"].append(r["title"]); e["slugs"].append(r["slug"])
        if r["sec"] not in e["secs"]: e["secs"].append(r["sec"])
        e["votes"][tms[0]] += 1; e["also"].update(tms[1:])
for e in Q.values():
    e["team"] = e["votes"].most_common(1)[0][0]
    e["also"] = sorted((e["also"] | set(e["votes"])) - {e["team"]})

# what the course says now: the closest sentences in the affected courses' steps, watch-outs, and intro
STOP = set("the a an of to in is it and or for on at by you your with that this be are as from not do does can if then than they their its who what which "
           "whether how when where confirm vanderbilt vanderbilt's exact each any must still yet hcm hcms oracle add sees see".split())
toks = lambda s: {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def units(c, opens):
    out = []
    for i, st in enumerate(c["steps"], 1):
        for t in [st["t"], st.get("d", "")] + list(st.get("sub") or []):
            out += [(f"Step {i}", x) for x in re.split(r"(?<=[.!?])\s+", t) if x]
    out += [("Watch-outs", w) for w in c["watch"] if not w.startswith("Open item")]
    out += [("Intro", c[k]) for k in ("intro", "use_when") if isinstance(c.get(k), str)]
    return [(loc, x) for loc, x in out if x.strip().rstrip(".") not in opens]


# Answers given by the course owner in the build sessions; the course and video already reflect them.
ANSWERED = {
    "employment model (single vs. multiple assignments)": (
        "Staff hold only one assignment. More than one assignment applies to students and faculty.", "Course owner", "Dec 16, 2026"),
    "Compliance Request Form and which populations use it": (
        "Populations hired without a requisition, including direct-hire faculty and early faculty hires who need a background check. "
        "PEBC (the Pre-Employment Background Check team) runs the check.", "Course owner", "Dec 16, 2026"),
}


def says_now(q, slugs):
    if "super-user" in q:
        return "Each course shows the Our Workforce path and quick action as recorded with super-user access; regular HCM access is unconfirmed."
    qt, hits = toks(q), []
    for sl in dict.fromkeys(slugs):
        c = BY[sl]; opens = set(items(c))
        for loc, sen in units(c, opens):
            n = len(qt & toks(sen))
            if n >= 2 and n >= 0.3 * len(qt): hits.append((n / max(1, len(qt)) ** .5 + n * .1, sl, loc, sen))
    if not hits: return "Not in the course yet."
    hits.sort(key=lambda h: -h[0])
    many = len(dict.fromkeys(slugs)) > 1
    pick, seen = [], set()
    for h in hits:
        if h[3] in seen or (pick and h[0] < .8 * pick[0][0]) or len(pick) == 2: continue
        seen.add(h[3]); pick.append(h)
    return "\n".join((BY[h[1]]["name"] + ", " if many else "") + f"{h[2]}: {h[3]}" for h in pick)


# workbook
wb = Workbook()
thin = Side(style="thin", color=SAND); BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEADF, HEADFILL = Font(name="Arial", bold=True, color=GOLD, size=10), PatternFill("solid", fgColor=BLACK)
INPUT = PatternFill("solid", fgColor="FFFDF7"); WRAP = Alignment(wrap_text=True, vertical="top")
F = lambda **k: Font(name="Arial", size=10, **k)


def header(ws, cols):
    for i, (name, w) in enumerate(cols, 1):
        c = ws.cell(row=1, column=i, value=name); c.fill, c.font = HEADFILL, HEADF
        c.alignment = Alignment(wrap_text=True, vertical="center"); ws.column_dimensions[c.column_letter].width = w
    ws.freeze_panes = "C2"; ws.row_dimensions[1].height = 30


how = wb.active; how.title = "How to use"
how.column_dimensions["A"].width = 4; how.column_dimensions["B"].width = 110
lines = [("HCM Academy: open questions for owner teams", True),
         ("Every open item from the courses, as one list per team. A question that several courses raise appears once, with every course it affects.", False),
         ("", False),
         ("1. Open your team's sheet. The Summary sheet shows how many questions each team has.", False),
         ("2. Read What the course says now. If it is right, type Correct in Answer; if not, type the right answer. Then fill in Answered by, and set Status to Answered or Not applicable.", False),
         ("3. Also involves names other teams that share the course; check with them if the answer is theirs.", False),
         ("4. Screen check questions are answered fastest in a recorded demo of Vanderbilt's Oracle.", False),
         ("5. Needs a source lists course topics with no content yet: point us to an SME session, guide, or recording.", False),
         ("", False),
         ("Send the finished sheet back to the HCM Academy team; answers go into the course videos first, then the steps.", False),
         (f"Built {__import__('datetime').date.today():%b %-d, %Y} from the live courses at {SITE}", False)]
for i, (t, b) in enumerate(lines, 2):
    c = how.cell(row=i, column=2, value=t); c.font = Font(name="Arial", size=14 if b else 10, bold=b); c.alignment = WRAP

summ = wb.create_sheet("Summary")
header(summ, [("Team", 30), ("Questions", 12), ("Screen checks", 14), ("Rules or owners", 15), ("Content to add", 14), ("Answered", 12), ("% done", 10)])
summ.freeze_panes = "A2"

ST = DataValidation(type="list", formula1='"Open,Answered,Not applicable"', allow_blank=True)
COLS = [("ID", 8), ("Question", 60), ("What the course says now", 70), ("Type", 14), ("Courses it affects", 46), ("Section", 26), ("Links", 46), ("Also involves", 22),
        ("Answer", 60), ("Answered by", 18), ("Date", 12), ("Status", 14)]
n_id = 0
for ti, team in enumerate(TEAMS):
    qs = [e for e in Q.values() if e["team"] == team]
    if not qs: continue
    ws = wb.create_sheet(team[:31]); header(ws, COLS)
    dv = DataValidation(type="list", formula1='"Open,Answered,Not applicable"', allow_blank=True); ws.add_data_validation(dv)
    qs.sort(key=lambda e: (-len(e["courses"]), e["secs"][0], e["q"]))
    for e in qs:
        n_id += 1
        ans = next((v for k, v in ANSWERED.items() if k in e["q"]), None)
        row = [f"Q{n_id:03d}", e["q"], says_now(e["q"], e["slugs"]), kind(e["q"]), "\n".join(dict.fromkeys(e["courses"])), "\n".join(e["secs"]),
               "\n".join(dict.fromkeys(SITE + "courses/" + s + "/" for s in e["slugs"])), ", ".join(e["also"])] + (list(ans) + ["Answered"] if ans else ["", "", "", "Open"])
        ws.append(row)
        rr = ws.max_row
        for ci in range(1, len(COLS) + 1):
            cell = ws.cell(row=rr, column=ci); cell.alignment = WRAP; cell.font = F(); cell.border = BORDER
            if ci >= 9: cell.fill = INPUT
        dv.add(f"L{rr}")
    last = ws.max_row
    r = summ.max_row + 1
    summ.cell(row=r, column=1, value=team)
    summ.cell(row=r, column=2, value=f"=COUNTA('{ws.title}'!B2:B{last})")
    summ.cell(row=r, column=3, value=f"=COUNTIF('{ws.title}'!D2:D{last},\"Screen check\")")
    summ.cell(row=r, column=4, value=f"=COUNTIF('{ws.title}'!D2:D{last},\"Rule or owner\")")
    summ.cell(row=r, column=5, value=f"=COUNTIF('{ws.title}'!D2:D{last},\"Content to add\")")
    summ.cell(row=r, column=6, value=f"=COUNTIF('{ws.title}'!L2:L{last},\"Answered\")+COUNTIF('{ws.title}'!L2:L{last},\"Not applicable\")")
    summ.cell(row=r, column=7, value=f"=IFERROR(F{r}/B{r},0)").number_format = "0%"
r = summ.max_row + 1
summ.cell(row=r, column=1, value="All teams").font = F(bold=True)
for col in "BCDEF":
    summ[f"{col}{r}"] = f"=SUM({col}2:{col}{r - 1})"
summ[f"G{r}"] = f"=IFERROR(F{r}/B{r},0)"; summ[f"G{r}"].number_format = "0%"
for row in summ.iter_rows(min_row=2):
    for c in row:
        c.border = BORDER
        if c.font != F(bold=True): c.font = F(bold=c.row == r)

ns = wb.create_sheet("Needs a source")
header(ns, [("Course topic", 50), ("Section", 30), ("What we need", 50), ("Who can provide it", 26), ("Source sent (link or file)", 40), ("Status", 14)])
dv = DataValidation(type="list", formula1='"Open,Sent,Not needed"', allow_blank=True); ns.add_data_validation(dv)
for x in NEED:
    ns.append([x["title"], x["sec"], "An SME session, guide, or recording that covers this topic", "", "", "Open"])
    for c in ns[ns.max_row]: c.alignment = WRAP; c.font = F(); c.border = BORDER
    for c in ns[ns.max_row][3:5]: c.fill = INPUT
    dv.add(f"F{ns.max_row}")

wb.save(OUT)
by_team = Counter(e["team"] for e in Q.values())
print(f"wrote {OUT}: {len(Q)} questions (from {sum(len(e['courses']) for e in Q.values())} course items), "
      f"{len(NEED)} topics need a source; " + ", ".join(f"{t} {n}" for t, n in by_team.most_common()))
