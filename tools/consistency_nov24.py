# Submit, track, and verify: one set of instructions across courses (Nov 24, 2026).
# From the assignment change review notes (Nov 23): "If this process applies to other transactions, use the same
# instructions throughout the training" and "If post-approval verification is expected, include it consistently
# across all applicable transactions." The wording matches audit_nov23 (Change Assignment, Add Assignment).
# Applies to Oracle HCM transactions that go through approval. Not changed: costing and document records (no approval
# workflow), requisitions (approval email from Recruiting), and absences (routed to the line manager; see the Leave
# courses), plus Quick Actions, which teaches the notifications bell itself.
# apply(COURSES) runs last in tools/course_content.py. Rules: no em or en dashes; no individual names.

import re
import audit_nov23

CHANGED_ON = "Nov 24, 2026"
NOTES = {}   # slug: what changed, shown in the course record and on the What changed page

TRACK_T = "Track the approval in Created by Me."
TRACK_D = audit_nov23.TRACK_D
TRACK_ONLY = ("Open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where "
              "each one is in approval.")   # the step that follows a Submit step, so it doesn't say Submit again
TRACK_LINE = ("Then open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where "
              "each one is in approval.")
VERIFY_T = "After approval, check the record in Employment Info."
VERIFY_D = ("Return to Employment Info, open the employee's record, and confirm the change shows correctly on its "
            "effective date.")

NOTE_BOTH = "Same submit, track, and verify steps as the other Oracle transactions: track approval in Created by Me, then check the record in Employment Info after approval."
NOTE_TRACK = "Same tracking step as the other Oracle transactions: track approval in Created by Me."
NOTE_VERIFY = "Same verify step as the other Oracle transactions: after approval, check the record in Employment Info."

def s(t, d=""):
    return {"t": t, "d": d}

def _find(c, start):
    for i, st in enumerate(c["steps"]):
        if st["t"].startswith(start):
            return i
    raise KeyError(f'{c["slug"]}: no step starting "{start}"')

def _insert_after(c, start, *steps):
    i = _find(c, start)
    c["steps"][i + 1:i + 1] = list(steps)

# Courses whose submit step gets the track step and the verify step right after it.
BOTH = {
    "convert-pending-worker": "Review compensation, attach the offer letter, and click Submit.",
    "transfer-without-requisition": "Update the assignment fields, then Submit.",
    "change-salary": "Add comments and attachments, then click Submit.",
    "net-one-time-stipend": "Click Continue, add comments and documentation, then Submit.",
    "sign-on-bonus": "Click Continue, add comments and attachments, then Submit.",
    "staff-supplement": "Click Continue for comments or attachments, then Submit.",
    "voluntary-termination": "Click Submit.",
    "reduction-in-force": "Click Submit.",
    "involuntary-termination": "Click Submit.",
}

BELL = re.compile(r"\s*(Then select Submit and track approval|Track (it|approval)) from the notifications bell\.")

def _drop_bell(c):
    """The submit step's own 'track it from the notifications bell' line, now that the track step follows it."""
    for st in c["steps"]:
        st["d"] = BELL.sub(lambda m: " Then select Submit." if m.group(1).startswith("Then") else "", st["d"]).strip()

def apply(courses):
    by = {c["slug"]: c for c in courses}

    for slug, start in BOTH.items():
        _drop_bell(by[slug])
        _insert_after(by[slug], start, s(TRACK_T, TRACK_ONLY), s(VERIFY_T, VERIFY_D))
        NOTES[slug] = NOTE_BOTH

    # Positions: track the same way; the check after approval is on the position, not a person.
    _insert_after(by["create-position"], "Attach the documents, add comments, and click Submit.",
                  s(TRACK_T, TRACK_ONLY),
                  s("After approval, check the position.",
                    "Open the position and confirm it is active with the details you entered before you use it on a "
                    "requisition."))
    NOTES["create-position"] = ("Same submit and track steps as the other Oracle transactions: track approval in Created by "
                                "Me, then check the position after approval.")
    _insert_after(by["update-position"], "Attach the reclass memo, add comments, and click Submit.", s(TRACK_T, TRACK_ONLY))
    NOTES["update-position"] = NOTE_TRACK

    # Change Assignment already tracks in Created by Me; add the verify step.
    _insert_after(by["change-assignment"], "Review, submit, and track approval.", s(VERIFY_T, VERIFY_D))
    NOTES["change-assignment"] = NOTE_VERIFY

    # Change Working Hours: the hours-only path gets the tracking line; both paths end with the verify step.
    cwh = by["change-working-hours"]
    st = cwh["steps"][_find(cwh, "Working hours only: enter the effective date")]
    st["d"] = st["d"] + " Submit. " + TRACK_LINE
    cwh["steps"].append(s("Either scenario: after approval, check the record in Employment Info.", VERIFY_D))
    NOTES["change-working-hours"] = NOTE_BOTH

    # Courses that tracked with the notifications bell: same wording as the rest.
    pr = by["promote"]["steps"][_find(by["promote"], "Review, submit, and track approval.")]
    pr["d"] = TRACK_D + " After approval, check the assignment and salary in Employment Info on the effective date."
    NOTES["promote"] = NOTE_TRACK

    dr = by["direct-reports"]["steps"][_find(by["direct-reports"], "Review, submit, and confirm.")]
    dr["d"] = (TRACK_D + " After approval, open a few of the moved employees in Employment Info and check their manager "
               "on the effective date.")
    for st in by["direct-reports"].get("detailed", {}).get("steps", []):   # the screenshot job aid says the same
        st["d"] = st["d"].replace("Follow the request with the notifications bell.",
                                  "Open Created by Me on the Oracle home screen to see where it is in approval.")
    NOTES["direct-reports"] = NOTE_TRACK

    sw = by["student-workers"]["steps"][_find(by["student-workers"], "Submit, track approval with the notifications bell")]
    sw["t"] = "Submit, track approval in Created by Me, then confirm costing and UKG."
    sw["d"] = TRACK_LINE + " " + sw["d"]
    NOTES["student-workers"] = NOTE_TRACK

    sf = by["student-faculty-changes"]["steps"][_find(by["student-faculty-changes"], "Submit before payroll cutoff")]
    sf["t"] = "Submit before payroll cutoff and track approval in Created by Me."
    sf["d"] = TRACK_LINE + " " + sf["d"] + " " + VERIFY_D
    NOTES["student-faculty-changes"] = NOTE_BOTH

    return courses
