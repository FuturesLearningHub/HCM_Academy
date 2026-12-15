# Fixes from the Dec 15, 2026 audit (group 4) of course text vs job aid vs narrated video, for the Separations, Leave,
# Costing, Records, and Reporting courses. The course text is the source of truth, except where the video was right or an
# audit decision says otherwise: Recommended for Rehire follows the involuntary termination guide (No only when the people
# advisor says so), transactions are tracked in Created by Me while the bell is where approvers' tasks arrive, and the End
# Assignment entry point is still to be confirmed with HRIS. apply(COURSES, VERIFY) edits the course dicts in place and keeps
# the detailed job aid in step with the steps. Rules: no em or en dashes; no individual names.

CHANGED_ON = "Dec 15, 2026"

NOTES = {
    "reduction-in-force": ("Step 1 now opens Terminate Employment from Show More, as the video does; the 60-day example ends "
                           "Dec 19, and the action reads Involuntary Termination with the reason Reduction in Force."),
    "end-assignment-vs-terminate": ("Step 6 now notes who owns each assignment, step 9 names the Change Assignment quick "
                                    "action, step 10 says to confirm the End Assignment entry point with HRIS, and the "
                                    "duplicate watch-out was replaced by making the kept job primary."),
    "offboarding-requirements": ("Misconduct now starts with documentation from the people advisor and hiring manager, "
                                 "Recommended for Rehire follows the involuntary termination rule, and step 9 no longer "
                                 "points to internal notes."),
    "leave-workflows": ("Steps 4 and 6 now track requests in Created by Me instead of the bell, and the overlap rule from "
                        "the video is a watch-out."),
    "fmla-tmla-transactions": ("Step 2 gives the Our Workforce > Apps > Absences path, step 6 tracks the absence in Created "
                               "by Me, and the no medical information rule from the video is a watch-out."),
    "exempt-time-off": "The introduction calls Add Absence, Existing Absences, and Absence Balance absence actions in the Absences app.",
    "costing-fundamentals": "Step 23 names the report the same way as step 15: HCM Cost Allocation Verification Plan.",
    "enter-edit-costing": ("The element account codes moved to step 5, where the video shows them, and step 9 names the HCM "
                           "Cost Allocation Verification Plan report."),
    "bi-intro-playbook": ("Step 4 gives the path to the Departmental Playbook, and step 6 no longer repeats steps 1 and 3."),
    "involuntary-termination": ("The video's closing card now covers documentation first and final pay by state."),
    "add-document-record": ("The video's closing card now uses the course watch-out on medical and protected health "
                            "information."),
    "reporting-201": "The video's agent step now shows how often it runs, when it starts and ends, and the condition.",
}

# slug: [(old, new)] applied to every string in intro, steps, watch, and quiz; each must hit
EDITS = {
    "reduction-in-force": [
        ("Our Workforce > Quick Actions > Terminate Employment and select the employee, or search the employee's name on the "
         "Oracle Home page and choose Terminate Employment.",
         "On the Oracle home page, go to Our Workforce. Under Quick Actions, select Show More, then Terminate Employment under "
         "Employment, and select the employee."),
        ("(for example, notified Oct 20, last day Dec 20)", "(for example, notified Oct 20, last day Dec 19)"),
        ("Dec 20, the end of the 60-day notice", "Dec 19, the end of the 60-day notice"),
        ("Action: Involuntary termination. Reason: Reduction in force.",
         "Action: Involuntary Termination. Reason: Reduction in Force."),
    ],
    "end-assignment-vs-terminate": [
        ("List every active assignment and find the primary one.", "Note who owns each assignment."),
        ("In Our Workforce > Employment Info, search the person and note each assignment, its business unit, manager, and "
         "which is primary.",
         "In Employment Info, note each assignment's business unit and manager, so you know which HCM owns each job."),
        ("Make the job they keep the primary assignment, effective on or before the end date.",
         "Use Our Workforce > Quick Actions > Change Assignment on the job they keep and set Primary Assignment to Yes, "
         "effective on or before the end date."),
        ("For a termination, enter the notification date",
         "For End Assignment, confirm with HRIS which entry point to use. For a termination, enter the notification date"),
    ],
    "offboarding-requirements": [
        ("For misconduct, talk to your PCB consultant and leadership before you act.",
         "For misconduct, get documentation from the people advisor and the hiring manager before you act."),
        ("Set eligible for rehire (No or Not specified for misconduct, per your PCB consultant).",
         "Set Recommended for Rehire: No only when the people advisor says the person is not recommended; otherwise Yes. "
         "Not Specified is the default."),
        ("Collect equipment and follow up on any exit survey, per the open items below.",
         "Collect equipment and follow up on any exit survey, so nothing is left open after the last day."),
        ("Talk to your PCB consultant and leadership", "Get documentation from the people advisor and the hiring manager"),
        ("Misconduct cases start with your PCB consultant and leadership before any action.",
         "Misconduct cases start with documentation from the people advisor and the hiring manager."),
    ],
    "leave-workflows": [
        ("Open the bell to see requests you submitted and their current approver.",
         "It lists the requests you submitted and their current approver. The bell is where approvers' tasks and FYIs arrive."),
        ("track it again with the bell", "track it again in Created by Me"),
    ],
    "fmla-tmla-transactions": [
        ("Use the Add Absence quick action.", "Go to Our Workforce > Apps > Absences and select Add Absence."),
        ("Watch the bell until it is approved.", "Track it in Created by Me until it is approved."),
    ],
    "exempt-time-off": [
        ("Oracle gives you three quick actions for this: Add Absence, Existing Absences, and Absence Balance.",
         "Oracle gives you three absence actions for this, in the Our Workforce Absences app: Add Absence, Existing Absences, "
         "and Absence Balance."),
    ],
    "costing-fundamentals": [
        ("Run the Cost Allocation Verification Report; it flags", "Run the HCM Cost Allocation Verification Plan report; it flags"),
    ],
    "enter-edit-costing": [
        ("Pick the Element Name ending in Earnings Results (for example, BON Earnings Results).",
         "Pick the Element Name ending in Earnings Results (for example, BON Earnings Results). For an element, enter the "
         "Account: 5110 faculty, 5120 staff, 5130 student."),
        ("Run the Cost Allocation Verification report.", "Run the HCM Cost Allocation Verification Plan report."),
    ],
    "bi-intro-playbook": [
        ("The Playbook includes HCM Assignment Cost Allocation Plan",
         "On the Oracle home page, go to Reporting > Departmental Playbook. The Playbook includes HCM Assignment Cost "
         "Allocation Plan"),
        ("Open Reports and Analytics and find the report.", "Open the report you need."),
        ("Go to Navigator > Tools > Reports and Analytics. Search by name or browse Shared Folders, then click the report "
         "name to open it.",
         "Use Search, Recent Items, or the Departmental Playbook, and click the report name. Most reports open with their "
         "prompts first."),
    ],
}

# Watch-outs: (slug, remove, add)
WATCH = [
    ("end-assignment-vs-terminate",
     "Terminate Employment on a person who keeps another job stops pay for that job too.",
     "Make the job they keep primary before you end the old one."),
    ("leave-workflows", None, "Don't leave a withdrawn and a new absence overlapping."),
    ("fmla-tmla-transactions", None, "Never upload medical or protected health information to Oracle."),
]

# enter-edit-costing step 7: the Account bullet moved to step 5
DROP_SUB = {"enter-edit-costing": ("Enter each costing line.", "Account: for an element, enter it: 5110 faculty, 5120 staff, 5130 student.")}


def _sub(x, old, new, hits):
    if isinstance(x, str):
        if old in x:
            hits.append(1)
            return x.replace(old, new)
        return x
    if isinstance(x, list):
        return [_sub(v, old, new, hits) for v in x]
    if isinstance(x, dict):
        return {k: _sub(v, old, new, hits) for k, v in x.items()}
    return x


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    for slug, pairs in EDITS.items():
        c = by[slug]
        for old, new in pairs:
            hits = []
            for key in ("intro", "steps", "watch", "quiz"):
                if key in c:
                    c[key] = _sub(c[key], old, new, hits)
            assert hits, f"{slug}: text to fix not found: {old}"
    for slug, old, new in WATCH:
        w = by[slug]["watch"]
        if old:
            assert old in w, f"{slug}: watch-out not found: {old}"
            w.remove(old)
        if new not in w:
            w.append(new)
    for slug, (title, bullet) in DROP_SUB.items():
        st = [s for s in by[slug]["steps"] if s["t"].startswith(title)]
        assert st and bullet in st[0].get("sub", []), f"{slug}: sub bullet not found"
        st[0]["sub"] = [b for b in st[0]["sub"] if b != bullet]
    for slug in EDITS:
        c = by[slug]
        if c.get("detailed"):
            c["detailed"]["steps"] = [{"t": x["t"], "d": x.get("d", ""), "img": f"step-{i:02d}.jpg"}
                                      for i, x in enumerate(c["steps"], 1)]
    return courses
