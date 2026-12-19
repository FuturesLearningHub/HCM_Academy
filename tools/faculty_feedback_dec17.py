"""Faculty Hiring & Costing feedback (Dec 17, 2026): the course text follows the corrected videos.

The faculty reviewers' edits, by course:
  - ferdc: no "off-cycle"; retirement dates differ by school (A&S: August 15 or December 31); a 01/01 FERDC does get its
    award, paid January 31; the action reason can be Retirement, Change Position Name, or Assignment Category; wait for each
    approval (position change, assignment, payroll relationship, costing, award).
  - emeritus: renamed Emeritus update (not everyone comes from FERDC); the reason can be Change Position Name; wait for the
    position change workflow before Change Assignment; no "never terminate and rehire" callout.
  - student-faculty-changes and end-assignment-vs-terminate: an assignment ends through Terminate Employment (the assignment
    that is not primary, then Assignment); a transfer is only outside the business unit; PCB processes staff promotions.
  - costing-fundamentals and enter-edit-costing: every assignment needs costing, blank costing is an error, there is no
    default; element costing allocates that element and doesn't override the assignment; Account blank on an assignment;
    segments don't default, enter zeros (0000 for no project); Allocation Type always blank; the POET clearing COA; a retro
    is for salary already charged to the wrong source, and goes to Research Finance only when a grant is affected.
Blank costing "uses the work unit default" is also corrected in hcm-structure, rehire-eligibility, hire-staff, add-assignment.
Hire a faculty member and Early faculty hire are edited in their own modules (faculty_dec16, early_faculty_hire_dec14).
Each edit names the text it replaces, so a stale edit fails the build.
"""

CLR = "380.05.38600.5140.000.000.000.VUI.0"

# (slug, path, old, new). old=None replaces the whole value; otherwise old must be in the value and is replaced.
EDITS = [
    # ---------------------------------------------------------------- FERDC
    ("ferdc", ("steps", 2, "d"), None,
     "Select Edit, then Update. The effective date is the day after the retirement date, such as 08/16 or 01/01. "
     "Retirement dates differ by school; in Arts and Science they are usually August 15 or December 31. The action reason can "
     "be Retirement, Change Position Name, or Assignment Category. All are acceptable."),
    ("ferdc", ("steps", 2, "sub", 1), "Off-cycle: 01/01", "December 31 retirement: 01/01"),
    ("ferdc", ("steps", 2, "sub", 2), None, "Action Reason: Retirement, Change Position Name, or Assignment Category"),
    ("ferdc", ("steps", 4, "d"), "Open the faculty member's payroll relationship",
     "Wait for the position change to be approved, and check that the assignment shows the FERDC position. Then open the "
     "faculty member's payroll relationship"),
    ("ferdc", ("steps", 5, "d"), "In the faculty member's costing,", "Once payroll is approved, in the faculty member's costing,"),
    ("ferdc", ("steps", 5, "d"), "Leave the Account segment blank.", "Leave the Account field blank."),
    ("ferdc", ("steps", 7, "d"), None,
     "Wait for each approval before the next step: the position change, then the assignment, the payroll relationship, and "
     "costing. The award comes last. Until the position change reaches the assignment, the award option may not be available."),
    ("ferdc", ("steps", 8, "d"), "so it pays on September 30.",
     "so it pays on September 30. For a FERDC effective 01/01, date it January 1, so it pays on January 31."),
    ("ferdc", ("steps", 8, "sub", 3), None, "Effective 01/01: dated January 1, paid January 31"),
    ("ferdc", ("watch", 2), None, "Wait for each approval before the next step: position change, assignment, payroll "
                                  "relationship, costing, then the award. A 01/01 FERDC gets its award too, paid January 31."),
    ("ferdc", ("quiz", 0, "why"), None, "08/16 is the day after an August 15 retirement. Retirement dates differ by school."),
    ("ferdc", ("quiz", 1), None, dict(
        q="Which action reason can you use on the FERDC position update?",
        o=["Only Assignment Category", "Retirement, Change Position Name, or Assignment Category", "Reclassification"], a=1,
        why="Any of the three is acceptable: Retirement, Change Position Name, or Assignment Category.")),
    # ---------------------------------------------------------------- Emeritus update
    ("emeritus", ("name",), None, "Emeritus update"),
    ("emeritus", ("title_pre",), None, "Emeritus"),
    ("emeritus", ("title_em",), None, "update"),
    ("emeritus", ("intro", 1), None,
     "Not every faculty member goes through FERDC: some retire straight to Emeritus. Either way, it's a position update, then a "
     "Change Assignment, effective the day after FERDC or the appointment ends."),
    ("emeritus", ("steps", 3, "d"), None,
     "Select Edit, then Update. The effective date is the day after FERDC or the appointment ends. The action reason can be "
     "Assignment Category or Change Position Name."),
    ("emeritus", ("steps", 5, "d"), "Open Change Assignment",
     "Wait for the position change to complete its workflow. Then open Change Assignment"),
    ("emeritus", ("steps", 6, "d"), None,
     "Keep the order. Submit the position change, wait for it to complete its workflow, and only then submit Change Assignment, "
     "with the same effective date."),
    ("emeritus", ("watch", 0), None, "Wait for the position change to complete its workflow before you update the assignment."),
    ("emeritus", ("watch", 2), None, "Both changes take effect the day after FERDC or the appointment ends."),
    ("emeritus", ("quiz", 0, "q"), None, "How do you move a faculty member to Emeritus?"),
    ("emeritus", ("quiz", 0, "why"), None,
     "A position update, then Change Assignment once the position change completes its workflow."),
    ("emeritus", ("video", "title"), None, "Emeritus update in Oracle HCM"),
    ("emeritus", ("detailed", "title"), None, "Emeritus update, step by step"),
    # ---------------------------------------------------------------- Student and faculty assignment changes
    ("student-faculty-changes", ("steps", 2, "d"), None,
     "Open Terminate Employment (Our Workforce > Show More). Select the assignment you want to end, and make sure it isn't the "
     "primary assignment. Then choose what you're terminating: Assignment ends only that assignment; Work relationship ends "
     "them all. At term end, end only the assignment, with the last day of the term."),
    ("student-faculty-changes", ("steps", 2, "sub", 0), None,
     "Assignment: that assignment ends, and the person keeps working on another."),
    ("student-faculty-changes", ("steps", 3, "d"), None,
     "Student moving to another position in the same business unit: Change Assignment, with the reason Position Change Within "
     "a Business Unit, and enter the new position number. Faculty: update the position name in Workforce Structures. Use a "
     "Transfer only for a move outside your business unit. When a staff member is promoted or takes a new position, PCB "
     "processes the transfer."),
    ("student-faculty-changes", ("watch", 1), None,
     "Transfer only outside your business unit. A student's new position in the same business unit is Change Assignment with "
     "the new position number; for faculty, update the position name in Workforce Structures."),
    ("student-faculty-changes", ("watch", 3), None, "PCB processes the transfer when a staff member is promoted or takes a new "
                                                    "position, not you."),
    ("student-faculty-changes", ("quiz", 1, "why"), None,
     "Within the same business unit, a student's move is Change Assignment with the reason Position Change Within a Business "
     "Unit and the new position number. Transfer is only for a move outside the business unit."),
    ("student-faculty-changes", ("quiz", 2, "o", 2), None, "Terminate Employment, then Assignment, for the assignment that isn't primary"),
    ("student-faculty-changes", ("quiz", 2, "why"), None,
     "An assignment ends through Terminate Employment: pick the assignment that isn't primary, then Assignment."),
    # ---------------------------------------------------------------- End vs terminate
    ("end-assignment-vs-terminate", ("intro", 0), "End Assignment stops one job.",
     "Ending one assignment stops one job (in Terminate Employment, choose Assignment)."),
    ("end-assignment-vs-terminate", ("steps", 2, "d"), None,
     "In Terminate Employment, select the assignment that is ending and choose Assignment. The work relationship and the other "
     "assignments keep going."),
    ("end-assignment-vs-terminate", ("steps", 9, "d"), None,
     "Open Terminate Employment and select the person. On When and why, choose what you're terminating: Assignment, for the "
     "assignment that isn't primary, to end one job; Work relationship to end them all. Enter the notification date and the "
     "termination date, revoke access After termination (standard), and leave payroll eligibility as defaulted."),
    ("end-assignment-vs-terminate", ("watch", 2), None,
     "An assignment ends through Terminate Employment: choose Assignment, for an assignment that isn't primary."),
    # ---------------------------------------------------------------- Costing essentials
    ("costing-fundamentals", ("intro", 1), None,
     "Every assignment needs costing: blank costing is an error, and there is no default. Changes to a job or funding may "
     "require a costing update, and salary already charged to the wrong source after payroll takes a retro cost transfer."),
    ("costing-fundamentals", ("use_when",), None, "You set up or review costing for a hire, transfer, or funding change."),
    ("costing-fundamentals", ("steps", 0, "d"), None,
     "Every assignment needs costing; it says where the job's pay is charged, and the Account field stays blank. Element "
     "costing is for one type of pay. It allocates that element to its own funding source and doesn't change the assignment "
     "costing."),
    ("costing-fundamentals", ("steps", 0, "sub"), None, [
        "Assignment (the person's job): required. All pay on the job is charged here, except elements costed on their own. "
        "Leave Account blank.",
        "Element (a type of pay, such as a lump sum): charged to the element's own costing string. This is how you charge a "
        "lump sum to a different funding source.",
        "Blank costing on an assignment is an error. There is no default."]),
    ("costing-fundamentals", ("steps", 4, "d"), None,
     "\"No data to display\" on the right means the assignment has no costing. That is an error: every assignment needs "
     "costing, so enter it. When there is costing, the lines on the right show the accounts and percentages charged."),
    ("costing-fundamentals", ("steps", 5, "d"), None,
     "Some schools use program and activity codes to separate costs within a COA. Ask your FUM. Segments don't default to "
     "zeros: when a segment isn't used, enter the zeros (000), and enter 0000 in the project fields when there's no project."),
    ("costing-fundamentals", ("steps", 6, "d"), "Then get the COA or POET string and enter it",
     "When costing to a POET, use the payroll clearing COA " + CLR + ". Then get the COA or POET string and enter it"),
    ("costing-fundamentals", ("steps", 9, "d"), None,
     "Element costing doesn't override assignment costing. It doesn't change where the assignment is charged; it allocates "
     "that one element, such as a bonus, to its own funding source. Every assignment needs costing; blank costing is an error."),
    ("costing-fundamentals", ("steps", 9, "sub", 0), None, "Assignment: required. Element: allocates that element only."),
    ("costing-fundamentals", ("steps", 13, "d"), None,
     "When salary has already been charged to the wrong funding source after payroll has run, start a retro cost transfer. "
     "It needs two things: the costing updated in Oracle, and the RCT form that moves the actual dollars."),
    ("costing-fundamentals", ("steps", 17, "d"), "The work unit default doesn't change, but the funding may.",
     "The work unit may stay the same, but the funding may change."),
    ("costing-fundamentals", ("watch", 6), None, "Every assignment needs costing. Blank costing is an error; there is no default."),
    ("costing-fundamentals", ("quiz", 0), None, dict(
        q="An assignment has no costing. What is it?", o=["Fine: a default applies", "An error: every assignment needs costing",
                                                          "Only a problem for grants"], a=1,
        why="Every assignment needs costing. There is no default, so blank costing is an error.")),
    ("costing-fundamentals", ("quiz", 1, "o", 0), None, "It uses a default"),
    ("costing-fundamentals", ("quiz", 1, "why"), None, "A wrong or incomplete string has no default. It goes to suspense."),
    ("costing-fundamentals", ("quiz", 4, "q"), None,
     "Salary was already charged to the wrong funding source, and payroll has run. What is needed?"),
    ("costing-fundamentals", ("quiz", 5), None, dict(
        q="A bonus element is costed to a grant. What happens to the assignment costing?",
        o=["The element costing replaces it", "Nothing: it still decides where the assignment is charged",
           "It is deleted"], a=1,
        why="Element costing allocates that element only. The assignment costing still decides where the assignment is "
            "charged.")),
    # ---------------------------------------------------------------- Enter costing for a person
    ("enter-edit-costing", ("use_when",), None,
     "A person or a payment needs costing entered, or existing costing needs to start differently, be fixed, stop, or be "
     "removed."),
    ("enter-edit-costing", ("steps", 6, "d"), None,
     "Each line is one costing string and a percentage; percentages must total 100%. For assignment costing, leave the Account "
     "field blank. Segments don't default to zeros, so enter zeros when a segment isn't used. Oracle does not validate COA or "
     "POET strings, so check every value against what your FUM gave you. Leave Allocation Type blank, always."),
    ("enter-edit-costing", ("steps", 6, "sub", 1), None,
     "COA string: Entity, Net Asset Class (for example, 05), Financial Unit, Account (blank for assignment costing), Program "
     "and Activity (000 if unused), VU_Function. Enter the zeros yourself: InterEntity (000), Future 2 (0), and 0000 in the "
     "POET fields when there's no project."),
    ("enter-edit-costing", ("steps", 6, "sub", 2), "Leav", "Leave Allocation Type blank. Leav"),
    ("ferdc", ("steps", 8, "d"), " There is no award for an off-cycle (01/01) FERDC.", ""),
    # ---------------------------------------------------------------- blank costing is an error, everywhere
    ("hcm-structure", ("steps", 11, "d"), "Left blank, it uses the work unit's default costing, so a wrong work unit means pay is charged to the wrong place.",
     "Every assignment needs costing: blank costing is an error, and there is no default."),
    ("rehire-eligibility", ("steps", 5, "d"), "Blank costing means the work unit default is used, which is not an error.",
     "Every assignment needs costing, so blank costing is an error."),
    ("hire-staff", ("steps", 6, "d"), "Blank costing uses the work unit default.", "Every assignment needs costing; blank costing is an error."),
    ("add-assignment", ("steps", 16, "t"), None, "Each assignment needs its own costing. Blank costing is an error, so add it."),
    ("add-assignment", ("steps", 16, "d"), None,
     "Each assignment needs its own costing. Blank costing is an error; there is no default. Get the costing string from your "
     "FUM, and add it (see Enter costing for a person)."),
    ("enter-edit-costing", ("watch", 2), None,
     "Salary already charged to the wrong funding source after payroll: submit a retro. It routes to Research Finance only when "
     "a grant is affected. A retro is also needed when salary moves between COAs or between non-sponsored projects."),
]

DROP_VERIFY = {
    "end-assignment-vs-terminate": ["Which termination version Vanderbilt uses and where End Assignment lives"],
    "student-faculty-changes": ["That End Assignment appears in the Vanderbilt Redwood Change Assignment When and why step."],
}
ADD_VERIFY = {
    "student-faculty-changes": ["where Terminate Employment shows the assignment to end, and the Assignment choice (drawn from "
                                "the reviewers' description)"],
    "costing-fundamentals": ["the open items on default costing, now that every assignment needs costing"],
}
DROP_WATCH = {
    "costing-fundamentals": ["Open item: explain how a department sets default costing",
                             "Open item: confirm whether default costing shows on the costing reports"],
}


def _get(o, path):
    for p in path[:-1]: o = o[p]
    return o, path[-1]


def apply(COURSES, VERIFY):
    by = {c["slug"]: c for c in COURSES}
    for slug, path, old, new in EDITS:
        c = by[slug]
        parent, k = _get(c, path)
        cur = parent[k]
        if old is None: parent[k] = new
        else:
            assert isinstance(cur, str) and old in cur, (slug, path, old, cur)
            parent[k] = cur.replace(old, new, 1)
        # the detailed walkthrough keeps its own copy of the steps: the same edit goes there when the text matches
        if path[0] == "steps" and isinstance(c.get("detailed"), dict) and c["detailed"].get("steps") is not c["steps"]:
            try: dp, dk = _get(c["detailed"], path); dcur = dp[dk]
            except (IndexError, KeyError, TypeError): continue
            if old is None and dcur == cur: dp[dk] = new
            elif old is not None and isinstance(dcur, str) and old in dcur: dp[dk] = dcur.replace(old, new, 1)
    for slug, prefixes in DROP_WATCH.items():
        w = by[slug]["watch"]; n = len(w)
        by[slug]["watch"] = [x for x in w if not any(x.startswith(p) for p in prefixes)]
        assert len(by[slug]["watch"]) == n - len(prefixes), (slug, "watch")
    for slug, prefixes in DROP_VERIFY.items():
        v = VERIFY[slug]; n = len(v)
        VERIFY[slug] = [x for x in v if not any(x.startswith(p) for p in prefixes)]
        assert len(VERIFY[slug]) == n - len(prefixes), (slug, "verify")
    for slug, items in ADD_VERIFY.items():
        VERIFY.setdefault(slug, []).extend(items)
