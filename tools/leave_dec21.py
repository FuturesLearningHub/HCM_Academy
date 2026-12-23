"""Leave section, reviewer notes of Dec 21, 2026 (before the section goes to the Leave team for review).

- Leave status updates: STD is spelled out as short-term disability. "Two cases go differently" adds that Vanderbilt's
  parental leave is 8 weeks: after STD the mother uses her 8 weeks of parental leave. PTO is used only in the 2-week
  STD waiting period (Paid Leave - Payroll Eligible), she is Unpaid Leave - Payroll Eligible on STD, and back to
  Active - Payroll Eligible once she is back at work.
- Entering FMLA leave: the video no longer opens on a stray line about 480 hours (and a stray "Add a reason or
  attachment" line) from the narration recording; it opens on the course title. Video only.
- Managing non-exempt time off: a chart of UKG time reporting codes, from the Time Reporting Codes quick guide
  (updated 6/1/24), as a new step 5 and a table. TMLA is left out of
  the chart: the Leave team asked on Dec 17 that the academy not cover it (no_tmla_dec17).
The videos (tools/video/leave-status-updates.html, non-exempt-leave.html) were changed first; step titles follow their captions.
"""

CHANGED_ON = "Dec 21, 2026"

# From the Time Reporting Codes quick guide (updated 6/1/24): code, eligible employees, use, HR approval needed first.
CODES = [
    ("FMLA", "Staff / Temporary Worker", "Unpaid job- and benefit-protected leave: own serious health condition, birth and bonding, adoption or foster placement, or caring for a family member with a serious health condition", True),
    ("FMLA Military Caregiver", "Staff / Temporary Worker", "Unpaid job- and benefit-protected leave to care for a covered service member with a serious injury or illness", True),
    ("Holiday", "Staff", "The University is closed on a designated, paid holiday", False),
    ("Holiday Alternative", "Staff", "Worked on a University holiday, and taking an alternate day off", False),
    ("Bereavement", "Staff", "Loss of an eligible family member", False),
    ("Jury Duty", "Staff / Temporary Worker", "Subpoenaed, serving on a jury, or testifying as a witness", False),
    ("Legacy Sick", "Staff (hired before 7/1/2014, with a carried-over sick balance)", "Own illness, injury, or medical or dental appointment, or the direct care of an eligible family member", False),
    ("Military Leave", "Staff", "Called to service in the Armed Forces, Reserves, National Guard, or other uniformed services", True),
    ("Paid Administrative Leave", "Staff / Temporary Worker", "A general leave status a supervisor starts, such as during an internal review or investigation", False),
    ("Paid Time Off", "Staff", "Vacation, personal time, or illness (own, or caring for eligible family members)", False),
    ("Parental Leave", "Staff", "Care and well-being of a newborn or adopted child", True),
    ("Personal Leave / Non-Medical", "Staff", "Medical leave that does not qualify for FMLA, or personal leave (all accrued time off must be used first)", False),
    ("Unpaid Time Off", "Staff", "All accrued time off banks are used up", False),
    ("Bi-Weekly / On Call", "Bi-weekly staff", "On-call hours off the premises, required to be available if called in", False),
    ("FacilitiesUnion / Call Back (2 hours)", "Union staff", "An on-call facilities employee is called in", False),
    ("FacilitiesUnion / Call Back (3 hours)", "Union staff", "A facilities employee who is not on call is called in", False),
    ("FacilitiesUnion / On Call", "FacilitiesUnion staff", "On-call hours off the premises, required to be available if called in", False),
    ("VUPD / On Call", "VUPD staff", "On-call hours off the premises, required to be available if called in", False),
    ("VUPD / Special Events", "VUPD staff", "Working special events outside scheduled shift hours", False),
    ("2nd Shift", "Staff, FacilitiesUnion staff, VUPD staff", "Hours on evening, night, or weekend shifts", False),
    ("3rd Shift", "Staff, FacilitiesUnion staff, VUPD staff, student workers", "Hours on evening, night, or weekend shifts", False),
]

CODE_STEP = dict(
    t="Pick the time reporting code that matches the leave. FMLA, Military, and Parental Leave need HR approval first.",
    d="Use the time reporting code that matches the leave (see the chart below, from the Time Reporting Codes quick guide). "
      "FMLA, FMLA Military Caregiver, Military Leave, and Parental Leave need HR approval before they are used. "
      "Not every code is available for general use.")

STD_INTRO = ("When the Leave team approves a leave, you change the employee's leave status in Oracle with Change Assignment: when the leave "
             "starts, when the short-term disability (STD) waiting period ends, and again when they come back.")

CHILDBIRTH = [
    "Caring for a family member: no STD, only FMLA. The employee uses their PTO, then switches to Unpaid Leave - Payroll Eligible.",
    "Childbirth: the mother uses STD. PTO is used only during the 2-week STD waiting period, when her status is Paid Leave - Payroll Eligible. "
    "While she is on STD, it is Unpaid Leave - Payroll Eligible.",
    "Vanderbilt's parental leave is 8 weeks: after her STD, she uses her 8 weeks of parental leave.",
    "Once she is back at work, change her assignment back to Active - Payroll Eligible.",
]

NOTES = {
    "leave-status-updates": "Reviewer notes: STD is spelled out as short-term disability. The childbirth case now covers Vanderbilt's "
                            "8 weeks of parental leave after STD, PTO only in the STD waiting period, and the return to Active - Payroll Eligible.",
    "fmla-tmla-transactions": "Reviewer notes: the video now opens on the course title. A stray line about 480 hours, from the narration "
                              "recording, no longer plays before it.",
    "non-exempt-leave": "Reviewer notes: a chart of UKG time reporting codes, from the Time Reporting Codes quick guide (6/1/24), "
                        "as a new step 5 and a table. 10 steps.",
}


def _detailed(c):
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=x["t"], d=x["d"], img=f"step-{k:02d}.jpg", **({"sub": list(x["sub"])} if x.get("sub") else {}))
                      for k, x in enumerate(c["steps"], 1)]


def apply(COURSES, VERIFY):
    by = {c["slug"]: c for c in COURSES}

    c = by["leave-status-updates"]
    assert "STD waiting period" in c["intro"][0], c["intro"][0]
    c["intro"] = [STD_INTRO] + c["intro"][1:]
    s = c["steps"]
    assert len(s) == 13 and s[12]["d"] == "Two cases go differently.", s[12]
    s[12] = dict(s[12], sub=list(CHILDBIRTH))
    _detailed(c)

    c = by["non-exempt-leave"]
    s = c["steps"]
    assert len(s) == 9 and "pay code" in s[3]["t"], s[3]["t"]
    c["steps"] = [dict(x) for x in s[:4]] + [dict(CODE_STEP)] + [dict(x) for x in s[4:]]
    c["table"] = dict(title="UKG time reporting codes (Time Reporting Codes quick guide, updated 6/1/24)",
                      head=["Code", "Eligible employees", "Use it for", "HR approval first"],
                      rows=[[n, e, u, "Yes" if h else ""] for n, e, u, h in CODES])
    c["sources"] = list(c.get("sources") or []) + ["Vanderbilt Time Reporting Codes quick guide (updated 6/1/24)"]
    _detailed(c)
