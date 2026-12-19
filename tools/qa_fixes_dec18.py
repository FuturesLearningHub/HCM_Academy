"""Independent QA fixes (Dec 18, 2026). Three reviewers checked every course against its video; these are the
text fixes that follow from the videos and the reviewers' notes. Runs just before videos_truth_dec18."""
CHANGED_ON = "Dec 18, 2026"
NOTES = {}
KEYS = ("intro", "use_when", "steps", "table", "extra_tables", "watch", "quiz")


def _walk(x, old, new, hits):
    if isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, str):
                if old in v:
                    x[i] = v.replace(old, new); hits[0] += v.count(old)
            else:
                _walk(v, old, new, hits)
    elif isinstance(x, dict):
        for k, v in x.items():
            if isinstance(v, str):
                if old in v:
                    x[k] = v.replace(old, new); hits[0] += v.count(old)
            else:
                _walk(v, old, new, hits)


def _rep(c, old, new):
    hits = [0]
    for k in KEYS:
        if c.get(k) is not None:
            _walk(c[k], old, new, hits)
    assert hits[0] >= 1, (c["slug"], old[:70])


FIX = {
    "what-is-an-hcm": [
        ("You. To confirm: who enters intermittent occurrences.", "You enter FMLA occurrences in hours, from the Leave team's formal document."),
        ("To confirm: the approval routing for each absence type.", "The Leave team approves absences beyond regular PTO. Line managers approve regular PTO."),
        ("You, after the clear to start email.\", \"Your business unit entity (BU-E) approver, then HRIS.", None),
    ],
    "hcm-structure": [
        ("A group inside a business unit where people sit and are costed by default", "A group inside a business unit where people are organized"),
        ("work units sit inside it, and people are costed to the work unit by default.", "work units sit inside it."),
        ("(such as work unit, job, and location)", "(such as work unit and job)"),
        ("where people are organized and, by default, costed.", "where people are organized."),
    ],
    "job-architecture-oracle": [
        ("Compensation manages grades and pay ranges. They aren't in Oracle today.", "Grades aren't used: growth stream and level identify the job. Compensation manages pay ranges, which aren't in Oracle today."),
        ("Six-digit codes are for staff and faculty jobs mapped so far.", "Six-digit codes are for the staff jobs mapped so far. Student, faculty, and other worker types are outside the job architecture."),
    ],
    "costing-fundamentals": [
        ("This covers everything costed to a POET string, not only grants.", "Every assignment needs costing, not only the ones charged to a POET string."),
    ],
    "student-workers": [
        ("The employer must physically examine original documents from the Form I-9 lists.", "PCB Operations completes Section 2, not the HCM, and virtual options are available."),
        ("Original documents, examined in person", "PCB Operations completes Section 2, not the HCM."),
    ],
    "quick-actions-person-info": [
        ("Use it for planned time away so transactions are not stuck waiting on you.", "If you also approve transactions, for example as a manager, use it before planned time away so nothing is stuck waiting on you."),
    ],
    "hire-interns": [
        ("The legal employer is Vanderbilt.", "The legal employer is The Vanderbilt University."),
        ("Open item: confirm category with your EC", "To confirm: the category, with your EC."),
    ],
    "early-faculty-hire": [
        ("The hire date is the first period in which the faculty member gets paid.", "The hire date is the date on the appointment letter."),
        ("On When and why, select the 99032 position. On the Assignment page,", "The 99032 position you selected on When and why sets these. On the Assignment page,"),
        ("(for example, 8/15)", "(for example, 8/15, when the salary starts 8/16)"),
    ],
    "student-faculty-changes": [
        ("A faculty member moves to a different position in the same BU. What do you use?", "A student moves to a different position in the same BU. What do you use?"),
    ],
    "ukg-time-cards": [("Why filter to your department name in UKG?", "Why filter to your business unit or work unit in UKG?")],
    "hcm-role-in-payroll": [("Vanderbilt's holiday rules are an open item, so ask payroll.", "Holiday pay comes from Vanderbilt policy, so check with payroll.")],
    "change-working-hours": [
        ("Ask HRIS which reason to use until the course names it.", "Ask HRIS which reason to use."),
        ("Change Salary with the reason Change in working hours", "Change Salary with the reason Change in Work Hours"),
    ],
    "student-expense-only": [("Enter the Default Expense Account so payroll can submit an expense report.", "Enter the Default Expense Account, where the student's expense reports are charged.")],
    "what-to-attach": [("for example Annual Increase.", "for example Annual Increase Letter.")],
}


import json as _json, os as _os
_F = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "feedback_dec18b_steps.json")
REWORKED = set(_json.load(open(_F))) if _os.path.exists(_F) else set()


def apply(COURSES, VERIFY):
    by = {c["slug"]: c for c in COURSES}
    for slug, L in FIX.items():
        c = by[slug]
        for old, new in L:
            if new is None:
                continue
            try:
                _rep(c, old, new)
            except AssertionError:
                if slug not in REWORKED: raise   # reworked from the Dec 18 notes: its new steps may already carry the fix
    t = by["what-is-an-hcm"]["table"]["rows"]
    row = next(r for r in t if r[0].startswith("Convert a pending worker"))
    assert row[2] == "Your business unit entity (BU-E) approver, then HRIS.", row
    row[2] = "Your business unit entity (BU-E) approver, then PEBC, then HRIS."
    c = by["costing-fundamentals"]
    n = len(c["watch"]); c["watch"] = [w for w in c["watch"] if "walkthroughs recorded yet" not in w]; assert len(c["watch"]) == n - 1
    v = VERIFY["costing-fundamentals"]; n = len(v)
    VERIFY["costing-fundamentals"] = [x for x in v if "open items on default costing" not in x]; assert len(VERIFY["costing-fundamentals"]) == n - 1
    c = by["leave-workflows"]
    if len(c["intro"]) > 1 and "still needs to be confirmed" in c["intro"][1]: c["intro"] = c["intro"][:1]   # gone already when the Dec 18 notes rewrote the intro
