# Students and Faculty section audit (Dec 2, 2026).
# From HCM_Academy_Section_Audit (06 Students and Faculty): the reviewer columns came back blank, so these are the edits the sheet
# itself calls for. Each open point is asked once (course open items and the recorded-demo list overlapped). Plain names replace
# ORC. The student hiring course tracks approval in Created by Me like the other Oracle transactions and points to the merged
# Add Assignment course by its current name.
# apply(COURSES, VERIFY) runs last in tools/course_content.py. Rules: no em or en dashes; no individual names.

import consistency_nov24 as C

CHANGED_ON = "Dec 2, 2026"
NOTES = {}

def _step(c, start):
    for st in c["steps"]:
        if st["t"].startswith(start):
            return st
    raise KeyError(f'{c["slug"]}: no step starting "{start}"')

def _open_items(c, items):
    """Replace the course's open items with these, keeping its other watch points in order."""
    c["watch"] = [w for w in c["watch"] if not w.startswith("Open item")] + ["Open item: " + i for i in items]

def apply(courses, verify):
    by = {c["slug"]: c for c in courses}

    # Student hiring process and requirements
    c = by["student-hiring-process"]
    st = _step(c, "Add a Work Relationship for an N-only record")
    st["d"] = st["d"].replace("See the course Add a Work Relationship or add an Assignment? for the decision.",
                              "See the course Add Assignment, or add a work relationship? for the decision.")
    st = _step(c, "Track approvals and confirm the record before payroll cutoff.")
    st["t"] = "Track approval in Created by Me and confirm the record before payroll cutoff."
    st["d"] = (C.TRACK_ONLY + " After approval, open Employment Info and confirm the assignment, end date, and costing. "
               "Non-exempt students are paid from approved UKG time cards.")
    _open_items(c, [
        "who confirms student eligibility (enrollment, hour limits, and work authorization for international students). "
        "Confirm with your PCB consultant.",
        "whether student hires come through Oracle Recruiting requisitions, pending worker conversion, or a direct add in "
        "Our Workforce.",
        "the exact names of the three student setups as they appear in Oracle."])
    verify["student-hiring-process"] = []
    NOTES["student-hiring-process"] = ("From the Students and Faculty section audit: approval tracked in Created by Me like the other "
                                       "Oracle transactions; open items asked once; links to Add Assignment by its current name.")

    # Student Workers
    c = by["student-workers"]
    _open_items(c, [
        "Vanderbilt student hour limits and end-date rules (term end or academic year), and who confirms enrollment.",
        "who decides FLSA status for graduate teaching and research assistants, for example Compensation.",
        "that student pay elements cost to account 5130 by default."])
    verify["student-workers"] = ["Exact Quick Action names for adding a Work Relationship and adding an assignment in Our Workforce."]
    NOTES["student-workers"] = "From the Students and Faculty section audit: open items asked once, with FLSA status and costing added."

    # Add Assignment, or add a work relationship? (row 5 of the sheet, merged into this course Nov 18)
    c = by["add-assignment"]
    c["watch"] = [w.replace("and the exact Quick Action names.",
                            "the exact Quick Action names, and whether Add Assignment is enabled for HCMs.") for w in c["watch"]]
    verify["add-assignment"] = [v for v in verify.get("add-assignment", [])
                                if v != "Exact Quick Action names and whether Add Assignment is enabled for HCMs."]

    # Student and faculty assignment changes
    c = by["student-faculty-changes"]
    st = _step(c, "Use a transfer, not Change Assignment")
    st["d"] = st["d"].replace("From an ORC requisition,", "From an Oracle Recruiting requisition,")
    _open_items(c, ["Vanderbilt's term-change calendar and whether student assignments are ended or extended in bulk."])
    verify["student-faculty-changes"] = ["That End Assignment appears in the Vanderbilt Redwood Change Assignment When and why step."]
    NOTES["student-faculty-changes"] = "From the Students and Faculty section audit: open items asked once; Oracle Recruiting named in full."

    return courses
