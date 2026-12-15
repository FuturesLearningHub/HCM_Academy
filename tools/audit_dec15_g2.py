# Fixes from the Dec 15, 2026 audit (group 2) of course text vs job aid vs narrated video, for the Hiring and Student
# Employment courses. The course text is the source of truth, except where an audit decision says otherwise: Recommended for
# Rehire is No only when the people advisor says so (Yes otherwise, Not Specified is the default); the position should not
# change after the requisition or offer (the recruiter redrafts an offer only for a system error); a move to another position
# in the same business unit is Change Assignment with the reason Position Change Within a Business Unit, and Transfer is for
# another business unit; an open item is never presented as fact. Most fixes were made in the videos (tools/video/<scene>.html
# and narration). apply(COURSES, VERIFY) edits the course dicts in place and keeps the detailed job aid in step with the
# steps, one video still per step. Rules: no em or en dashes; no individual names.

CHANGED_ON = "Dec 15, 2026"

NOTES = {
    "convert-pending-worker": ("Step 5 now says the position should not change after the requisition or offer, the job aid has "
                               "a picture for all 16 steps, and the rebuilt video checks Compensation, looks up citizenship, "
                               "keeps the location for remote hires, and tracks the approval in Created by Me."),
    "rehire-eligibility": ("Recommended for Rehire is No only when the people advisor says the person is not recommended, "
                           "otherwise Yes, and the video now shows PEBC and Internal Talent Acquisition selecting the existing "
                           "person record."),
    "hire-staff": "The video now says the position should not change after the offer and an offer is redrafted only for a system error.",
    "student-expense-only": ("The video now shows Salaried in step 13, counts 11 sections throughout, and closes with the "
                             "no I-9, no background check, and new hire report watch-out."),
    "student-workers": ("Step 2 now starts from the three-dot menu on the student's Employment Info record, as Add an "
                        "assignment does, and step 6 no longer states an element account that is still being confirmed."),
    "early-faculty-hire": "The video now enters the legal employer in step 3 and submits only after the background check step.",
    "hire-non-worker": ("The video now gives the RPO recruiter exception in step 1 and closes with the background check "
                        "watch-out for affiliates on campus."),
    "student-faculty-changes": ("A move to another position in the same business unit is now Change Assignment with the "
                                "reason Position Change Within a Business Unit; Transfer is for another business unit."),
}

# slug: [(step number, field, old, new)]; old must be the field's current text (or a sub bullet for field "sub")
STEPS = {
    "convert-pending-worker": [
        (5, "d", "If the position changed after the offer (the recruiter has already sent a new offer letter), select the "
                 "correct position here. Make any pre-hire corrections at this step.",
         "The position should not change after the requisition or offer; a recruiter redrafts an offer only for a system "
         "error. Make any pre-hire corrections at this step."),
    ],
    "rehire-eligibility": [
        (1, "sub", "Misconduct: No or Not specified, per your PCB consultant.",
         "No only when the people advisor says the person is not recommended; otherwise Yes. Not Specified is the default."),
    ],
    "student-workers": [
        (2, "d", "From Our Workforce > Quick Actions, choose the matching action (Create Work Relationship or Add Assignment). "
                 "Pick the legal employer, worker type Employee, and start date.",
         "In Our Workforce > Employment Info, open the student's record and click the three dots (More Actions), then choose "
         "the matching action: Create Work Relationship or Add Assignment. Starting from Employment Info is the recommended "
         "path. Pick the legal employer, worker type Employee, and start date."),
        (6, "d", "Then open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where "
                 "each one is in approval. After approval, confirm the assignment in Employment Info. Student pay costs to "
                 "element account 5130. Make sure the student appears in UKG and that the manager approves time cards each "
                 "pay period.",
         "Then open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where each one "
         "is in approval. After approval, confirm the assignment and its costing in Employment Info. Make sure the student "
         "appears in UKG and that the manager approves time cards each pay period."),
    ],
    "student-faculty-changes": [
        (4, "t", "Use a transfer, not Change Assignment, to move someone to another position in the BU.",
         "Another position: Change Assignment in the same BU, Transfer for another BU."),
        (4, "d", "Without a requisition, the HCM in the current business unit submits transfers, including transfer to faculty "
                 "status.",
         "Within the same business unit, use Change Assignment with the reason Position Change Within a Business Unit. To move "
         "someone to another business unit, use Transfer. Without a requisition, the HCM in the current business unit "
         "submits transfers, including transfer to faculty status."),
    ],
}

# (slug, old watch-out, new watch-out)
WATCH = [
    ("student-faculty-changes", "Moving a person to another position in the BU is a transfer. Do not use Change Assignment for it.",
     "A move to another position in the same BU is Change Assignment with the reason Position Change Within a Business Unit. "
     "A move to another BU is a Transfer."),
]

# (slug, question text, replacement question)
QUIZ = [
    ("student-faculty-changes", "A faculty member moves to a different position in the same BU, with no requisition. What is it?",
     {"q": "A faculty member moves to a different position in the same BU. What do you use?",
      "o": ["Change Assignment, with the reason Position Change Within a Business Unit", "A transfer submitted by the HCM in the current BU", "A new hire"],
      "a": 0,
      "why": "Within the same business unit, use Change Assignment with the reason Position Change Within a Business Unit. Transfer is for a move to another business unit."}),
]

VERIFY_ADD = {
    "student-workers": ["that Create Work Relationship and Add Assignment appear in the three-dot menu (More Actions) on the "
                        "student's Employment Info record"],
    "student-faculty-changes": ["the Change Assignment action reason Position Change Within a Business Unit, and that Transfer "
                                "is used only for a move to another business unit"],
}

# The "Before you submit" check for the same course (tools/governance.py BEFORE), patched here so it matches D2
GOV_CHECK = ("student-faculty-changes", "A move to another position is a transfer, not Change Assignment.",
             "A move to another position in the same BU is Change Assignment (reason Position Change Within a Business Unit); "
             "a move to another BU is a Transfer.")

REBUILD = ["convert-pending-worker", "rehire-eligibility", "student-workers", "student-faculty-changes"]


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    for slug, edits in STEPS.items():
        st = by[slug]["steps"]
        for n, field, old, new in edits:
            s = st[n - 1]
            if field == "sub":
                assert old in (s.get("sub") or []), f"{slug} step {n}: sub bullet not found"
                s["sub"] = [new if b == old else b for b in s["sub"]]
            else:
                assert s.get(field) == old, f"{slug} step {n}: {field} text not found"
                s[field] = new
    for slug, old, new in WATCH:
        w = by[slug]["watch"]
        assert old in w, f"{slug}: watch-out not found: {old}"
        w[w.index(old)] = new
    for slug, q, new in QUIZ:
        qs = by[slug]["quiz"]
        i = next((i for i, x in enumerate(qs) if x["q"] == q), None)
        assert i is not None, f"{slug}: quiz question not found: {q}"
        qs[i] = new
    for slug, items in VERIFY_ADD.items():
        v = list(verify.get(slug, []))
        for x in items:
            if x not in v:
                v.append(x)
        verify[slug] = v
    import governance
    slug, old, new = GOV_CHECK
    checks = governance.BEFORE[slug]["checks"]
    if old in checks:
        checks[checks.index(old)] = new
    assert new in checks, f"{slug}: Before you submit check not found"
    for slug in REBUILD:
        c = by[slug]
        rows = []
        for i, s in enumerate(c["steps"], 1):
            r = {"t": s["t"], "d": s.get("d", "")}
            if s.get("sub"):
                r["sub"] = list(s["sub"])
            r["img"] = f"step-{i:02d}.jpg"
            rows.append(r)
        c["detailed"]["steps"] = rows
    return courses
