"""Create a position: reviewer edits, and the steps mirror the re-rendered video (Dec 16, 2026).

- Step 11 (Hours) is restructured into bullets, and Regular or Temporary moves here from step 13: on the New Position page it
  sits with Full Time or Part Time, and the Term/Flex field only offers Term, Flex, or NA.
- Step 14: the pre-search memo rule no longer says "for a staff position"; VTS staff (temporary employees) need no memo.
- Watch-outs: "Inactivate and reactivate" moves into step 1; the repeated watch-outs are removed; the VU Compensation request
  points to Get the compensation memo.
- Step titles are the captions on screen, and the examples are the ones the video shows.

Runs after tracker_dec16. Step counts never change. Every edit checks the old text first.
"""
from faculty_dec16 import _edit

CHANGED_ON = "Dec 16, 2026"

NOTES = {
    "create-position": ("Hours (step 11) is now in bullets, and Regular or Temporary moved there from step 13, where Term/Flex "
                        "only offers Term, Flex, or NA. The memo rule no longer says \"for a staff position\", and VTS staff "
                        "need no pre-search memo. Inactivate and reactivate moved into step 1; repeated watch-outs were "
                        "removed. Step titles and examples match the video."),
}

INACT = ("Inactivate a position you are not recruiting for, and reactivate it when you need it again, so vacant-position "
         "rosters stay accurate. Before you reuse a position, bring it up to current guidelines.")
VTS = "VTS staff (Vanderbilt Temporary Services, temporary employees) don't need a pre-search memo."

STEPS = [
    (2, "t", "Open Positions.",
     "Open Positions: Our Workforce, Show More, then Positions under Workforce Structures. Filter Status: Active."),
    (3, "t", "Click Add Position.",
     "Click Add Position. The New Position page opens: one long form, starting with Basic details."),
    (4, "t", "Effective date: today, not the start date.",
     "Effective date: today, not the start date. Faculty: about a month before the start date."),
    (6, "t", "Business unit and name.", "Business unit and name. Oracle fills in Code: the position number."),
    (6, "d", "Type your business unit slowly and select it",
     "Type your business unit slowly and select it (for example, College of Arts and Science). Name is what you call the "
     "position (for example, Program Coordinator). You don't enter a code: Oracle fills in Code, the position number you use "
     "on the requisition or the hire. Note it so you can find the position later."),
    (7, "d", "Oracle calls it work unit.",
     "Oracle calls it work unit. At Vanderbilt you may hear it called the department. Select it from the list (for example, "
     "12510 - Biological Sciences)."),
    (8, "t", "Job: enter the job code from the pre-search memo.",
     "Job: type the job code from the pre-search memo and select it. Leave Manager blank."),
    (8, "d", "Type the job code from the memo in the Job name field",
     "Type the job code from the memo in the Job field to find it, and select it from the list; Job Code fills in (for "
     "example, Program Coordinator, 104221). The job name becomes the employee's business title and ties the position to "
     "Vanderbilt's job architecture. Leave Manager blank: managers change, and the manager belongs on the assignment."),
    (9, "t", "Location: where the incumbent would sit on site.",
     "Location: the AIM location, the building and floor where the incumbent would sit."),
    (10, "t", "Assignment category: the one on the memo.",
     "Assignment category: the one on the memo. Faculty positions: Faculty."),
    (11, "t", "Hours: keep Standard working hours at 40",
     "Standard working hours: always 40. Working hours: the actual hours. 20 of 40 is FTE 0.5."),
    (11, "d", "FTE is calculated from standard working hours of 40",
     "Oracle calculates FTE: Working hours ÷ Standard working hours. Set these fields:"),
    (12, "t", "Headcount and type.",
     "Hiring Status: Approved. Head Count 1 is Single incumbent. Faculty: always Single incumbent."),
    (13, "t", "Overlap allowed: Yes.",
     "Overlap Allowed: Yes. Leave Start Time and End Time blank. Term/Flex: Term, Flex, or NA. Faculty use NA."),
    (13, "d", "Overlap lets you recruit",
     "Overlap lets you recruit and hire into the position while the current incumbent is still on payroll. Leave Start Time "
     "and End Time blank: entering them has stopped hires from processing. Term/Flex is required, and it offers three "
     "choices:"),
    (14, "t", "Attach the documents, add comments, and click Submit.",
     "Attach the pre-search memo, add comments, and click Submit. Faculty: the signed appointment letter."),
    (14, "d", "For a staff position, central HR approves only with the pre-search memo attached.",
     "Central HR approves only with the pre-search memo attached. The position description isn't required, but attach it so "
     "your departmental approvers have it handy. Attachments stay on the position, so you keep its history. Approval goes to "
     "your business unit entity (BU-E) approver, then to central HR (HRIS)."),
    (15, "t", "Track the approval in Created by Me.", "Track the approval in Created by Me on the Oracle home screen."),
    (16, "t", "After approval, check the position.",
     "After approval, open the position and confirm it is active with the details you entered."),
]
HOURS_SUB = [
    "Standard Working Hours: always 40. Typing 20 here makes FTE 20 ÷ 20 = 1 by mistake: the most common position error.",
    "Working Hours: the actual weekly hours. A 20-hour position is 20 ÷ 40 = FTE 0.5.",
    "Full Time or Part Time: 30 to 40 hours is Full time; under 30, Part time.",
    "Regular or Temporary: Temporary means less than six months.",
    "Frequency: leave both at Weekly.",
]
TERM_SUB = [
    "Term: a fixed role of up to 12 months. Temporary doesn't automatically mean Term.",
    "Flex: per diem work.",
    "NA: neither. Faculty positions use NA.",
]
LOC_SUB_OLD = "Pick the building and floor (for example, Calhoun Hall 4th Floor)"
LOC_SUB_NEW = ("Pick the building and floor (for example, Stevenson Center 5th Floor); Location Code fills in. For a satellite "
               "office, such as New York, select that location.")

W_DROP = ["Inactivate a position you are not recruiting for", "Staff jobs mapped to the job architecture use six-digit codes",
          "Standard working hours are always 40.", "Use the position's primary office location",
          "A later update to the position does not sync", "When in doubt about a code, category, or location",
          "Faculty positions: Assignment Category Faculty"]
W_COMP_OLD = "Request new positions through VU Compensation, not your engagement consultant"
W_COMP_NEW = ("Request new positions through VU Compensation, not your engagement consultant. The forms and steps are in Get "
              "the compensation memo.")
W_FIELDS_OLD = "Attachments (the memo for a staff position)"
W_FIELDS_NEW = "Attachments (the pre-search memo; VTS staff need none)"

V_DROP = ["the Workforce Structures > Positions path", "the Workforce Structures route to Positions (the recording starts on the Positions page)"]


def _titles_from_captions(courses):
    """Early faculty hire and Hire a faculty member: each step title is the caption the video shows for that step."""
    import os, re
    by = {x["slug"]: x for x in courses}
    here = os.path.dirname(os.path.abspath(__file__))
    for slug in ("early-faculty-hire", "hire-faculty"):
        h = open(os.path.join(here, "video", slug + ".html"), encoding="utf-8").read()
        caps = {int(n): t.replace("\\'", "'") for n, t in re.findall(r"capS\((\d+),\s*'((?:[^'\\]|\\.)*)'", h)}
        st = by[slug]["steps"]
        assert sorted(caps) == list(range(1, len(st) + 1)), (slug, sorted(caps))
        _edit(by[slug], [(i, "t", st[i - 1]["t"], caps[i]) for i in caps if st[i - 1]["t"] != caps[i]], slug)


def apply(courses, verify=None):
    _titles_from_captions(courses)
    c = {x["slug"]: x for x in courses}["create-position"]
    st = c["steps"]
    assert len(st) == 16, len(st)
    _edit(c, STEPS, "create-position")
    st[0]["sub"] = list(st[0].get("sub") or []) + [INACT]
    st[10]["sub"] = list(HOURS_SUB)
    old = st[12]["sub"]
    assert old[0].startswith("Regular or Temporary is its own field") and old[-1] == "Faculty positions: Term/Flex is NA.", old
    st[12]["sub"] = list(TERM_SUB)
    st[13]["sub"] = list(st[13].get("sub") or []) + [VTS]
    s9 = st[8]["sub"]
    k = [i for i, x in enumerate(s9) if x.startswith(LOC_SUB_OLD)]
    assert len(k) == 1, s9
    s9[k[0]] = LOC_SUB_NEW
    _edit(c, [], "create-position")   # re-sync the detailed job aid rows (titles, text, and bullets)

    w = c["watch"]
    for p in W_DROP:
        k = [i for i, x in enumerate(w) if x.startswith(p)]
        assert len(k) == 1, p
        del w[k[0]]
    k = [i for i, x in enumerate(w) if x.startswith(W_COMP_OLD)]
    assert len(k) == 1
    w[k[0]] = W_COMP_NEW
    k = [i for i, x in enumerate(w) if W_FIELDS_OLD in x]
    assert len(k) == 1
    w[k[0]] = w[k[0]].replace(W_FIELDS_OLD, W_FIELDS_NEW)

    import governance as G
    d = G.BEFORE["create-position"]["docs"]
    assert d[0] == ("Pre-search memo from Compensation", "Required"), d
    d[0] = ("Pre-search memo from Compensation (VTS staff: not needed)", "Required")

    if verify is not None:
        v = verify.get("create-position") or []
        for x in V_DROP:
            if x in v:
                v.remove(x)
