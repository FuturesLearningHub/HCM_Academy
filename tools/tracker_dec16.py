"""Content Validation Tracker V2 (Dec 16, 2026).

Source: "HCM Academy Content Validation Analysis V2 (Validation Tracker)". Most rows were already in the courses; this layer adds
what was still missing:
  - ABBR transactions: the general rule. Any employee in an active or leave status with no salary in place gets an ABBR, staff
    included, and why (Empyrean moves anyone with no salary to direct billing).
  - Offboarding: fully remote employees, and the note that there is no formal university offboarding process yet.
  - Reporting basics: the HCM Data Integrity Dashboard (an open item until its location and checks are confirmed).
  - HCM structure: the business unit org chart being built with VUIT (an open item).

Runs after faculty_dec16. Step counts never change, so job aid stills still match the videos. Every edit checks the old text first.
"""
from faculty_dec16 import _edit

CHANGED_ON = "Dec 16, 2026"

ABBR_RULE = ("The rule for any ABBR: whenever an employee is in an active or leave status and has no salary in place, enter an "
             "ABBR. It's most often faculty, but staff with no salary in Oracle need one too. It keeps salary-based benefits such "
             "as life insurance and disability, and sets what the person is charged for medical coverage and parking. Without "
             "it, Empyrean, the benefits administrator, moves anyone with no salary to direct billing.")
LEAVE_ABBR = ("An employee on leave with no salary in place needs an ABBR (Annual Base Benefit Rate) to keep salary-based "
              "benefits. Without one, Empyrean moves them to direct billing.")

REMOTE = ("Fully remote employee: plan the returns before the last day, such as how the laptop and other equipment come "
          "back (for example, a prepaid shipping label) and the OneCard. There is no formal university offboarding process "
          "yet, so follow your business unit's.")
OFF_OLD = ("Open item: confirm Vanderbilt's process and owners for equipment return, the exit survey, and final timecard "
           "approval for non-exempt employees.")
OFF_NEW = ("Open item: confirm Vanderbilt's process and owners for equipment return (including fully remote employees), the "
           "exit survey, and final timecard approval for non-exempt employees. A formal offboarding process is still to be "
           "set; VUIT owns the feed that removes access.")

DASH = ("Open item: add the HCM Data Integrity Dashboard: where HCMs open it, and what each of its checks means.")
ORG = "Open item: add the org chart of business units being built with VUIT."

NOTES = {
    "hire-faculty": "The ABBR step adds the general rule: any employee in an active or leave status with no salary gets an ABBR.",
    "early-faculty-hire": "The summer ABBR step adds the general rule for an ABBR, and why it matters for benefits billing.",
    "leave-workflows": "Adds that an employee on leave with no salary in place needs an ABBR.",
    "offboarding-requirements": "Adds fully remote employees, and that there is no formal university offboarding process yet.",
    "bi-intro-playbook": "Adds an open item for the HCM Data Integrity Dashboard.",
    "hcm-structure": "Adds an open item for the business unit org chart being built with VUIT.",
}


def _step(c, title_start):
    i = [k for k, s in enumerate(c["steps"]) if s["t"].startswith(title_start)]
    assert len(i) == 1, (c["slug"], title_start)
    return i[0] + 1


def apply(courses, verify=None):
    by = {c["slug"]: c for c in courses}

    c = by["hire-faculty"]
    _edit(c, [(_step(c, "Compensation: the ABBR"), "sub+", None, ABBR_RULE)], "hire-faculty")
    c = by["early-faculty-hire"]
    _edit(c, [(_step(c, "Summer eligibility"), "sub+", None, ABBR_RULE)], "early-faculty-hire")

    w = by["leave-workflows"]["watch"]
    assert LEAVE_ABBR not in w
    w.append(LEAVE_ABBR)

    c = by["offboarding-requirements"]
    _edit(c, [(_step(c, "Close out the rest"), "sub+", None, REMOTE)], "offboarding-requirements")
    w = c["watch"]
    w[w.index(OFF_OLD)] = OFF_NEW

    w = by["bi-intro-playbook"]["watch"]
    assert DASH not in w
    w.append(DASH)
    w = by["hcm-structure"]["watch"]
    assert ORG not in w
    w.append(ORG)

    if verify is not None:
        verify.setdefault("bi-intro-playbook", []).append("Where HCMs open the HCM Data Integrity Dashboard and what each check means")
        verify.setdefault("hcm-structure", []).append("The business unit org chart from VUIT")
        verify.setdefault("offboarding-requirements", []).append("Equipment and OneCard return for fully remote employees")
