"""Final internal review, Dec 23, 2026 (the "Final Internal Review" sheet and the course owner's reorder note).

early() runs before the step titles are matched to the video captions, because three videos gained, lost or reordered
steps: voluntary termination (the UKG timesheet comes first for non-exempt employees), interns (unpaid from start to
finish, then paid), and end an assignment (the non-exempt step moved to voluntary termination).
apply() runs last and holds every text change. Rules: no em or en dashes; fictional names only.
"""
import copy, json, os, re

CHANGED_ON = "Dec 23, 2026"
HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = {}

VT_STEP = {"t": "Non-exempt? Their UKG timesheet must be fully submitted and approved before you terminate.",
           "d": "Before you terminate a non-exempt employee, make sure their UKG timesheet is fully submitted and approved. "
                "The termination removes their assignment codes from UKG, so afterward they can't submit or finalize a timesheet."}


def _lines(scene):
    return json.load(open(os.path.join(HERE, "video", "narration", scene + ".json"), encoding="utf-8"))["script"]


def _plain(t):
    for a, b in (("H C M", "HCM"), ("student I D", "student ID"), ("Fact Sheet seventy-one", "Fact Sheet #71"), ("such as twenty.", "such as 20."),
                 ("Hire, Non-Employment Status", "Hire - Non-Employment Status"), ("Active, No Payroll", "Active - No Payroll"),
                 ("Active, Payroll Eligible", "Active - Payroll Eligible"), ("Drives for the university", "Drives for University")):
        t = t.replace(a, b)
    return t


def _set(c, steps):
    c["steps"] = steps
    c["detailed"]["steps"] = [dict(copy.deepcopy(s), img=f"step-{i:02d}.jpg") for i, s in enumerate(steps, 1)]


def early(COURSES, VERIFY):
    by = {c["slug"]: c for c in COURSES}
    c = by.get("voluntary-termination")
    if c and len(c["steps"]) == 14:
        _set(c, c["steps"][:1] + [dict(VT_STEP)] + c["steps"][1:])
    c = by.get("end-assignment-vs-terminate")
    if c and len(c["steps"]) == 12:
        assert c["steps"][9]["t"].startswith("Non-exempt?"), c["steps"][9]["t"]
        _set(c, c["steps"][:9] + c["steps"][10:])
    c = by.get("hire-interns")
    if c and len(c["steps"]) == 18:
        import steps_follow_videos_dec16 as SFV
        caps, say = SFV.captions("video/hire-interns.mp4"), _lines("hire-interns")
        assert len(caps) == 23 and len(say) == 25
        _set(c, [{"t": caps[n], "d": _plain(say[n])} for n in range(1, 24)])


BEN = "benefits-pto-eligibility"
R = "Reviewer notes: "

# plain wording, everywhere
SWAPS = [("The Shared Administrative Calendar", "VU Payroll Calendar"), ("Shared Administrative Calendar", "VU Payroll Calendar"),
         ("HR/Payroll Calendar", "VU Payroll Calendar"), ("HR/Payroll calendar", "VU Payroll Calendar"),
         ("your EC (people advisor)", "your People Advisor"), ("Your EC (people advisor)", "Your People Advisor"),
         ("engagement consultant (EC)", "People Advisor"), ("an engagement consultant", "a People Advisor"),
         ("engagement consultant", "People Advisor"), ("Engagement consultant", "People Advisor"),
         ("people advisor", "People Advisor"), ("union employees", "union workers"), ("union employee", "union worker"),
         ("Union employees", "Union workers")]
SKIP = {"slug", "src", "poster", "img", "sources", "source", "docs", "links", "module"}


def _word(t):
    for a, b in SWAPS: t = t.replace(a, b)
    return re.sub(r"\bEC\b", "People Advisor", t)


def _walk(o, key=None):
    if isinstance(o, str): return _word(o)
    if isinstance(o, dict): return {k: (v if k in SKIP else _walk(v, k)) for k, v in o.items()}
    if isinstance(o, list): return [_walk(v) for v in o]
    if isinstance(o, tuple): return tuple(_walk(v) for v in o)
    return o


def _step(c, n, t=None, d=None, sub=None, has=None):
    """Change step n (1-based) and its job aid row together. has: words the old step must hold."""
    s = c["steps"][n - 1]
    if has: assert has in s["t"] + " " + s.get("d", ""), (c["slug"], n, s["t"])
    if t is not None: s["t"] = t
    if d is not None: s["d"] = d
    if sub is not None: s["sub"] = sub
    rows = (c.get("detailed") or {}).get("steps")
    if rows:
        assert len(rows) == len(c["steps"]), c["slug"]
        rows[n - 1].update({k: copy.deepcopy(s[k]) for k in ("t", "d", "sub") if k in s})


def _watch(c, start, new):
    """Replace (or drop, new=None) the one watch-out that holds these words."""
    i = [k for k, w in enumerate(c["watch"]) if start in w]
    assert len(i) == 1, (c["slug"], start, len(i))
    if new is None: del c["watch"][i[0]]
    else: c["watch"][i[0]] = new


def _row(rows, first, new):
    i = [k for k, r in enumerate(rows) if r[0] == first]
    assert i, first
    for k in i: rows[k] = new


def add_benefits(COURSES, VERIFY):
    """The new Leave course. Runs before modules.apply, which needs every lesson to exist."""
    by = {c["slug"]: c for c in COURSES}
    import steps_follow_videos_dec16 as SFV
    base = by["exempt-time-off"]
    h = {k: copy.deepcopy(v) for k, v in base.items() if k != "module"}
    for k in ("pending", "table", "extra_tables", "videos", "before", "links"): h.pop(k, None)
    caps, say = SFV.captions(f"video/{BEN}.mp4"), _lines(BEN)
    assert len(caps) == 8 and len(say) == 10
    fix = lambda t: _plain(t).replace("P T O", "PTO").replace("U K G", "UKG").replace("V T S", "VTS").replace("V U", "VU").replace("F M L A", "FMLA") \
        .replace("one thousand two hundred fifty", "1,250").replace("thirty", "30").replace("twenty", "20").replace("twelve", "12")
    steps = [{"t": caps[n], "d": fix(say[n])} for n in range(1, 9)]
    steps[1]["sub"] = ["They can also cover legal spouses, children up to age 26, and other qualified dependents in the health, dental, vision, "
                       "life insurance, and AD&D plans.",
                       "To waive the default health plan, or choose another, they complete New Hire Enrollment in My VU Benefits within 30 days."]
    steps[3]["sub"] = ["Children up to age 26 and other qualified dependents can be covered in the health plan. Spouses are not eligible."]
    steps[6]["sub"] = ["The premium stays the same during the leave.",
                       "If employment ends later, COBRA continues the coverage at the full premium (employee plus employer) plus a 2 percent fee."]
    h.update(slug=BEN, name="Benefits and PTO Eligibility", title_pre="Benefits and PTO", title_em="eligibility", system="Oracle HCM and UKG",
             time="4 min", use_when="You need to know which benefits, PTO, and leave an employee is eligible for.",
             intro=["The Leave team makes the final decision on leave, and line managers approve PTO. Your part is to know what your employees are "
                    "eligible for, so their time off is tracked correctly in Oracle and UKG.",
                    "Two things decide most of it: the kind of position, and the hours the employee is regularly scheduled to work."],
             steps=steps, docs=[], sources=["Benefits Eligibility, Vanderbilt People Experience (from the course owner, Dec 23, 2026)"],
             detailed={"title": "Benefits and PTO eligibility, step by step",
                       "source": "Simulated screens. Names, numbers, and dates are fictional; check labels against your screen.",
                       "steps": [dict(copy.deepcopy(s), img=f"step-{i:02d}.jpg") for i, s in enumerate(steps, 1)]},
             video={"src": f"video/{BEN}.mp4", "poster": f"video/{BEN}.jpg", "title": "Benefits and PTO eligibility", "narrated": True, "kind": "sim"})
    h["links"] = [["Student health plan (SHIP), for students who do not meet these rules",
                   "https://www.vanderbilt.edu/stuaccts/insurance/health-insurance/"]]
    h["table"] = {"title": "Who is eligible for what", "head": ["Benefit", "Fully benefits eligible", "Partially benefits eligible"], "rows": [
        ["Who", "Regular faculty and staff, and term positions of six months or more, scheduled for 30 or more hours a week",
         "Regular faculty under 30 hours a week; regular and term non-exempt staff at 20 to under 30 hours; temporary faculty, VTS and flex staff, "
         "and student workers who average 30 or more hours a week"],
        ["Health, dental, and vision", "Yes. New hires get a default health plan", "Yes, but optional: no one is enrolled automatically"],
        ["Spouse on the health plan", "Yes", "No"], ["Children on the health plan", "Yes, up to age 26", "Yes, up to age 26"],
        ["PTO and holidays", "Yes. Faculty and postdocs follow their manuals", "Regular and term staff only. Not temporary or flex employees"],
        ["Flexible spending accounts, life insurance, and AD&D", "Yes", "No"],
        ["Short-term and long-term disability", "Yes. Faculty are not eligible for short-term disability", "No"],
        ["Auto, home, and pet insurance, and identity theft protection", "Yes", "Yes"], ["403(b) retirement plan", "Yes", "Yes"]]}
    h["watch"] = ["Check the position type and the scheduled hours first. They decide most of what an employee is eligible for.",
                  "Temporary and flex employees don't get PTO or holidays, even when they average 30 or more hours a week.",
                  "You don't decide leave. The Leave team decides FMLA and other leaves, and line managers approve PTO. Send leave questions to the Leave team.",
                  "PROF is the employee type code for professional exempt staff. Their time off is in Oracle, not UKG."]
    h["quiz"] = [
        dict(q="A regular staff member is scheduled for 32 hours a week. What are they?", o=["Fully benefits eligible", "Partially benefits eligible", "Not eligible"],
             a=0, why="A regular position at 30 or more hours a week is fully benefits eligible."),
        dict(q="A non-exempt staff member in a regular position works 24 hours a week. Can their spouse be on the health plan?",
             o=["Yes, any benefits eligible employee can cover a spouse", "No, spouses are not covered for partially eligible employees", "Only during open enrollment"],
             a=1, why="At 20 to under 30 hours they are partially eligible, and spouses are not eligible on that health plan."),
        dict(q="Who gets PTO and holidays?", o=["Every employee who averages 30 hours a week", "Temporary and flex employees", "Regular and term staff"],
             a=2, why="Regular and term staff are eligible, fully or partially. Temporary and flex employees are not."),
        dict(q="An employee has worked at Vanderbilt for eight months and asks about FMLA. What do you know?",
             o=["They don't meet the 12 months yet; the Leave team decides", "You can approve it if their manager agrees", "They qualify after 90 days"],
             a=0, why="FMLA needs 12 months at Vanderbilt and 1,250 hours worked in the last 12 months. The Leave team reviews it and decides."),
        dict(q="Where is a non-exempt employee's time off tracked?", o=["In Oracle", "In UKG", "In My VU Benefits"], a=1,
             why="Non-exempt time off is in UKG. Exempt time off is in Oracle.")]
    COURSES.insert(COURSES.index(base), h)
    VERIFY[BEN] = ["the PTO accrual rates and balances by employee type (the PTO screenshots were not in the file)"]
    NOTES[BEN] = "New short course: who is eligible for benefits, PTO, holidays, and FMLA, from People Experience's Benefits Eligibility document."


FACULTY = [   # Create a position for a faculty member: the text under each step, short and in the same words throughout
    "The faculty affairs team, or the dean's office, sends it. Create the position about a month ahead, so it is approved by the hire date.",
    "On the Home page, select Our Workforce, then Show More.",
    "Cancel and Submit stay at the top of the page.",
    "The position is then ready on the hire date, even when that date falls on a weekend.",
    "Status defaults to Active. Leave it.",
    "For example, College of Arts and Science. If you type too fast, the list can miss it.",
    "Paste the title, so the spelling matches the letter. You use the position number in Hire a faculty member.",
    "For example, 12740 - Economics.",
    "For example, Assistant, or 2035 for Assistant Professor. Job Code fills in.",
    "Use the building and floor where the faculty member will work, for example Calhoun Hall 4th Floor.",
    "The manager changes with the chair, so leave it blank.",
    "Leave Full time and Regular as they are.",
    "Standard Working Hours stay at 40, even for a part-time position.",
    "Leave both frequencies at Weekly. A faculty position is never pooled.",
    "A start or end time has stopped hires from processing.",
    "For example: Jordan Ellis, Econ. New hire as of 1/1/2027. The comment shows in the approval email.",
    "Created by Me is on the Oracle home screen. After approval, go to Hire a faculty member.",
]


def apply(COURSES, VERIFY):
    import governance as G
    by = {c["slug"]: c for c in COURSES}
    h = by[BEN]
    codes = next(t for t in by["leave-workflows"]["extra_tables"] if t["title"] == "PTO eligibility by employee type code")
    codes = copy.deepcopy(codes)
    codes["rows"] = [["PROF (professional exempt)" if r[0] == "PROF" else r[0], r[1]] for r in codes["rows"]]
    h["extra_tables"] = [codes]
    for c in COURSES:
        was = json.dumps({k: v for k, v in c.items() if k != "module"}, default=str)
        for k in list(c):
            if k not in SKIP: c[k] = _walk(c[k], k)
        now = json.dumps({k: v for k, v in c.items() if k != "module"}, default=str)
        if was != now and c["slug"] not in NOTES:
            NOTES[c["slug"]] = ("Same names everywhere: VU Payroll Calendar, People Advisor, and union workers.")
    for d in (G.BEFORE, VERIFY):
        for k in list(d): d[k] = _walk(d[k])
    own = lambda t: re.sub(r"\bEC\b", "People Advisors", t)
    G.OWNER_SCOPE = {own(k): own(v) for k, v in G.OWNER_SCOPE.items()}
    for k, v in list(G._BY_SLUG.items()): G._BY_SLUG[k] = own(v)
    for d in (G.CUTOFF, G.CUTOFF_SHORT):
        for k in list(d): d[k] = _walk(d[k])
    by = {c["slug"]: c for c in COURSES}
    by["payroll-cadence-by-state"]["sources"] = [_word(x).replace("VU Payroll Calendar; VU Payroll Calendar", "VU Payroll Calendar").replace("Hiring union workers", "Union Workers")
                                                 for x in by["payroll-cadence-by-state"]["sources"]]

    # ---- HCM Foundations
    c = by["what-is-an-hcm"]
    _step(c, 8, "Requisitions start with the facts. Then you create and submit them.",
          "Compensation and the People Advisors give you the documentation you need first, such as the compensation and the role. "
          "Then you, the HCM, create and submit the requisition.", has="create requisitions")
    _step(c, 9, d="The employee submits their time card, the manager approves it, and payroll locks it to process pay. You can also edit, submit, "
          "and approve time cards. Make sure managers do it by the deadline, or complete it for them if they can't.", has="own the hours")
    r = c["table"]["rows"]
    row = next(x for x in r if x[0] == "Create a requisition")
    row[1] = "You, once Compensation and the People Advisors give you the documentation, such as the compensation and the role."
    for x in r:
        if x[2] is None: x[2] = "To confirm: the approval path for this transaction."
        if x[0] == "Approve a time card": x[1] = "The employee submits their time card. You can also edit and submit it."
        if x[0] == "Approve a time card": x[2] = "The line manager approves it by the deadline, or you do if they can't. Payroll locks the time cards to process them."
        if x[0] == "Reduction in force": x[2] = x[2].replace("Your People Advisor must be engaged", "Your People Advisor must be involved")
    NOTES[c["slug"]] = (R + "HCMs create requisitions after Compensation and the People Advisors provide the documentation, and HCMs can edit, submit, "
                        "and approve time cards. The video says the same.")
    b = G.BEFORE["reduction-in-force"]; b["approves"] = b["approves"].replace("must be engaged", "must be involved")

    c = by["shared-calendar"]
    c.update(name="VU Payroll Calendar", title_pre="VU Payroll", title_em="Calendar")
    c["video"]["title"] = "VU Payroll Calendar"
    c["detailed"]["title"] = "Reading the VU Payroll Calendar, step by step"
    c["sources"] = [_word(x) for x in c["sources"]]
    VERIFY["shared-calendar"] = [x for x in VERIFY["shared-calendar"] if "what HCMs call" not in x] + ["who owns and maintains the VU Payroll Calendar"]
    NOTES[c["slug"]] = R + "the name is VU Payroll Calendar everywhere, in the course and the video."

    c = by["ferpa-for-staff"]
    _step(c, 1, d="Education records are records directly related to a student and kept by the school, such as transcripts, class schedules, grades, and "
          "disciplinary records. Student records live outside Oracle, in the student system.", has="YES, Vanderbilt's student system")
    NOTES[c["slug"]] = R + "student records live outside Oracle, in the student system. The repeated line before step 2 is gone from the video."

    c = by["i9-background-by-worker-type"]
    s = c["steps"][13]
    _step(c, 14, d=s["d"] + " After you submit the form, wait for the PEBC team to approve the clearance before you move forward.", has="Compliance Request Form")
    c["watch"].append("Submitting the Compliance Request Form is not clearance. Wait for PEBC to approve it before you move forward.")
    NOTES[c["slug"]] = R + "after the Compliance Request Form, wait for PEBC's approval before moving forward. Slide changes in the videos now match the audio."

    # ---- Hiring and positions
    c = by["job-architecture"]
    c["intro"][0] = c["intro"][0].replace("a basic HR framework", "an organizational framework")
    assert "an organizational framework" in c["intro"][0]
    NOTES[c["slug"]] = R + "job architecture is an organizational framework. The audio glitches in the video are fixed."

    c = by["hire-staff"]
    c.update(name="Hire a staff member", title_pre="Hire a staff", title_em="member")
    c["intro"] = ["This is an overview of the whole hiring process, from the compensation memo to costing on day one. The modules that follow go through "
                  "each step in detail.",
                  "Hiring is a chain: the position feeds the requisition, the requisition feeds the pending worker, and the conversion builds the "
                  "assignment and pay. An error early in the chain shows up in every step after it."]
    NOTES[c["slug"]] = (R + "this course now comes right after Job architecture, part two, as the overview of the hiring process. The modules after it cover each step.")

    c = by["compensation-memo"]
    c["intro"] = ["This is how you get the compensation memo for a new position. No staff or non-exempt position is approved, and no requisition goes "
                  "forward, without Compensation's pre-search memo. Get it first."]
    _step(c, 2, "Download the position description template and the position request form.",
          'Go to hr.vanderbilt.edu/forms and search for "position". Download the position description template, and the position request form that fits.',
          ["New position or vacant reclassification", "Filled reclassification"], has="position request form")
    NOTES[c["slug"]] = (R + "this is the memo for a new position. Step 2 names both downloads: the position description template and the position request form, "
                        "for a new position or vacant reclassification, or a filled reclassification.")
    for s_ in ("create-requisition", "background-checks", "convert-pending-worker"):
        NOTES[s_] = R + "the video and the step pictures now match the real Oracle screens."

    # ---- Special populations
    c = by["service-free-stipend"]
    c["intro"][1] = ("You add the assignment for one month, starting on the first. After the Chief Business Officer and HRS approve it, you enter the "
                     "costing on the new assignment.")
    _step(c, 6, d="Choose the unit the student or faculty member will be sitting in. Then pick the position that matches the stipend, for example Service "
          "Free Stipend GLI for a travel grant. Select Continue.", has="Graduate Education")
    _step(c, 10, d="The line manager comes from the position. Change it to the manager named in the initial request, or to a line manager in the department "
          "they'll be supporting. Save, and select Continue.", has="Graduate School's manager")
    _step(c, 15, d="Say what the stipend is, who it's for, the department, and the month, for example GLI Travel Grant, January 2027. Attach the "
          "documentation from the transaction request that shows the amount, because this affects payroll. Select Submit. The Chief Business Officer "
          "approves it, then HRS reviews it, and Oracle sends you a notification.", has="Select Submit")
    r = c["table"]["rows"]
    _row(r, "Business Unit", ["Business Unit", "The unit the student or faculty member will be sitting in"])
    _row(r, "Position", ["Position", "The one that matches the stipend, for example Service Free Stipend GLI, Service-Free Stipend PhD Award, or Service-Free Stipend NSF"])
    _row(r, "Line manager", ["Line manager", "The manager named in the initial request, or a line manager in the department they'll be supporting"])
    r.append(["Attachment", "The documentation from the transaction request that shows the amount"])
    q = c["quiz"][2]; assert "Business Unit" in q["q"]
    q.update(o=["The unit they will be sitting in, Service-Free Award", "Always Graduate Education, Service-Free Award", "The unit they will be sitting in, Hire Employment"],
             a=0, why="The Business Unit is whichever unit the student or faculty member will be sitting in. The reason is Service-Free Award.")
    c["watch"].append("A stipend affects payroll, so attach the documentation from the transaction request that shows the amount.")
    b = G.BEFORE["service-free-stipend"]
    b["docs"] = list(b["docs"]) + [("The documentation from the transaction request that shows the amount", "Attach")]
    b["checks"] = [("Reason Service-Free Award, the Business Unit they will be sitting in, the right Service Free Stipend position." if "Graduate Education" in x else
                    "Default Expense Account with account 6740; line manager from the initial request, or in the department they'll be supporting."
                    if "Graduate School's manager" in x else x) for x in b["checks"]]
    VERIFY[c["slug"]] = [x for x in VERIFY[c["slug"]] if "Graduate Education" not in x and "Graduate School's line manager" not in x]
    NOTES[c["slug"]] = (R + "the Business Unit is wherever the student or faculty member will be sitting, the line manager comes from the request or the department "
                        "supported, and the documentation with the amount is attached. The Graduate School wording is gone.")

    c = by["create-position-faculty"]
    assert len(c["steps"]) == len(FACULTY) == 17
    for n, d in enumerate(FACULTY, 1): _step(c, n, d=d)
    NOTES[c["slug"]] = R + "the text under each step is shorter, with the same words and capitals throughout."

    c = by["hire-interns"]
    c["intro"] = ["Use Create Work Relationship for every intern. This course sets up an unpaid intern from start to finish first (steps 2 to 17), then a paid "
                  "intern (steps 18 to 23).", c["intro"][1],
                  "Consult your People Advisor about every intern, so the person is classified correctly. This matters most when you plan to set the "
                  "internship up as unpaid."]
    t = c["table"]; assert t["head"] == ["Item", "Paid intern", "Unpaid intern"]
    t.update(title="Unpaid vs. paid at a glance", head=["Item", "Unpaid intern", "Paid intern"], rows=[
        ["Status", "Not an employee, only if the intern is the primary beneficiary", "Employee"],
        ["Pay", "None; no expectation of pay", "At least minimum wage and overtime"],
        ["Info to include", "Payroll details and Salary off", "Payroll details and Salary on, from the requisition"],
        ["Assignment", "Active - No Payroll, Person Type Affiliate", "Active - Payroll Eligible, Person Type Student Worker"],
        ["New hire report", "Excluded", "Included: a paid intern is an employee"]])
    NOTES[c["slug"]] = R + "unpaid interns from start to finish first, then paid interns, in the video and the steps. People Advisors are named as the contact."

    c = by["union-employees"]
    c.update(name="Union Workers", title_pre="Union", title_em="workers")
    c["detailed"]["title"] = "Union worker hire, step by step"
    NOTES[c["slug"]] = R + "the course is now called Union Workers."
    NOTES["ferdc"] = R + "step 9 in the video now finishes before the next section, and the audio glitches are fixed."
    NOTES["hire-non-worker"] = R + "the video goes straight from each page to the next, without the back and forth."
    NOTES["student-workers"] = R + "the address section of the video is smooth."
    NOTES["executive-search"] = R + "this course is now in Special Employee Populations, and the audio glitches in the video are fixed."

    # ---- Payroll, changes, separations
    c = by["additional-compensation"]
    _watch(c, "Any change to pay or the payroll schedule", "Attach the approved document to the transaction only: in its Document Records section, and in Comments "
           "and Attachments. Once the transaction is approved, Oracle adds the document to the employee's Document Records automatically. You don't upload it again.")
    i = next(k for k, w in enumerate(c["watch"]) if w.startswith("Attach the approved document"))
    NOTES[c["slug"]] = R + "attach the document to the transaction only. Oracle adds it to Document Records once the transaction is approved. The video says the same."
    NOTES["change-salary"] = R + "VU Payroll Calendar is the name in the callouts and the video, and the document goes inside the transaction."

    c = by["voluntary-termination"]
    c["watch"].insert(0, "Non-exempt employee: their UKG timesheet must be fully submitted and approved before you terminate. The termination removes their "
                      "assignment codes from UKG, so they can't submit or finalize it afterward. If it was missed, VUIT has to add the assignment back.")
    G.BEFORE["voluntary-termination"]["checks"].insert(0, "Non-exempt: the UKG timesheet is fully submitted and approved.")
    c["quiz"].append(dict(q="A non-exempt employee is resigning. What do you check before you terminate?",
                          o=["That their UKG timesheet is fully submitted and approved", "That payroll has closed the month", "Nothing; they can finish the timesheet later"],
                          a=0, why="The termination removes their assignment codes from UKG, so they can't submit or finalize a timesheet afterward."))
    NOTES[c["slug"]] = R + "new step 2 and watch-out: a non-exempt employee's UKG timesheet must be fully submitted and approved before the termination."

    c = by["end-assignment-vs-terminate"]
    _watch(c, "Non-exempt employee: do not end the assignment", None)
    c["intro"] = ["This course is about one choice: end one assignment, or end employment. Both are done in Terminate Employment.",
                  "Ending one assignment stops one job, and the person keeps the others. Ending the work relationship stops every job, including jobs in other "
                  "areas. Staff hold only one assignment, so for staff it is always the work relationship."]
    NOTES[c["slug"]] = R + "the course now covers only the difference between ending one assignment and ending employment. The non-exempt step moved to Voluntary termination."

    c = by["offboarding-requirements"]
    import term_laws as T
    rif = by["reduction-in-force"]
    c["table"] = rif.pop("table")
    assert c["table"]["title"].startswith("Final pay and accrued vacation")
    _step(c, 5, d="The termination stops pay, and Oracle notifies payroll. When final pay is due, and whether accrued vacation is paid out, depend on the state "
          "the employee lives in. Check the state chart below.", has="final pay")
    _watch(rif, "Final pay timing and accrued vacation payout", "Final pay timing and accrued vacation payout depend on the state the employee lives in. The state "
           "chart is in Offboarding requirements.")
    NOTES[c["slug"]] = R + "the chart of final pay and accrued vacation by state now lives here, and step 5 points to it. Slide changes in the video are smooth."
    NOTES["reduction-in-force"] = R + "the contact is your People Advisor, and the state chart moved to Offboarding requirements."
    NOTES["reporting-basics"] = R + "the repeated audio in step 7 is fixed."
