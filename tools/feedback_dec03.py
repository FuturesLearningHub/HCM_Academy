# HCM Academy Feedback (Dec 3, 2026): the HRIS and Talent Acquisition review of every section.
# Applies the course content changes from that review. Video narration changes, new features, and
# points the review asks someone else to confirm are listed in docs/HCM_Academy_Feedback_Dec03.md.
# apply(COURSES, VERIFY) runs last in tools/course_content.py. Rules: no em or en dashes; no individual names.

import governance as G

CHANGED_ON = "Dec 3, 2026"
NOTES = {}     # slug: what changed, for the course record and the What changed page
COMPLIANCE_FORM = "https://cielosharedservices.formstack.com/forms/vanderbilt_university_compliance_request"
CALENDAR = "Check the HR/Payroll Calendar for the cutoff."

# ───────────── helpers ─────────────
def step(c, start):
    for s in c["steps"]:
        if s["t"].startswith(start):
            return s
    raise KeyError(f'{c["slug"]}: no step starting "{start}"')

def _walk(c, fn):
    """Apply fn to every learner-visible string in a course; return how many strings changed."""
    n = 0
    def f(s):
        nonlocal n
        t = fn(s)
        if t != s: n += 1
        return t
    c["intro"] = [f(x) for x in c.get("intro", [])]
    c["use_when"] = f(c.get("use_when", ""))
    for s in c["steps"]:
        s["t"] = f(s["t"]); s["d"] = f(s.get("d", ""))
        if s.get("sub"): s["sub"] = [f(x) for x in s["sub"]]
    c["watch"] = [f(x) for x in c.get("watch", [])]
    for q in c.get("quiz", []):
        q["q"] = f(q["q"]); q["o"] = [f(x) for x in q["o"]]; q["why"] = f(q["why"])
    if c.get("table"):
        c["table"]["title"] = f(c["table"]["title"])
        c["table"]["rows"] = [[f(x) for x in r] for r in c["table"]["rows"]]
    for s in c.get("detailed", {}).get("steps", []):
        s["t"] = f(s["t"]); s["d"] = f(s.get("d", ""))
    return n

def rep(c, old, new):
    """Replace text wherever it appears in the course. It must appear at least once."""
    if not _walk(c, lambda s: s.replace(old, new)):
        raise KeyError(f'{c["slug"]}: text not found: "{old[:60]}"')

def set_step(c, start, t=None, d=None, sub=None):
    s = step(c, start)
    if t is not None: s["t"] = t
    if d is not None: s["d"] = d
    if sub is not None:
        if sub: s["sub"] = sub
        else: s.pop("sub", None)
    return s

def watch(c, start, new=None):
    """Replace (or, with new=None, remove) the watch-out that starts with start."""
    hits = [i for i, w in enumerate(c["watch"]) if w.startswith(start)]
    if not hits: raise KeyError(f'{c["slug"]}: no watch-out starting "{start}"')
    i = hits[0]
    if new is None: del c["watch"][i]
    else: c["watch"][i] = new

def add_watch(c, *items):
    c["watch"].extend(items)

def quiz(c, n, q=None, o=None, a=None, why=None):
    x = c["quiz"][n - 1]
    if q is not None: x["q"] = q
    if o is not None: x["o"] = o
    if a is not None: x["a"] = a
    if why is not None: x["why"] = why

def note(slug, text):
    NOTES[slug] = "From the HRIS and Talent Acquisition review: " + text

# ───────────── owners ─────────────
# The review names the team that should own each course. Teams only, no individual names.
COMP, TA, PEBC, EC = "Compensation", "Internal Talent Acquisition", "PEBC (background checks)", "Engagement consultants (EC)"
OWNERS = {
    "job-architecture": COMP, "job-architecture-oracle": f"{COMP} and {TA}", "compensation-memo": COMP,
    "create-position": f"{COMP}, {TA}, and HRIS", "update-position": f"HRIS and {TA}",
    "background-checks": TA, "convert-pending-worker": f"HRIS and {TA}", "rehire-eligibility": f"{TA} and HRIS",
    "i9-background-by-worker-type": "PEBC (background checks), EC (classification), and People Solutions Desk (I-9)",
    "ferpa-for-staff": G.TBD, "hire-interns": "EC (classification) and HRIS (transactions)",
    "change-salary": "HRIS", "reduction-in-force": "HRIS and EC", "involuntary-termination": "HRIS, EC, and Employee Relations",
    "fmla-tmla-transactions": "Leave team", "leave-workflows": "Benefits and Leave", "exempt-time-off": "Benefits and Leave, with Payroll",
    "bi-intro-playbook": "DSA and VUIT", "reporting-201": "DSA and VUIT", "reporting-301": "DSA and VUIT",
}
OWNER_SCOPE = {
    COMP: "Job architecture, the compensation memo, and the job behind the pay.",
    f"{COMP} and {TA}": "How the job architecture is set up in Oracle, and how it reaches requisitions.",
    f"{COMP}, {TA}, and HRIS": "Positions: the job behind them, the requisitions built from them, and the transaction.",
    f"HRIS and {TA}": "Hiring transactions that start from a requisition.",
    TA: "Recruiting and background checks on requisitions.",
    f"{TA} and HRIS": "Rehires: eligibility on the recruiting side, and the hire transaction.",
    "PEBC (background checks), EC (classification), and People Solutions Desk (I-9)": "Worker classification, background checks, and the I-9.",
    "EC (classification) and HRIS (transactions)": "Classifying interns, and the hire transaction.",
    "HRIS and EC": "Reductions in force, which need central HR and EC support.",
    "HRIS, EC, and Employee Relations": "Involuntary separations.",
    "Leave team": "Leave of absence.",
    "Benefits and Leave": "Leave administration in Oracle.",
    "Benefits and Leave, with Payroll": "Exempt time off.",
    "DSA and VUIT": "Reporting and the Departmental Playbook.",
}

def apply_owners():
    G._BY_SLUG.update(OWNERS)
    G.OWNER_SCOPE.update(OWNER_SCOPE)
    G.OWNER_SCOPE[G.TBD] = "No owner yet. The review suggests a compliance team rather than HRIS."

# ───────────── Before you submit, cutoffs, and Who owns what ─────────────
BUE = "Your business unit entity (BU-E) approver, then HRIS."
PAY_DOC = "Required"   # after the payroll audit, anything that affects pay needs supporting documentation

def apply_governance():
    P = G.PENDING
    G.CUTOFF.update({
        "monthly": "Monthly and semi-monthly (exempt) pay: the change must be fully approved by the HCM Transaction Cutoff for that payroll. "
                   "Check the HR/Payroll Calendar for the date. " + P,
        "time": "Weekly and biweekly pay: time cards are due by the Time Card Due deadline on the HR/Payroll Calendar. Deadlines are in "
                "Central time. After payroll locks the time cards to process them, an approval can't be removed unless payroll unlocks them first.",
        "term": "Submit before the HCM Transaction Cutoff so pay stops on time. Check the HR/Payroll Calendar for the date.",
        "offcycle": "Off-cycle runs and their cutoffs are on the HR/Payroll Calendar. Payroll can't run the off-cycle payment until the "
                    "Oracle transaction is approved. If the request does not meet the criteria on the form, the amount pays in the next regular payroll.",
    })
    G.CUTOFF_SHORT.update({
        "monthly": "Fully approved by the HCM Transaction Cutoff on the HR/Payroll Calendar. Pending approvals do not pay.",
        "time": "By the Time Card Due deadline on the HR/Payroll Calendar (Central time).",
        "term": "Submitted before the HCM Transaction Cutoff on the HR/Payroll Calendar, so pay stops on time.",
        "offcycle": "By the off-cycle cutoff on the HR/Payroll Calendar, and only once the Oracle transaction is approved.",
    })
    B = G.BEFORE
    for s, o in OWNERS.items():
        if "owner" not in NOTES.get(s, "").lower():
            NOTES[s] = NOTES.get(s, "From the HRIS and Talent Acquisition review:") + f" Owner is now {o}."
    for s in ("create-position", "update-position", "change-assignment", "change-working-hours", "promote", "transfer-without-requisition",
              "add-assignment", "staff-supplement", "voluntary-termination", "involuntary-termination", "terminate-multiple-assignments",
              "student-faculty-changes", "net-one-time-stipend"):
        B[s]["approves"] = BUE
    B["convert-pending-worker"]["approves"] = BUE
    B["create-position"]["docs"] = [("Pre-search memo from Compensation", "Required"), ("Position description (encouraged, so your departmental approvers have it)", "Attach")]
    B["create-requisition"]["approves"] = ("The hiring manager, your BU-E approver, the Central Recruiting Approval Group, and the Central "
                                            "Finance Approval Group when there is more than one opening.")
    B["create-requisition"]["then"] = ("Recruiting works the requisition and the recruiter makes the offer. The PEBC (Pre-Employment Background "
                                        "Check) Team processes any pre-employment checks.")
    B["update-position"]["then"] = ("Updating a position syncs many, not all, changed fields to current incumbents. Check each incumbent's "
                                     "assignment and process an assignment update for anything that didn't sync. Position changes never reach an existing requisition.")
    B["change-assignment"]["docs"] = [("Supporting documentation for any compensation change (individual compensation, or salary or hourly rate)", PAY_DOC)]
    B["change-assignment"].pop("docs_gap", None)
    B["change-working-hours"]["docs"] = [("The approval or agreement for the change", PAY_DOC)]
    B["change-working-hours"]["then"] = "Payroll pays from the approved assignment, starting on the effective date."
    for s in ("promote", "transfer-without-requisition"):
        B[s]["docs"] = [("Supporting documentation, if the change affects pay", PAY_DOC)]
        B[s].pop("docs_gap", None)
    B["promote"]["checks"].insert(0, "Check whether the role should be posted internally first. A pending staff policy may require roles to be "
                                     "posted internally for at least five days.")
    B["transfer-without-requisition"]["tx"] = "Transfer or promotion without a requisition"
    B["transfer-without-requisition"]["then"] = ("Promotion: a role change within a business unit, usually with a level increase and a pay change. "
                                                 "Transfer: a move to another business unit, which can be a promotion, a lateral move, or a step down. "
                                                 "Review costing in the new area.")
    B["add-assignment"]["then"] = ("Not for staff: staff can't hold more than one assignment, because of ACA calculations and how primary "
                                   "assignments work in Oracle. Students are the main population with more than one; faculty and emeritus are exceptions.")
    B["change-salary"].update(
        docs=[("Supporting documentation for the new rate, such as the approval email, spreadsheet, or signed letter. You can add it in the "
               "transaction's Document Records section", PAY_DOC)],
        approves="Your BU-E approver, then HRIS. Departmental finance approvers are consulted, but they are not part of the workflow.",
        then="A backdated change is picked up by retro processing and should pay in the next payroll after approval.")
    B["staff-supplement"]["docs"] = [("Supporting documentation, such as an interim pay letter", PAY_DOC)]
    B["staff-supplement"].pop("docs_gap", None)
    B["sign-on-bonus"].update(
        docs=[("Supporting documentation. An offer letter isn't required", PAY_DOC)],
        submits="For a new hire, you, on the pending worker: include the individual compensation from the offer so it carries to the assignment",
        approves="The hiring manager and BU-E approve it on the offer letter, then it goes through the pending worker approval.")
    B["sign-on-bonus"].pop("docs_gap", None)
    B["net-one-time-stipend"]["docs"] = [("Supporting documentation that shows the amount, the effective dates, and the reason", PAY_DOC)]
    B["net-one-time-stipend"]["submits"] = "From a requisition, the recruiter on the offer, then you on the pending worker. Otherwise, you"
    B["voluntary-termination"]["docs"] = [("Resignation letter or email", "Attach")]
    B["voluntary-termination"].pop("docs_gap", None)
    for s in ("involuntary-termination", "reduction-in-force", "terminate-multiple-assignments"):
        B[s]["docs"] = [("Separation notice or agreement, loaded in Document Records", "Attach")]
        B[s].pop("docs_gap", None)
    B["involuntary-termination"]["checks"] = [x.replace("are right", "are accurate") for x in B["involuntary-termination"]["checks"]]
    B["reduction-in-force"]["approves"] = BUE + " Your EC (people advisor) must be engaged: a business unit doesn't run a RIF without central HR support."
    B["terminate-multiple-assignments"]["tx"] = "End an assignment (more than one assignment)"
    B["student-faculty-changes"]["submits"] = "You"
    tc = B["review-approve-time-cards"]
    tc["submits"] = "The employee submits their time card"
    tc["approves"] = "The manager approves it. Payroll locks the time cards to process them."
    G.WHO_EXTRA[:] = [
        ("Job code and level for a role", "Compensation picks the job. You do not.", "Compensation, through the pre-search or reclass memo.", "None."),
        ("Exempt or non-exempt status", "Use the status Compensation gives you to set up the position. Do not decide it yourself.", "Compensation.", "Payroll pays by the status on the record."),
        ("Background check", "You select the vendor and the account on the requisition: VAN000 outside New York, VAN09 in New York.",
         "The recruiter selects the packages the role needs.", "PEBC runs the checks."),
        ("Transfer or promotion from a requisition", "Not you, unless central HR or PCB tells you to.",
         "Recruiting and central HR close the requisition. Oracle approval: your BU-E approver, then HRIS.",
         "After it is final, review the assignment, which is then visible to you."),
        ("Weekly time card check", "You, every week. You make sure employees and managers stay on top of their time cards.",
         "Employees submit their time cards; managers approve them.", "Payroll locks the time cards, then runs payroll."),
        ("A pay error", "Send payroll a request with what happened before, the outcome you need, and the details.",
         "The manager helps with time card facts.", "Payroll decides the correction, including any off-cycle payment."),
        ("Correcting payroll", "Never by editing the assignment, a salary, or individual compensation yourself.", "None.", "Payroll."),
    ]
    G.WHO_SKIP = {"promote"}   # promotion and transfer without a requisition are one row

# ───────────── Start Here ─────────────
def start_here(by):
    c = by["what-is-an-hcm"]
    rep(c, "working with managers, FUMs, and others", "working with managers, financial unit managers (FUMs), and others")
    set_step(c, "Compensation owns the job behind the pay.",
             d="Compensation picks the job code and level, decides exempt or non-exempt status, and issues the pre-search and reclass "
               "memos. Use what Compensation decides to set up the position correctly; do not decide the status yourself.")
    set_step(c, "Recruiting and central HR own moves that come from a requisition.",
             d="Recruiting and central HR close the loop on the requisition and the internal application, so do not submit the transfer or "
               "promotion yourself. Your part comes after it is final: review the assignment, which is then visible to you. Exceptions "
               "happen only at the direction of HRIS.")
    set_step(c, "Employees and managers own the hours.",
             d="The employee submits their time card, the manager approves it, and payroll locks it to process pay. You don't do these "
               "tasks, but you make sure employees and managers are held accountable for them.")
    set_step(c, "Payroll owns the payroll run and every correction.",
             d="Never try to correct pay yourself by editing the assignment, a salary or pay rate, or individual compensation. Send payroll "
               "a request with what happened before, the outcome you need, and the details, so payroll can decide the corrective action.")
    set_step(c, "Track your transaction until it is approved.",
             d="Open Created by Me on the Oracle home screen to see where each transaction you submitted is in approval. Check it before "
               "the cutoff: a transaction that is still pending does not pay.")
    watch(c, "Never try to run or rerun payroll yourself.",
          "Never try to correct payroll by editing the assignment or adding individual compensation. Send payroll a request with the details.")
    watch(c, "Never create a direct hire for someone already in a recruiting process.",
          "Never create a direct hire for someone already in a recruiting process, unless HRIS directs you to.")
    watch(c, "Open item: approval chains by transaction type are not confirmed.",
          "Who else acts on most Oracle transactions: your business unit entity (BU-E) approver, then HRIS.")
    quiz(c, 3, o=["Rerun payroll for that one employee", "Send payroll a request with the facts and let payroll decide the correction",
                  "Enter a one-time payment for the difference"],
         why="Don't correct pay yourself. Send payroll what happened, the outcome you need, and the details. Payroll decides the correction.")
    note("what-is-an-hcm", "time cards are submitted by employees; corrections go to payroll as a request, never as an assignment edit; "
         "Compensation's status decision; who else acts on each transaction (BU-E approver and HRIS); promotion and transfer in one row.")

    c = by["hcm-structure"]
    set_step(c, "Know the difference between a business unit and a work unit.",
             sub=["Use Work Unit, the term Oracle uses.", "Several teams can share a single work unit."])
    set_step(c, "Know what a work relationship is.",
             d="A work relationship is the link between a person and a legal employer, for example as an employee or a nonworker. Each "
               "work relationship holds one or more assignments. Staff hold one assignment: more than one is for students, with a few "
               "exceptions such as faculty and emeritus.")
    set_step(c, "Tell a job from a position.",
             d="A job is a generic role (for example, Administrative Assistant). A position is a specific instance of a job in a business "
               "unit and work unit, with its own budgeted details, and it can hold more than one incumbent. People are hired into "
               "positions, and the assignment can inherit values from the position.",
             sub=["Vanderbilt's job architecture covers staff jobs. Faculty, union, and student worker roles are outside it, and temporary "
                  "(VTS) roles are moving into it.",
                  "A position's work unit can be updated, but not its business unit. For a move to another business unit, create a new "
                  "position, transfer the incumbents to it, then inactivate the old one."])
    set_step(c, "Understand the grade.", t="Know that grades are not used in Oracle today.",
             d="Grades and pay ranges are managed by Compensation outside Oracle. A person's actual salary is recorded on the assignment.")
    set_step(c, "Read the assignment.",
             sub=["A person has one primary work relationship and one primary assignment in it. Change the primary only when the main job "
                  "changes, for example when a student with an enrolled student (nonworker) record takes a paid job."])
    set_step(c, "Check the person type before you act.", t="Check the System Person Type before you act.",
             d="The System Person Type (Employee, Nonworker, Pending Worker) tells Oracle and payroll how to treat the record. There is "
               "also a User Person Type, such as Faculty, FERDC, Staff Exempt, Staff Non-Exempt, Staff Union, VTS, or Student Worker. "
               "Picking the wrong one changes pay, benefits, and reporting.")
    rep(c, "(such as department, job, location, grade)", "(such as work unit, job, and location)")
    set_step(c, "Check dates as carefully as values.",
             sub=["Hires and assignment changes take effect at the start of the effective date. A salary change effective November 24 "
                  "pays all of November 24 at the new rate.",
                  "Terminations take effect at the end of the effective date. A termination effective November 24 pays any time worked "
                  "that day; the person shows as inactive on November 25.",
                  "An update adds history; a correction overwrites the old value with no history."])
    set_step(c, "Remember costing follows the data.",
             d="Pay is charged to the costing on the assignment. Left blank, it uses the work unit's default costing, so a wrong work unit "
               "means pay is charged to the wrong place. A mistyped costing string does not default: it goes to suspense, an account "
               "where the cost waits until the costing is corrected. When someone transfers, their prior costing follows them to the "
               "new assignment, so the HCM in the new area reviews every transferred-in employee and updates or removes costing.")
    set_step(c, "Confirm what the position does not set.", t="Update what the position does not change.")
    set_step(c, "Review before you submit.",
             d="Read every field back against the source document before you submit, so the transaction itself is accurate. Costing is a "
               "separate check after the transaction is approved: the Cost Allocation Verification Report flags mismatched data.")
    watch(c, "Do not reuse or repurpose a position for a different worker type; ask Compensation instead.",
          "Never repurpose a position. Editing a position that is still in use is fine. An old position that is no longer used is "
          "inactivated, and a new position is created (a pre-search memo or email approval from your EC is required).")
    watch(c, "Never repurpose a position across worker types to save time")
    add_watch(c, "Open item: confirm which position fields sync to incumbents.",
              "Open item: confirm with Compensation whether grades will be used in Oracle.",
              "Open item: confirm whether Vanderbilt still uses the Contingent Worker work relationship.")
    quiz(c, 4, q="A position has the wrong work unit. Who is affected?")
    quiz(c, 5, why="Working hours are specific to each employee, while the job code is the same for every incumbent in the position. "
                   "Person type, location, working hours, and hourly salary do not flow from the position after reclassification.")
    quiz(c, 2, why="A business unit is a large part of Vanderbilt; work units sit inside it, and people are costed to the work unit by default.")
    note("hcm-structure", "System Person Type named; staff hold one assignment; positions can't change business unit; grades not used "
         "in Oracle; how effective dates work for hires, changes, and terminations; suspense explained; never repurpose a position; "
         "costing checked after approval; costing follows a transfer.")

    c = by["quick-actions-person-info"]
    set_step(c, "Open Employment Info and search for the person.",
             sub=["Use person number when names are similar.",
                  "To find a future-dated hire or a person who has left, adjust the search filters to include them."])
    set_step(c, "Open the notifications bell at the top of Oracle.",
             d="Click the bell icon at the top right of any Oracle page. It lists approval tasks and FYI notifications. Notifications also "
               "come by email, so you don't have to keep checking Oracle.")
    set_step(c, "Find a transaction you submitted and check its status.",
             d="Open Created by Me on the Oracle home screen, or the notification for your transaction, to see the approval history: who "
               "has approved, who it is waiting on, and any comments. A transaction is not final until all approvers have acted.")
    set_step(c, "Act on tasks assigned to you.", t="Answer a request for more information.",
             d="You start transactions; you are not an approver in their workflow. When HRIS finds something to fix, they usually request "
               "more information rather than reject. Open the request, correct the transaction, and submit it.")
    set_step(c, "Use Request More Information or send back instead of rejecting for small fixes.",
             t="Know what happens after you answer.",
             d="Your correction goes straight back to the person who asked for the information, not through the whole workflow again. "
               "A rejection is rare: it happens only when the wrong value can't be edited in the transaction. Then you start a new "
               "transaction, and the approval process repeats.")
    watch(c, "Check the bell daily", "Check Created by Me and your notifications before every payroll cutoff. A transaction waiting on an "
                                     "approver is not in payroll yet.")
    watch(c, "Rejecting means the whole approval chain starts over",
          "A request for more information is a chance to fix your submission. Answer it quickly, before the cutoff.")
    add_watch(c, "Open item: add where business unit approvers request Areas of Responsibility access for their HCMs, and who to "
                 "contact about unexpected behavior.")
    quiz(c, 4, o=["Created by Me on the Oracle home screen", "The Employment Info page only", "An email from payroll"],
         why="Created by Me lists the transactions you submitted and shows where each one is in approval.")
    quiz(c, 6, q="HRIS requests more information on your transaction. What happens after you correct it and submit?",
         o=["The whole approval chain starts over", "It goes back to the person who asked for the information", "It posts immediately"],
         a=1, why="A request for more information returns to the person who asked, not through the whole workflow again.")
    note("quick-actions-person-info", "HCMs start transactions and answer requests for more information; a correction returns to the "
         "person who asked; rejections are rare; notifications also come by email; tracking in Created by Me.")

    c = by["shared-calendar"]
    set_step(c, "Open the HR/Payroll Calendar.",
             d="People Experience publishes it on the Pay Calendar page of its site (hr.vanderbilt.edu, under Payroll). There is one PDF "
               "for each year, with a page for each month.")
    set_step(c, "Find your pay group.",
             sub=["Weekly: Monday to Sunday.", "Biweekly: two weeks, Sunday to Saturday.", "Monthly: the calendar month.",
                  "Semi-monthly: twice a month. The 2027 calendar adds it for exempt staff in some states.",
                  "Academic Monthly: the 16th to the 15th.", "Off Cycle: extra runs, about two a month."])
    set_step(c, "Monthly pay: the cutoff is the 18th in most months.", t="Monthly and semi-monthly pay: look up the cutoff for that payroll.",
             d="Each payroll has its own HCM Transaction Cutoff. Look it up on the calendar for the month you need instead of assuming "
               "a date, and finish on the last working day before it. Monthly and semi-monthly pay have no time cards.")
    set_step(c, "Weekly and biweekly pay: the cutoff is the Friday a week before payday.",
             t="Weekly and biweekly pay: look up the cutoff for the pay period.",
             d="The HCM Transaction Cutoff comes before payday. Around holidays, check the holiday calendar to see which payrolls are "
               "affected, then cross-check the payroll calendar.")
    set_step(c, "Time cards are due at noon on the Monday after the pay period ends.",
             t="Time cards are due by the deadline in the Time Card Due column.",
             d="Deadlines are in Central time. If you support people in another time zone, such as New York or California, plan for the "
               "difference.")
    set_step(c, "Off-cycle runs: noon, two days before.", t="Off-cycle runs have their own cutoff.",
             d="The calendar lists the off-cycle paycheck dates and the cutoff for each one.")
    set_step(c, "Submit early enough for approvals.",
             d="A transaction counts only once it is fully approved. Leave time for every approver to act before the cutoff, and track it "
               "in Created by Me.")
    c["table"] = {"title": "Where each deadline is on the calendar",
                  "head": ["Payroll", "Paid", "HCM Transaction Cutoff", "Time Card Due"],
                  "rows": [["Weekly and biweekly", "After the pay period ends", "On the calendar, before payday", "On the calendar (Central time)"],
                           ["Monthly, semi-monthly, and Academic Monthly", "On the calendar", "On the calendar for each payroll", "None"],
                           ["Off Cycle", "About twice a month", "On the calendar for each run", "On the calendar for each run"]]}
    watch(c, "Do not work from memory.", "Do not work from memory or from last year. Dates move around holidays; refer to the calendar, don't guess.")
    watch(c, "Open item: the 2027 calendar adds a Semi Monthly payroll",
          "Open item: Payroll to say who is paid semi-monthly and what changes for HCMs.")
    watch(c, "Open item: confirm that the HR/Payroll Calendar is what HCMs call",
          "Open item: confirm who owns and maintains the HR/Payroll Calendar.")
    quiz(c, 2, q="A holiday falls in the pay period. How do you find the cutoff?",
         o=["Assume it is the usual day", "Check the holiday calendar and the HR/Payroll Calendar", "Submit after the holiday"], a=1,
         why="Holidays can move cutoffs. Check the holiday calendar for the payrolls affected and cross-check the HR/Payroll Calendar.")
    quiz(c, 3, q="Where do you find when weekly time cards are due?",
         o=["The paycheck date", "The monthly cutoff", "The Time Card Due column on the HR/Payroll Calendar"], a=2,
         why="The Time Card Due column gives each deadline, in Central time. Holiday weeks move it.")
    note("shared-calendar", "no fixed dates: look each cutoff up on the calendar; semi-monthly pay added; deadlines are Central time; "
         "holiday weeks checked against the holiday calendar; knowledge check tests how to find a cutoff.")

    c = by["ferpa-for-staff"]
    rep(c, "such as Federal Work-Study (FWS) status and personal information",
        "such as student employee assignments (Student Workers, Service Free Stipends, Student Expense Only) and personal information")
    note("ferpa-for-staff", "student employee assignments in place of FWS status; the owner is to be named (a compliance team rather than HRIS).")

    c = by["i9-background-by-worker-type"]
    set_step(c, "Use the IC20 test for professional services agreements.",
             sub=["Some divisions have the HCM complete the IC20 with the requestor.",
                  "An independent contractor who needs Oracle access may still be added to Oracle, for example as a nonworker."])
    set_step(c, "Identify the worker type first.",
             d="To determine the background check and I-9 requirements, identify the worker type first: student worker, staff, faculty, "
               "campus affiliate, or a Service Free Stipend or Student Expense Only appointment.")
    set_step(c, "Look up the requirement in the table.",
             d="Paid employees need an I-9. Staff and faculty also need a background check. Affiliates need a background check only.",
             sub=["Student workers: I-9, no background check.", "Staff and faculty: I-9 and background check.",
                  "Campus affiliates: background check only.", "Service Free Stipend and Student Expense Only: neither."])
    set_step(c, "Complete I-9 Section 2 within three business days of the start date.",
             sub=["Example: start Monday, Section 2 due Thursday.", "Virtual options for Section 2 are also available."])
    set_step(c, "Wait for clear to start when a background check applies.",
             d="PEBC (the Pre-Employment Background Check team) clears the check, run through HireRight, and emails clear to start. A "
               "pending worker can't be converted until PEBC marks the candidate cleared. A direct hire can be entered before then, but "
               "PEBC won't approve it without cleared checks, so don't enter it early.")
    set_step(c, "Request checks manually when there is no requisition.",
             d="Checks for staff on requisitions are automated in Oracle Recruiting. Populations not on a requisition need a manual request "
               "through the Compliance Request Form (" + COMPLIANCE_FORM + ").")
    watch(c, "Open item: add when and how to complete the Formstack background check request.",
          "Open item: add where to find the IC20 test.")
    note("i9-background-by-worker-type", "requirements listed in the step; the Compliance Request Form linked; PEBC must clear a "
         "pending worker before conversion; virtual I-9 Section 2; contractors who need Oracle access; owners PEBC, EC, and the People Solutions Desk.")
    set_step(by["hcm-structure"], "Review before you submit.", sub=["Check: person, effective date, position, hours, and pay."])

# ───────────── Hiring: job architecture, the memo, positions ─────────────
def hiring_positions(by):
    c = by["job-architecture"]
    set_step(c, "Job architecture",
             d="The framework that organizes every job by the kind of work and the level of the work. Vanderbilt's job architecture "
               "covers staff jobs, including temporary (VTS) roles as Compensation moves them in. Faculty, union, and student roles are outside it.")
    add_watch(c, "Open item: add a chart of the growth streams (Service and Support, Individual Contributor, Project and Program "
                 "Management, Management) and their levels when Compensation publishes it.")
    note("job-architecture", "scope of the job architecture: staff, including temporary (VTS) roles; owner is Compensation.")

    c = by["job-architecture-oracle"]
    c["intro"][0] = ("In Oracle, positions are attached to jobs, and one job can have many positions. Knowing which field is which keeps "
                     "your positions and requisitions right.")
    set_step(c, "Job codes and position numbers are different.",
             d="A job code ties a position to the university job architecture. A position number identifies a position in a specific "
               "unit, and one position can hold more than one incumbent: keep the headcount on one pooled position instead of creating "
               "another position each time more support is needed. The job code is assigned to the position; they are separate fields in Oracle.")
    set_step(c, "Six-digit job codes are the job architecture.",
             d="Staff jobs mapped to the job architecture have six-digit job codes. Faculty jobs are outside it, and not every worker type "
               "has been mapped yet: positions for students, postdocs, interns, affiliates, and contractors may still use other codes.")
    set_step(c, "Pay ranges are tied to the job.", t="Grades and pay ranges are outside Oracle today.",
             d="Compensation manages grades and pay ranges. They aren't in Oracle today.")
    watch(c, "A requisition whose job code doesn't match",
          "Before you create a requisition, check that the job code on the memo matches the position, and correct the position first. "
          "A requisition whose job code doesn't match the memo is sent back.")
    watch(c, "Open item: confirm whether the University growth level",
          "Open item: confirm with Compensation whether grades and pay ranges will be added to Oracle.")
    quiz(c, 1, o=["They are the same field", "The job code ties to the job architecture; a position can hold one or more incumbents",
                  "The position number sets pay"])
    quiz(c, 2, o=["It must be deleted", "Not every worker type has been mapped to the job architecture yet", "It is a staff position"])
    note("job-architecture-oracle", "positions are attached to jobs; a position can hold more than one incumbent; faculty outside the "
         "job architecture; grades and ranges not in Oracle; check the memo against the position before the requisition.")

    c = by["compensation-memo"]
    rep(c, "New positions are requested through VU Compensation, not your engagement consultant.",
        "New positions are requested through VU Compensation, not your engagement consultant (EC), but keep your EC informed.")
    set_step(c, "Attach it to the requisition too.",
             d="Central recruiting checks the memo is from the last 12 months and that its job code matches the requisition. If the "
               "range on the memo doesn't fit your department's budget, talk with Compensation about the classification and range "
               "instead of working around it.")
    watch(c, "VTS temporary positions don't need a memo.",
          "VTS positions need a memo too: Compensation is moving all VTS roles into the job architecture. The exceptions are "
          "athletics coaches and union roles.")
    note("compensation-memo", "keep your EC informed; VTS positions need a memo (exceptions: athletics coaches and union roles); "
         "a budget gap is a conversation with Compensation, not a workaround; owner is Compensation.")

    c = by["create-position"]
    rep(c, "The same role changing, such as its name, job code, work unit, or location, is an update",
        "The same role changing, such as its name, job code, work unit, location, or headcount, is an update")
    set_step(c, "Open Positions.",
             d="Sign in to Oracle Cloud with single sign-on (SSO). On the Home page, go to Our Workforce, scroll to Workforce Structures, "
               "and click Positions. Click Search with the status filter set to Active to see every active position in your business "
               "unit; the Incumbents column shows who sits in each one.")
    set_step(c, "Effective date: today, not the start date.",
             d="The position must be approved and active before it can be posted. Create it effective today; dating it for the "
               "person's start date means it can't be used until then.")
    set_step(c, "Business unit, name, and code.", t="Business unit and name.",
             d="Pick your business unit. Name is what you call the position (for example, Accounting Manager). You don't enter a code: "
               "Oracle generates the position code after you submit. Note it so you can find the position later.")
    set_step(c, "Work unit: the department.", t="Work unit: what we call the department.",
             d="Oracle calls it work unit. At Vanderbilt you may hear it called the department.")
    set_step(c, "Job: enter the job code from the pre-search memo.",
             d="Type the job code from the memo in the Job name field to find it; selecting it from the list fills in the code (for "
               "example, Accountant Support SS2). The job name becomes the employee's business title and ties the position to Vanderbilt's "
               "job architecture. Leave Manager blank: managers change, and the manager belongs on the assignment.",
             sub=["Staff jobs mapped to the job architecture use six-digit codes. Faculty jobs are not in it.",
                  "Not every worker type has been mapped yet; positions for students, postdocs, interns, affiliates, and contractors may use other codes."])
    set_step(c, "Location: where the person would sit on site.", t="Location: where the incumbent would sit on site.",
             d="Use the AIM location where the incumbent would sit. The position location and the requisition's Primary Location should "
               "align: a position in Nashville should not be used to post a requisition for New York. The position location determines "
               "where the role is benchmarked; the requisition's Primary Location decides the pay range on the posting.")
    set_step(c, "Assignment category: the one on the memo.",
             d="For staff positions, use the category on the pre-search memo. Most used: Professional exempt, Staff non-exempt, and VTS "
               "(Vanderbilt Temporary Services).")
    set_step(c, "Hours: keep Standard working hours at 40",
             d="FTE is calculated from standard working hours of 40: FTE = working hours ÷ standard working hours. For a 20-hour position: "
               "20 ÷ 40 = FTE 0.5. Typing 20 into Standard working hours makes it 20 ÷ 20 = FTE 1 by mistake. This is the most common position error.")
    set_step(c, "Headcount and type.",
             d="Headcount 1 is Single incumbent. More than 1 is Pooled, and the FTE multiplies: 3 full-time seats = 3 × (40 ÷ 40) = FTE 3. "
               "Vanderbilt doesn't use None or Shared. Seats in different locations need separate positions, each with its own headcount.")
    set_step(c, "Overlap allowed: Yes. Then set Term or Flex if it applies.", t="Overlap allowed: Yes. Then set Regular or Temporary, and Term or Flex.",
             d="Overlap lets you recruit and hire into the position while the current incumbent is still on payroll. Term or Flex is a "
               "required field, so set it on purpose.",
             sub=["Regular or Temporary is its own field. Temporary means less than six months.",
                  "Term: a further form of temporary, a fixed role up to 12 months. Temporary doesn't automatically mean Term.",
                  "Flex: per diem work."])
    set_step(c, "Attach the documents, add comments, and click Submit.",
             d="For a staff position, central HR approves only with the pre-search memo attached. The position description isn't "
               "required, but attach it so your departmental approvers have it handy. Attachments stay on the position, so you keep its "
               "history. Approval goes to your business unit entity (BU-E) approver, then to central HR (HRIS).")
    set_step(c, "Inactivate and reactivate on purpose.",
             sub=["Never repurpose a position. Inactivate one that is no longer used and create a new one."])
    set_step(c, "Use the job code from the memo.",
             d="Staff jobs mapped to the job architecture use six-digit codes. Faculty jobs are outside it, and not every job has one yet, "
               "for example some student, postdoc, intern, affiliate, and contractor positions.")
    set_step(c, "Standard working hours are always 40.", d="Put actual hours in Working hours so FTE is calculated accurately.")
    set_step(c, "Set the real location.",
             d="Use the position's primary office location, where most of the work takes place. The position location and the "
               "requisition's Primary Location should align; the Primary Location drives pay transparency, the posted pay range, and "
               "New York's background check process. Location also informs capacity, emergency management, and parking. One location per position.")
    set_step(c, "Fix the position before the requisition.",
             d="When a requisition is created, it takes a snapshot of the position details at submission. A later update to the position "
               "does not sync to an existing requisition.")
    rows = c["table"]["rows"]
    for r in rows:
        if r[0].startswith("More seats"): r[1] = "Update the position to increase its headcount (pooled), instead of creating a duplicate"
        if r[0].startswith("The business unit changes"): r[1] = "Create a new position, and inactivate positions no longer needed; positions can't move between business units"
        if r[0].startswith("A vacant position built for another worker type"): r[1] = "Create a new position; never repurpose one"
    rep(c, "Assignment category (never Professional salaried non-exempt)", "Assignment category (the one on the memo)")
    watch(c, "Don't repurpose an unused position", "Never repurpose a position that is no longer used. Inactivate it and create a new one.")
    quiz(c, 1, q="Someone starts next month. What effective date do you give the new position?",
         o=["Their start date", "Today, so it can be approved and posted now", "The first day of the next pay period"])
    note("create-position", "position code generated by Oracle; job found by code in the Job name field; faculty not in the job "
         "architecture; location aligned with the requisition's Primary Location; FTE shown as equations; Pooled; Term, Flex, and "
         "Temporary defined; position description encouraged; never repurpose a position; approvals by BU-E and HRIS.")

    c = by["update-position"]
    rep(c, "or its work location.", "its work location, or its headcount, when more support is needed.")
    set_step(c, "After approval, update the incumbent's assignment for what didn't flow.",
             d="Approved position changes sync many, not all, fields to active assignments. Check each incumbent's assignment. Person type, "
               "location, working hours, and hourly salary don't sync: open the employee's Employment Info and use Change Assignment "
               "(position change within business unit) to update them.")
    note("update-position", "headcount updates; check that each incumbent's assignment synced; Internal Talent Acquisition added as an owner.")

# ───────────── Hiring: requisitions, background checks, conversion ─────────────
NY_CSP = ("Candidate Selection Process: Standard (Standard_CSP) for every location except New York, and New York (New_York_CSP) for "
          "New York. The process is the recruiting workflow the candidates follow. New York requires additional steps before an offer, "
          "so its workflow has application statuses the standard one doesn't.")
BGC_ADD = ("In the background check section, click + Add, set Partner Name to HireRight and User Account to VAN09 for New York or "
           "VAN000 everywhere else, click Select, close the pop-up, and save. Don't pick a package: the recruiter selects it at the offer, "
           "so it fits the person being offered the role.")

def hiring_requisitions(by):
    c = by["create-requisition"]
    c["intro"][0] = ("A requisition is the request to recruit. It's built from a position, and it copies that position the moment you "
                     "submit, so check the position first. Vanderbilt's recruiting is supported by our RPO vendor, and hiring needs are "
                     "on your business unit to plan.")
    set_step(c, "Choose Standard and select the position.", t="Create the requisition using a position.",
             d="For Create Requisition Using, choose Position. Then select the business unit, which filters the list to the active "
               "positions in that business unit, and pick the position. Its job details fill in, and the position can't be changed after this.")
    set_step(c, "Justification and openings.", d="Justification: New Position or Replacement. Choose Limited and the exact number of seats. Never Unlimited.",
             sub=["Hold workforce planning meetings often and plan your hiring needs, so you open exactly what you need.",
                  "More than one opening also goes to the Central Finance Approval Group."])
    set_step(c, "Hiring manager and collaborators.", t="Hiring manager, recruiter, and collaborators.",
             d="Add the hiring manager (not you, unless you are). Recruiter is optional: if you know your assigned recruiter, select them; "
               "if not, leave Vanderbilt Recruiter and the Talent Acquisition team reassigns it once the requisition is approved. Add "
               "collaborators who should see candidates or interview, including any HCM you work with. Hiring managers see candidates "
               "once the recruiter has reviewed them.")
    set_step(c, "Requisition type: Standard or Abbreviated.", t="Requisition Structure: choose the Recruiting Type.",
             d="Options are Standard, Abbreviated, Executive search, and Pipeline. Standard is the full recruiting process. Abbreviated "
               "means you already have a candidate, usually internal; it must still be posted internally for five business days.",
             sub=["Executive search is only for our RPO vendor's executive search team. An outside firm needs a PO requisition, not a "
                  "recruiting requisition.", "Pipeline is for recruiters only."])
    set_step(c, "Organization and primary location.",
             d="Job Family and Job Function fill in from the position. Organization is always Vanderbilt University. Pick the specific "
               "Primary Location (Nashville, New York, California, West Palm Beach, and so on), never United States; it should match the "
               "position location. The Primary Location decides whether pay transparency applies and the pay range on the posting.")
    set_step(c, "Required details.", t="Details.",
             d="Required: Funding Source (internal, external, or both; external adds contingent funding language to the offer), Driving "
               "Required, Replacing a recently RIF'd role, and Fingerprint Required. Optional when you have them: Job Shift, Education "
               "Level, Minimum Salary, Maximum Salary, and Relocation Budget. Tier can be left blank: the other details on the "
               "requisition generate it.",
             sub=["Work Requirements has no required fields; update the optional ones if they apply."])
    set_step(c, "Description: paste the position description.", t="Position Description.",
             d="Paste the position description so the recruiter can post it (they can't post from an attachment). For internal and "
               "external posting you can use the same description, or write a version for external sourcing. Skills come from the job "
               "and the job architecture, which is why you create the requisition from a position aligned to the right job.")
    set_step(c, "Offer info: workplace type.", t="Offer info: Workplace.",
             d="Pick On site, Hybrid, or Remote. Skip Grades. Leave Primary work location as it is.")
    set_step(c, "Configuration: candidate selection process and background check.",
             t="Configuration: Candidate Selection Process, then the background check.", d=NY_CSP + " " + BGC_ADD,
             sub=["New York requires non-criminal checks before any conditional offer. The wrong process breaks that law."])
    set_step(c, "Click Save, then Submit.",
             d="Approval goes to the hiring manager, your BU-E approver, the Central Recruiting Approval Group, and the Central Finance "
               "Approval Group when there is more than one opening. Once approved, you and the recruiter get an email and the recruiter "
               "sets up the strategy meeting.")
    set_step(c, "Cielo's executive search program", t="Our RPO vendor's executive search team: a recruiting requisition marked Executive search.",
             d="Pick Executive search as the Recruiting Type. The RPO vendor assigns the requisition to its executive search team.")
    set_step(c, "Any other firm (for example, Korn Ferry)", t="Any other search firm: a PO requisition, not a recruiting requisition.")
    rep(c, "New York: New York candidate selection process and account VAN09, every time.",
        "New York: the New York (New_York_CSP) process and account VAN09, every time.")
    quiz(c, 1, why="Open exactly the seats you need. Plan your vacancies ahead with workforce planning.")
    quiz(c, 2, o=["Standard_CSP", "New_York_CSP and account VAN09", "Location: United States"])
    quiz(c, 5, q="Who decides how an executive search is set up?", o=["You, on your own", "Central recruiting, before you start", "The candidate"],
         a=1, why="Confirm with central recruiting before you start an executive search.")
    quiz(c, 6, o=["For any senior role", "Only for our RPO vendor's executive search team", "Never"],
         why="It routes the requisition to the RPO vendor's executive search team.")
    note("create-requisition", "vendor and billing details removed; create using a position after picking the business unit; New "
         "Position or Replacement; recruiter selection; Requisition Structure and Recruiting Type; Details fields; Position Description "
         "and Skills; Workplace; both candidate selection processes explained; HireRight set up with + Add, no package; approval groups named.")

    c = by["background-checks"]
    set_step(c, "Set it up on the requisition.", d=BGC_ADD + " Mark Fingerprint Required in Details if the role needs it.")
    set_step(c, "New York has its own order.", d="New York requires non-criminal checks before any conditional offer. " + NY_CSP)
    set_step(c, "PEBC clears the candidate.",
             d="The Pre-Employment Background Check (PEBC) Team marks the check cleared. That creates the pending worker, and PEBC "
               "emails you that the person is clear to start.")
    set_step(c, "Then convert the pending worker.",
             d="Only convert after the clear to start email. PEBC also records citizenship, which you'll need during conversion: the "
               "video link in the clearance email shows where to find it in Oracle.")
    set_step(c, "Not on a requisition? Request it manually.",
             d="For populations hired without a requisition, request the background check through the Compliance Request Form ("
               + COMPLIANCE_FORM + ").")
    watch(c, "Work with minors = Yes adds a protection of minors check.",
          "Marking Works with minors doesn't start a Protection of Minors check by itself. For a current employee, submit the "
          "Compliance Request Form; for a new hire, the recruiter selects the package.")
    add_watch(c, "Need to convert a pending worker who isn't in your Pending Workers list yet? Contact PEBC.")
    note("background-checks", "HireRight set up with + Add; both candidate selection processes explained; the Compliance Request "
         "Form linked; works with minors doesn't start a check by itself; contact PEBC when a pending worker is missing; owner is "
         "Internal Talent Acquisition.")

    c = by["convert-pending-worker"]
    c["intro"].append("Pending workers appear only after PEBC updates the application to Background Checks Cleared, which moves it to "
                      "the HR phase. If you got the clearance email but can't see the person, reply to PEBC and ask them to review it. Do "
                      "not hire the person manually: Oracle may have found a possible duplicate person that has to be merged first.")
    set_step(c, "Select the sections you'll update.",
             d="Check Payroll details (Vanderbilt calls it payroll relationship), Salary, and Compensation. Always include Compensation: "
               "anything added on the offer, such as a bonus, is pulled through, and if there was none it is simply blank. Add Direct "
               "reports if they'll manage people. Click Continue.")
    set_step(c, "When and why: action Hire, reason Employment.", d="Hire and Employment are the most common action and reason you'll select.")
    set_step(c, "Biographical info: confirm date of birth and citizenship.",
             d="Date of birth syncs from HireRight; just make sure one is there. For citizenship, never guess: the International Tax Office "
               "uses this field. Find the answer on the pending worker record: Our Workforce > Show More > Employment > Additional Person "
               "Info, search the person, and look under Background Check Information for C/PR Y or C/PR N (citizen or permanent resident, "
               "yes or no). Enter that value in the transaction.")
    set_step(c, "National ID: Social Security number or a placeholder.", t="National ID: check that one is present.",
             d="You don't enter or see the SSN: it loads from HireRight. Check that a National Identifier is present. If it's blank for "
               "an international hire with no SSN, the International Tax Office (ito@vanderbilt.edu) issues a placeholder number (PHN), and "
               "Internal Talent Acquisition adds it to the application; you can't enter it yourself. If it's blank for a US citizen or "
               "permanent resident, contact PEBC.")
    set_step(c, "Position overrides: review and continue.", d="Shaded fields such as location and working hours can be changed.")
    set_step(c, "Assignment: person type, location, minors, expense account, status.",
             sub=["Location: keep the based out of location. If the person is remote, set Working at Home to Yes instead of changing the location.",
                  "Working with minors: required. Review the position requirements and set it to match. It records who works with minors "
                  "in the role; the Protection of Minors check itself happens during the background check.",
                  "Default expense account: the account the person's business expenses charge to. It isn't the costing for their pay.",
                  "Assignment status: Active payroll eligible for anyone paid. Active no payroll only for affiliates; they won't appear "
                  "in payroll even with a salary."])
    set_step(c, "Managers and work relationship.",
             d="The line manager is on its own screen after the assignment. Oracle sometimes defaults you, the HCM, as the manager even "
               "when the line manager was on the requisition and offer: change it to the right line manager. On work relationship info, "
               "choose Include in New Hire Report for every employee paid by the university. It puts the hire on the weekly report to "
               "the State of Tennessee, which forwards hires in other states; a wrong value leaves the person out. Exclude affiliates and contractors.")
    set_step(c, "Payroll details.",
             d="The payroll fills in from the offer; you validate what the recruiter entered and correct it if it's wrong. Salaried exempt "
               "staff are paid monthly, or semi-monthly in some states outside Tennessee. Hourly staff are paid biweekly or weekly; "
               "whether the role is a union role decides which. Time card fields depend on the payroll: check them against it, and ask "
               "Payroll when you're not sure.")
    set_step(c, "Salary: enter what they'll actually be paid.",
             d="Select the salary basis first, then enter the amount. For a 0.75 FTE (30 hours) at $58,000, enter $58,000; use the "
               "calculator to confirm. Oracle shows the full-time equivalent for reference.")
    quiz(c, 2, q="A new hire's National Identifier is blank. They're an international hire with no SSN. What happens?",
         o=["Leave it blank", "The International Tax Office issues a placeholder number, and Internal Talent Acquisition adds it",
            "You type 000-00-0000"],
         why="You can't enter it. ITO issues the placeholder number (PHN) and Internal Talent Acquisition adds it to the application. "
             "If it's blank for a US citizen or permanent resident, contact PEBC.")
    note("convert-pending-worker", "when pending workers appear and what to do if one is missing; always include Compensation; DOB "
         "and National ID load from HireRight; where to find citizenship; placeholder numbers through ITO and Internal Talent "
         "Acquisition; Working at Home instead of overriding location; line manager; New Hire Report; payrolls; salary basis.")

# ───────────── Hiring: rehires, staff, interns, non-workers ─────────────
def hiring_people(by):
    c = by["rehire-eligibility"]
    set_step(c, "Check the former employee's record before you commit.",
             d="Go to Our Workforce > Employment Info and search the person with the option to include terminated work relationships. "
               "If the person left from another business unit, you may not see them: your view is limited to your Areas of "
               "Responsibility. Reviewing eligibility for rehire is the recruiter's part.")
    set_step(c, "Never create a second person record.",
             d="For a rehire through a requisition, PEBC and Internal Talent Acquisition select the existing person record, so your "
               "conversion looks like any other pending worker. Never create a second person record: a duplicate splits the person's "
               "history, pay, and tax records.")
    add_watch(c, "Adding a work relationship happens on the offer as well as by hand. Don't submit a rehire transaction yourself if "
                 "the person is being hired on a requisition.")
    quiz(c, 3, q="A rehire on a requisition reaches you as a pending worker. Who chose the person record?",
         o=["You, during conversion", "Payroll", "PEBC and Internal Talent Acquisition, so it is the existing record"], a=2,
         why="PEBC and Internal Talent Acquisition select the existing person record, so the conversion looks like any other new hire.")
    note("rehire-eligibility", "recruiters review eligibility; Areas of Responsibility limit what you see; PEBC and Internal Talent "
         "Acquisition choose the person record; don't submit a rehire for someone on a requisition.")

    c = by["hire-staff"]
    set_step(c, "Work with the recruiter through interviews and the offer.",
             d="The recruiter manages candidates and the offer in Oracle Recruiting. The position should not change after the requisition "
               "is created. A recruiter redrafts an offer only for a system error, such as a duplicate person record, an incorrect action, "
               "or a business unit rejecting the offer approval because of inaccurate details.")
    set_step(c, "Convert the pending worker.",
             d="Our Workforce > Pending Workers > three dots > Convert. You can convert only after PEBC marks the background check cleared. "
               "Hire reason Hire employment, status Active payroll eligible, US home address, include in the New Hire Report. See: Convert a pending worker.")
    note("hire-staff", "the position doesn't change after the requisition; when an offer is redrafted; conversion only after clearance.")

    c = by["hire-interns"]
    c["intro"].append("Consult your engagement consultant (EC) about every intern, so the person is classified correctly. This matters "
                      "most when you plan to set the internship up as unpaid.")
    note("hire-interns", "consult your EC about every intern; owners are EC for classification and HRIS for the transaction.")

    c = by["hire-non-worker"]
    c["intro"] = ["Some people need Oracle access but aren't paid, such as observers and some contractors. Not every nonworker needs "
                  "Oracle access; add one only if they need it."]
    c["use_when"] = "Someone needs Oracle access, isn't an employee, and won't be paid."
    set_step(c, "Hire reason: Non-employment.", t="Add them with Add a Nonworker.",
             d="Our Workforce > Show More > Add a Nonworker. A nonworker is never a pending worker: a pending worker is someone about to "
               "become an employee. The exception is RPO recruiters, who are added as a direct hire through Hire an Employee because they "
               "need employee access to create offers.")
    watch(c, "Open item: confirm with HRIS when to use Add a Nonworker or Add a Contingent Worker",
          "Open item: confirm that Vanderbilt no longer uses Add a Contingent Worker.")
    add_watch(c, "Open item: confirm whether affiliates who won't be on campus need an I-9.")
    quiz(c, 3, q="How do you add an unpaid affiliate who needs Oracle access?",
         o=["Convert them as a pending worker", "Our Workforce > Show More > Add a Nonworker", "Hire an Employee"], a=1,
         why="Nonworkers are added with Add a Nonworker. They are never pending workers.")
    note("hire-non-worker", "added with Add a Nonworker, never as a pending worker; RPO recruiters are the exception; only when "
         "Oracle access is needed.")

# ───────────── Students ─────────────
def students(by):
    c = by["student-hiring-process"]
    set_step(c, "Complete the compliance step that matches the setup.",
             d="Student workers: I-9 only, no background check. Service Free Stipend and Student Expense Only: no I-9 and no background "
               "check, because these students don't perform services for pay.",
             sub=["Federal rules require Section 2 of Form I-9 within three business days of the first day of work for pay."])
    c = by["student-workers"]
    c["intro"].append("Student workers are never full time. Graduate student workers can work up to 29.5 hours a week, and "
                      "undergraduate student workers up to 19.")
    set_step(c, "N record only: add the employment Work Relationship.", t="Add the employment work relationship or an assignment.",
             sub=["Enrolled student (N) record only: add the employment Work Relationship.",
                  "Already has an employee (E) assignment: Add Assignment."])
    set_step(c, "Enter the position and assignment details, including the end date.",
             d="Pick the student position. Student jobs aren't in the job architecture and don't need a six-digit job code. Never "
               "reactivate an inactive position or repurpose a position. Enter the projected or actual end date that matches the student's work period.")
    rep(c, "F and M students follow the same three-day window", "International students on F-1 or M-1 visas follow the same three-day window")
    watch(c, "Open item: Vanderbilt student hour limits and end-date rules",
          "Open item: end-date rules (term end or academic year), and who confirms enrollment.")
    note("student-workers", "hour limits (29.5 a week for graduate, 19 for undergraduate students); student jobs need no six-digit job "
         "code; F-1 and M-1 students named; the two record cases on two lines.")

    c = by["add-assignment"]
    c["intro"][0] = ("Add Assignment is used mainly for students, who often hold more than one job. It is not for staff: staff can't hold "
                     "more than one assignment, because of ACA calculations and how primary assignments work in Oracle.")
    set_step(c, "Select Add Assignment, then the action reason.",
             d="Use the action reason guide to pick the reason. Don't pick one just because it's on the list.")
    watch(c, "Don't treat Add Assignment as a standard staff transaction.", "Don't use Add Assignment for staff. Staff can't hold more than one assignment.")
    watch(c, "Open item: confirm which action reasons to use for an added assignment.",
          "Open item: publish the action reason guide in a shared location HCMs can reach.")
    note("add-assignment", "staff can't hold more than one assignment; the action reason guide replaces asking HRIS each time; "
         "cutoffs point to the payroll calendar.")

    c = by["student-faculty-changes"]
    set_step(c, "To end an assignment at term end, use End Assignment in Change Assignment.",
             sub=["End Assignment: one or more assignments end, and the person keeps working on another.",
                  "Termination: all assignments end and the person no longer works for Vanderbilt. The Termination action also lets you "
                  "end the whole work relationship or only the selected assignment."])
    set_step(c, "Use a transfer, not Change Assignment, to move someone to another position in the BU.",
             d="Without a requisition, the HCM in the current business unit submits transfers, including transfer to faculty status.")
    add_watch(c, "A staff transfer from a requisition is processed by Internal Talent Acquisition, not you.")
    note("student-faculty-changes", "when to end an assignment and when to terminate; the requisition note moved to the watch-outs; "
         "cutoffs point to the payroll calendar.")

# ───────────── Payroll and time cards ─────────────
def payroll(by):
    c = by["hcm-role-in-payroll"]
    set_step(c, "Exempt (monthly) staff: hands off, with two exceptions.",
             t="Exempt staff: you act only when something extra is paid or something goes wrong.",
             d="Exempt staff are paid a salary on the monthly or semi-monthly payroll, from the salary on the record.",
             sub=["Add individual compensation when needed, such as a lump sum. Individual compensation is Oracle's term for pay in "
                  "addition to salary or an hourly rate.", "Work an issue with payroll when one comes up."])
    set_step(c, "Errors: you fix them",
             d="Fixing an error means correcting the record so retro processing can run. It doesn't mean calculating a correction and "
               "adding it as a lump sum. Work with payroll when you need information only payroll has, such as an overpayment amount. "
               "When a correction needs an off-cycle payment, you submit the off-cycle request, and payroll approves or denies it.")
    set_step(c, "Start with who the rules apply to.", t="Pay rules: start with who they apply to.")
    set_step(c, "Check the time card, then ask payroll.",
             d="In your weekly review, look at totals over 40, holiday weeks, and unusual pay codes. To ask how a rule applies at "
               "Vanderbilt, send payroll the employee's name, person number and assignment number, the pay period, what the time card "
               "shows, and which rule you're asking about.")
    rep(c, "Track the approval with the Oracle notifications bell.", "Track the approval in Created by Me.")
    set_step(c, "The effective date says when the pay is earned",
             d="Each payroll has its own HCM Transaction Cutoff on the HR/Payroll Calendar. A change approved before the cutoff can pay "
               "in that period; after it, the change waits for the next run.")
    rep(c, "Submit early and track the transaction with the notifications bell. Course: Compensation impacts on payroll processing.",
        "Submit early and track the transaction in Created by Me. Course: The Shared Administrative Calendar.")
    rep(c, "Course: Data integrity: bad data in, bad data out.", "Course: Oracle HCM structure and data integrity.")
    rep(c, "Run the weekly check and contact the manager before the deadline. Course: Weekly time card check.",
        "Review time cards weekly and contact the manager before the deadline. Course: UKG time cards.")
    set_step(c, "Terminate Employment used when the person keeps another job.",
             d="Ending the whole work relationship stops pay for every job. The termination action lets you select only the assignment "
               "that is ending. Course: End an assignment or terminate employment, including multiple assignments.")
    rep(c, "Course: When costing must be updated.", "Course: Costing essentials.")
    rep(c, "Course: Position management best practices.", "Course: Create a position.")
    quiz(c, 2, q="For exempt staff, when does the HCM step in?",
         o=["Every pay period, to approve hours", "Only to add individual compensation or work an issue", "Never"],
         why="You act on exempt pay only to add individual compensation, such as a lump sum, or to work an issue.")
    quiz(c, 7, q="An exempt employee's raise is approved after this month's cutoff. When is it most likely paid?")
    quiz(c, 8, why="Each payroll has its own cutoff on the HR/Payroll Calendar. Always check it.")
    note("hcm-role-in-payroll", "individual compensation; fixing means correcting the record so retro runs; what to send payroll; "
         "no fixed cutoff dates; exempt pay can be monthly or semi-monthly; select only the ending assignment in a termination; "
         "course names updated.")

    c = by["ukg-time-cards"]
    set_step(c, "Confirm every time card is complete and approved.",
             d="Review the time cards for your department in the Approval State column: Open, Submitted, or Approved (PayPrep Ready). "
               "A time card that isn't approved won't pay correctly. Approvals must be in before payroll locks the time cards; after "
               "that, an approval can't be removed unless payroll unlocks them first.")
    rep(c, "Time cards are due at noon on the Monday after the pay period ends; holiday weeks move it.",
        "Time cards are due by the Time Card Due deadline on the HR/Payroll Calendar; holiday weeks move it.")
    set_step(c, "Know the approval chain.",
             d="The employee submits their time card and the line manager approves it: the manager's approval is the sign-off. Payroll "
               "then locks the time cards so it can pull the time from UKG into Oracle. After that, an approval can't be removed unless "
               "payroll unlocks it first.", sub=["Employee submits", "Line manager approves", "Payroll locks the time cards to process pay"])
    rep(c, "Enter the hours: non-exempt PTO goes in 4-hour increments.", "Enter the hours in the increment the PTO policy allows.")
    c["steps"] = [s for s in c["steps"] if not s["t"].startswith("Help employees with their own time cards.")]
    add_watch(c, "Open item: Payroll to confirm the PTO increments for non-exempt and exempt staff.",
              "Open item: add how a manager delegates time card approvals when they will be out.",
              "Open item: confirm that UKG uses the same Areas of Responsibility as Oracle for HCMs.")
    quiz(c, 1, q="How often should you review time cards?", why="Review time cards weekly so employees are not paid late or incorrectly.")
    quiz(c, 4, o=["Employee approves, manager approves, payroll signs off", "Employee submits, line manager approves, payroll locks the time cards",
                  "HCM approves, payroll signs off"],
         why="The employee submits, the line manager approves, and payroll locks the time cards to process pay.")
    note("ukg-time-cards", "review time cards weekly; the manager's approval is the sign-off and payroll locks time cards; deadlines "
         "from the calendar; PTO increments, delegation, and UKG access are open items; a repeated step removed.")

    c = by["off-cycle-payment"]
    set_step(c, "Submit, or resubmit, the Oracle transaction, and wait for full approval.",
             d="Payroll can only pay what is on the record. Before you submit or resubmit, check that the transaction isn't already "
               "showing for the employee. Then find the transaction that failed and submit it again, or fix and resubmit it. You can't "
               "request an off-cycle payment until the transaction is fully approved.")
    watch(c, "Off-cycle is the only way exempt staff are paid outside the monthly payroll.",
          "Off-cycle is how any employee, exempt or non-exempt, is paid outside their regular payroll.")
    watch(c, "The HR/Payroll Calendar lists the off-cycle paycheck dates",
          "The HR/Payroll Calendar lists the off-cycle paycheck dates and the cutoff for each one.")
    note("off-cycle-payment", "check that the transaction isn't already showing before you resubmit; off-cycle applies to all staff; "
         "no fixed cutoff times.")

# ───────────── Individual compensation ─────────────
IC_PATH = "Our Workforce > Show More > Compensation > Individual Compensation"
NET_AMOUNT = ("The transaction has two value fields, Net and Amount. Net is what the employee takes home, and Oracle grosses it up to "
              "cover the taxes. Amount is the gross earnings value.")
BOTH_ERR = "Entering a value in both Net and Amount causes an error during payroll processing."

def individual_comp(by):
    c = by["net-one-time-stipend"]
    c["name"] = "Process grossed-up individual compensation"
    c["intro"][0] = ("Individual compensation is Oracle's term for pay in addition to salary or an hourly rate. Grossed up means the "
                     "employee takes home an exact amount: you enter the net amount and Oracle works out the gross to cover taxes. "
                     "Example: a $500 net at-home office payment.")
    c["use_when"] = "The employee should take home an exact amount of individual compensation."
    set_step(c, "Open Individual Compensation for the employee.",
             d=f"Go to {IC_PATH}. Set the effective as-of date before you search for the employee: if you need to backdate the payment "
               "and leave it at today, the action only lets you add it as of today. Find the correct assignment. The page lists any "
               "payments already awarded.", sub=[])
    set_step(c, "Plan: Lump sum payment.",
             d="Open the plan list and pick Lump sum payment. Lump sum is the plan for this scenario; other individual compensation "
               "plans fit other situations. The plan decides which pay element is used and how it is taxed and reported.")
    set_step(c, "Start date: the first day of the target payroll month.", t="Start date: the first day of the month the payment belongs to.",
             d="Pick the first day of the month the payment is for (for example, Nov 1). You can pick an earlier date only if you set the "
               "effective as-of date when you searched. If you miss the cutoff, keep the date in the right period: retro processing "
               "should pick it up, and the record stays true to what was supposed to happen.")
    set_step(c, "Enter the amount in the Net field (for example, $500).",
             d=NET_AMOUNT + " Leave Amount empty: in this scenario Oracle calculates it in the payroll from the value in Net. " + BOTH_ERR)
    set_step(c, "Click Continue, add comments and documentation, then Submit.",
             d="Attach documentation that confirms the amount, the effective date or dates, and the reason. Then select Submit.")
    watch(c, "Missed the cutoff (around the 18th)? Date it for next month.",
          "Open item: Payroll to confirm that retro processing picks up a payment entered after the cutoff.")
    add_watch(c, "Open item: add a list of the individual compensation plans and when each one is used.")
    note("net-one-time-stipend", "renamed to individual compensation; the quick action path; why the effective as-of date matters; Net "
         "and Amount explained; documentation confirms amount, dates, and reason; a late payment keeps its true date.")

    c = by["sign-on-bonus"]
    c["intro"][0] = ("Use this for any taxable one-time individual compensation entered at its gross amount, such as a retention bonus. "
                     "A sign-on bonus usually goes on the offer and the pending worker transaction, not here.")
    rep(c, "For an exact take-home amount, use Process grossed-up additional compensation.",
        "For an exact take-home amount, use Process grossed-up individual compensation.")
    set_step(c, "Open Individual Compensation for the employee.",
             d=f"Go to {IC_PATH}, set the effective as-of date, search the employee, and pick their assignment. The payment needs an "
               "open assignment. Compensation that is not a salary or hourly rate is entered here because it is not part of the base pay "
               "on the assignment.")
    set_step(c, "Enter the amount in the Amount field, not Net", t="Enter the amount in the Amount field, not Net.",
             d="Amount is gross: the employee pays the taxes. Leave Net empty. " + BOTH_ERR)
    set_step(c, "Click Continue, add comments and attachments, then Submit.",
             d="Attach supporting documentation; it is required. An offer letter isn't required. You can file a signed letter as a "
               "Compensation Letters document record.")
    watch(c, "Amount = gross. Net = take-home.", "Amount = gross. Net = take-home. " + BOTH_ERR)
    watch(c, "Open item: add the award compensation guide to this course.",
          "Open item: add a resource listing the individual compensation options and when each is used.")
    note("sign-on-bonus", "less tied to sign-on bonuses and offer letters; the quick action path; supporting documentation required; "
         "entering both Net and Amount causes an error.")

    c = by["staff-supplement"]
    set_step(c, "Open Individual Compensation for the employee.",
             d=f"Go to {IC_PATH} and search the employee. Supplements are recurring payments in addition to their base salary.")
    set_step(c, "Click Continue for comments or attachments, then Submit.",
             d="Attach supporting documentation, such as the interim pay letter: HRIS requires it. You can also file it as a Compensation "
               "Letters document record. If it's Ongoing, put a reminder on your calendar to end it.")
    note("staff-supplement", "the quick action path; in addition to base salary; supporting documentation required.")

    rep(by["hcm-role-in-payroll"], "Process grossed-up additional compensation", "Process grossed-up individual compensation")
    b = G.BEFORE["net-one-time-stipend"]
    b["tx"] = "Grossed-up individual compensation (net payment)"
    b["checks"] = [x.replace(" Past the cutoff, date it for next month.", "") for x in b["checks"]]
    b["checks"] = [x.replace("Start date is the first day of the target payroll month.", "Start date is the first day of the month the payment belongs to.") for x in b["checks"]]
    G.BEFORE["sign-on-bonus"]["checks"] = [x.replace("The amount is in Amount, not Net. Amount is gross.",
                                                     "The amount is in Amount only. Amount is gross; a value in both fields causes an error.")
                                           for x in G.BEFORE["sign-on-bonus"]["checks"]]

# ───────────── Assignments and terminations ─────────────
def assignments(by):
    c = by["change-assignment"]
    set_step(c, "Enter the effective date.",
             d="The effective date is the date the change takes effect on the assignment. The payroll cutoff is a separate date: it "
               "decides which payroll can process the change. If Oracle warns about a future-dated change, open the employee's "
               "Employment Info and look at the future-dated entries in the history; it may be another HCM's transaction.")
    set_step(c, "Check the Position Override toggles.",
             d="Position Override toggles decide where a field's value comes from. On (blue): the assignment synchronizes with the "
               "position. Off (gray): the assignment keeps the value it has now. Fields that can differ between employees in the same "
               "position, such as Location, Working Hours, and Manager Name, don't sync by default, so you can keep each one true to the "
               "employee's actual work arrangement.")
    set_step(c, "Verify the manager before the position overrides it.",
             d="The manager on the position may not be the employee's actual manager. Best practice is to leave the manager off the "
               "position and keep it on the assignment. Check who the employee really reports to before you let the position's Manager "
               "Name replace the value on the assignment.")
    set_step(c, "Update the fields that are changing, including the Business Title.", t="Update the fields that are changing.",
             d="Change only the fields that aren't grayed out. Don't change the Business Title: Oracle sets it to the job title of the "
               "job on the position. Changing the position updates it when the new position has a different job code.")
    set_step(c, "Fill in the required assignment information.",
             d="Keep the assignment attributes current, such as Working at Home, manager status, working with minors, and driving for "
               "the university.")
    watch(c, "One employee can have three different titles", "Business title and job title are the same. Oracle maintains it; HCMs do not update it.")
    rep(c, "such as work-from-home status, manager status, remote or hybrid work, working with minors, and driving for the university",
        "such as Working at Home, manager status, working with minors, and driving for the university")
    add_watch(c, "Use Transfer, not Change Assignment, when the employee moves to another business unit. Ideally Internal Talent "
                 "Acquisition processes it, as a staff member moving to a new staff position on a requisition.",
              "Open item: confirm the action reason to select when one transaction makes several changes to the assignment.")
    note("change-assignment", "where to look for future-dated changes; why some fields don't sync from the position; the manager "
         "belongs on the assignment; business title is set by Oracle; Working at Home; supporting documentation required for pay "
         "changes; cutoffs point to the payroll calendar.")

    c = by["change-working-hours"]
    rep(c, "Add Payroll Details if it's needed, for example when the employee changes from exempt to non-exempt.",
        "Add Payroll Details when the change moves the person to a different payroll, for example from exempt (monthly) to non-exempt "
        "(biweekly), so you can transfer their payroll.")
    watch(c, "Open item: confirm the action reason for a combined working hours and salary change.",
          "Open item: confirm the action reason for a combined working hours and salary change. The review suggests Position Change Within a Business Unit.")
    note("change-working-hours", "Payroll Details explained as moving the person to a different payroll; cutoffs point to the payroll calendar.")

    c = by["change-salary"]
    c["intro"][0] = ("Use Change Salary for salary changes outside the annual increase event: retention, reclass, market, counteroffer, "
                     "equity, or an FTE change.")
    c["intro"][1] = ("Start from Employment Info: review the assignment first, then choose Change Salary on the right assignment. The Quick "
                     "Action reaches the same screen.")
    set_step(c, "Open Change Salary for the employee.",
             d="Go to Our Workforce > Employment Info and search for the employee. Review the assignment information, select the right "
               "assignment (check the job title and work unit if there is more than one), then choose Change Salary. You can also start "
               "from Quick Actions > Change Salary.")
    set_step(c, "Enter the effective date: when the new salary starts.",
             d="The first section of the page asks when the change happens and why. Pick the date the new salary starts. Oracle pays the "
               "new salary from this date; the HR/Payroll Calendar shows which payroll processes it.")
    set_step(c, "File the supporting document on the personnel record.",
             d="Add the signed letter (for example, a retention letter) in the Document Records section of this transaction. It uploads "
               "to the employee's document records once the transaction is approved, so you don't need a second transaction.")
    rep(c, "Don't use them for off-cycle changes.", "Don't use them for changes outside the annual increase event.")
    watch(c, "Oracle needs little in comments and attachments",
          "Central HR reviews every transaction for accuracy. Comments and attachments that give the context help them confirm all "
          "required updates were made. Many departmental finance approvers also want more; confirm what your FUM expects.")
    watch(c, "The monthly (exempt) HCM Transaction Cutoff is the 18th", "The HR/Payroll Calendar is the source of truth for every cutoff.")
    quiz(c, 3, o=["Nowhere; Oracle doesn't need it", "In the transaction's Document Records section, as a Compensation Letters document record", "An email to payroll"],
         why="Add it in the transaction's Document Records section. It uploads to the personnel record once approved.")
    note("change-salary", "start from Employment Info; changes outside the annual increase event; add the letter in the transaction's "
         "Document Records section; central HR reviews for accuracy; no fixed cutoff dates; owner is HRIS.")

    c = by["promote"]
    rep(c, "You cannot change a position that has more than one incumbent.",
        "If you change a position that has more than one incumbent, make sure the change should apply to all of them.")
    quiz(c, 3, q="After moving the person to the new position, what must you still review?")
    note("promote", "changing a position with more than one incumbent; supporting documentation for pay changes; cutoffs point to the payroll calendar.")

    c = by["transfer-without-requisition"]
    c["intro"].append("Promotion: a role change within a business unit, usually with a level increase and a pay change. Transfer: a move "
                      "to another business unit, which can be a promotion, a lateral move, or a step down. Both are submitted the same way.")
    pre = {1: "With a requisition: ", 2: "With a requisition: ", 3: "With a requisition: ", 4: "With a requisition: ",
           5: "No requisition: ", 6: "No requisition: ", 7: "No requisition: ", 8: "No requisition: ", 9: "No requisition: ", 10: "No requisition: "}
    for i, p in pre.items():
        s = c["steps"][i - 1]; s["t"] = p + s["t"][0].lower() + s["t"][1:]
    c["steps"][4]["d"] = ("Only when no requisition is involved: Our Workforce > Employment Info, search for the employee, then Transfer.")
    c["steps"][7]["d"] = ("Usually Competitive transfer. Organization transfer: planned within your business unit, such as a July 1 "
                          "reorganization. Transfer to faculty status: a staff member becomes faculty.")
    c["steps"][10]["t"] = "Either way: after approval, review the employee in Employment Info."
    note("transfer-without-requisition", "split into the two paths, with and without a requisition; promotion and transfer defined; "
         "competitive transfer; supporting documentation for pay changes.")

    note("voluntary-termination", "attach the resignation letter or email; cutoffs point to the payroll calendar.")

    c = by["reduction-in-force"]
    c["intro"].append("A RIF never happens without central HR support. Engage your EC (people advisor) before anything is planned: they "
                      "know the prerequisites that must be met before someone can be RIFed.")
    note("reduction-in-force", "central HR and EC support required; attach the separation notice or agreement; owner adds EC.")

    c = by["involuntary-termination"]
    set_step(c, "Rehire field: No or Not specified", t="Recommended for Rehire: No or Not Specified, per your PCB consultant and leadership.")
    watch(c, "Open item: confirm the exact name of the rehire eligibility field",
          "The rehire field is Recommended for Rehire. Options are Yes, No, and Not Specified, and Not Specified is the default.")
    note("involuntary-termination", "Recommended for Rehire named, with its options and default; attach the separation notice; owner adds EC and Employee Relations.")
    note("end-assignment-vs-terminate", "attach the separation notice or agreement; cutoffs point to the payroll calendar.")

    c = by["offboarding-requirements"]
    i = next(i for i, s in enumerate(c["steps"]) if s["t"].startswith("Check assignments and move direct reports first."))
    c["steps"][i:i + 1] = [
        {"t": "Check for other assignments.", "d": "In Employment Info, check whether the person has other assignments. End only yours if they keep one."},
        {"t": "Move direct reports first.", "d": "Move any direct reports to a new manager before the termination date."}]
    set_step(c, "Let payroll handle final pay once the termination is in.", d="Termination stops pay and Oracle notifies payroll.")
    set_step(c, "Review costing for the ending assignment.", t="Know that costing ends with the assignment.",
             d="Costing set up on the assignment ends with it, because those pay elements won't run anymore.")
    add_watch(c, "Open item: confirm whether any costing review is needed when an assignment ends.")
    note("offboarding-requirements", "other assignments and direct reports are separate checklist items; no cutoff dates; costing ends with the assignment.")

# ───────────── Leave, costing, records, reporting ─────────────
def leave_records(by):
    c = by["fmla-tmla-transactions"]
    c["name"] = "Entering and managing FMLA/TMLA absences (continuous vs. intermittent)"
    add_watch(c, "Open item: add the assignment statuses used during a leave.")
    note("fmla-tmla-transactions", "renamed to absences; assignment statuses added as an open item; owner is the Leave team.")
    note("leave-workflows", "owner is Benefits and Leave.")
    note("exempt-time-off", "owner is Benefits and Leave, with Payroll.")

    quiz(by["costing-fundamentals"], 6, q="Element costing and assignment costing are not the same. Which one determines the costing?")
    note("costing-fundamentals", "knowledge check reworded.")

    c = by["add-document-record"]
    c["intro"][1] = ("HCMs upload employment agreements, written and final discipline letters, PIP documents, reclassification and "
                     "compensation letters, and resignation letters or emails. Leave and accommodation records are stored elsewhere.")
    c["table"]["rows"] = [r for r in c["table"]["rows"] if not r[0].startswith("New York wage notices")]
    for r in c["table"]["rows"]:
        if r[0] == "Compensation Letters":
            r[1] += (" When you submit a change on the assignment, load the letter in the transaction's Document Records section instead "
                     "of a separate record: it uploads to the employee's document records once the transaction is approved.")
    watch(c, "Open item: confirm the document types for employment agreements, resignation letters, and New York wage notices.",
          "Open item: confirm the document types for employment agreements and resignation letters.")
    note("add-document-record", "New York wage notices removed (now automated in Oracle); compensation letters can go in the transaction's Document Records section.")

    watch(by["bi-intro-playbook"], "Open item: confirm where the Departmental Playbook lives",
          "The Departmental Playbook is on the Oracle home page: Reporting > Departmental Playbook.")
    note("bi-intro-playbook", "path to the Departmental Playbook; owner is DSA and VUIT.")
    note("reporting-201", "owner is DSA and VUIT.")
    note("reporting-301", "owner is DSA and VUIT.")
    note("what-to-attach", "anything that affects pay now requires supporting documentation, following the payroll audit.")

# ───────────── apply ─────────────
def leftovers(by, verify):
    """Wording the review asked to change everywhere: fixed cutoff dates, the notifications bell for tracking, old names."""
    rep(by["exempt-time-off"], "The monthly cutoff is the 18th in most months and earlier in December. Check the payroll calendar, which is the source of truth.",
        "Check the HR/Payroll Calendar for the cutoff, which is the source of truth.")
    rep(by["fmla-tmla-transactions"], "Submit and track the approval with the notifications bell.", "Submit and track the approval in Created by Me.")
    rep(by["leave-workflows"], "Track progress with the notifications bell at the top of Oracle.", "Track progress in Created by Me on the Oracle home screen.")
    rep(by["student-faculty-changes"], "Exempt (monthly) cutoff is around the 18th; the payroll calendar is the source of truth.",
        "Check the HR/Payroll Calendar for the cutoff.")
    verify["background-checks"] = ["that a regular HCM (not a super-user) sees Our Workforce and this quick action"]
    verify["create-requisition"] = [v for v in verify["create-requisition"] if v != "Cielo billing terms"]
    verify["i9-background-by-worker-type"] = [v.replace("Formstack request link", "Compliance Request Form") for v in verify["i9-background-by-worker-type"]]

def snapshot_aids(courses):
    """Map each detailed job aid step to the course step it was built from, before the edits."""
    out = {}
    for c in courses:
        d = c.get("detailed")
        if not d: continue
        by_t = {s["t"]: s for s in c["steps"]}
        out[c["slug"]] = [(a, by_t.get(a["t"])) for a in d["steps"]]
    return out

def refresh_aids(snap):
    """The job aid says what the course says: copy each edited step's text into its job aid step."""
    for pairs in snap.values():
        for a, s in pairs:
            if s is not None:
                a["t"], a["d"] = s["t"], s.get("d", "")

def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    snap = snapshot_aids(courses)
    apply_owners()
    apply_governance()
    for part in (start_here, hiring_positions, hiring_requisitions, hiring_people, students, payroll, individual_comp, assignments, leave_records):
        part(by)
    leftovers(by, verify)
    refresh_aids(snap)
    for c in courses:   # the two table courses read governance, so rebuild their rows
        t = c.get("table") or {}
        if t.get("title", "").startswith("Who owns what"): t["rows"] = G.who_rows()
        if t.get("title", "").startswith("What to attach"): t["rows"] = G.docs_rows()
    for s in ("create-position", "update-position", "change-assignment", "change-working-hours", "promote", "add-assignment",
              "student-faculty-changes", "voluntary-termination"):
        NOTES.setdefault(s, "From the HRIS and Talent Acquisition review: cutoffs point to the payroll calendar.")
    return courses
