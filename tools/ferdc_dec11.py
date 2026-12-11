# FERDC and Emeritus, published from the HCM process document "HCM Processing: Faculty Early Retirement (FERDC)" (Dec 11, 2026).
# Both were parked placeholders (courses_researched.PARKED_R). The document has no recording, so the explainer screens are rebuilt from
# Vanderbilt's Oracle screens seen in other HCM recordings and standard Oracle pages; the course page says so.
# Answers from the course owner on Dec 11, 2026: the HCM enters both, approval goes to the BU-E approver, then HRIS; no retirement
# incentive award for an off-cycle (01/01) FERDC; the Emeritus changes take effect the day after FERDC ends.
# apply(COURSES, VERIFY) runs before modules.apply in tools/course_content.py. Rules: no em or en dashes; no individual names.
import copy
from courses_researched import COURSES_R

CHANGED_ON = "Dec 11, 2026"
SOURCE = "HCM process document: HCM Processing: Faculty Early Retirement (FERDC), Dec 2026"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM. Names are fictional. These pages were rebuilt "
       "from the process document and standard Oracle, not recorded, so check labels against your screen.")
APPROVE = "Your business unit entity (BU-E) approver, then HRIS."
NOTES = {
    "ferdc": ("Published from the HCM process document: what FERDC is, the position update to job 9960 (Faculty FERDC Program, "
              "full-time), Regular Monthly payroll, costing at the assignment level (account segment blank) with the 12/31 retiree "
              "exception at the element level, and the Faculty Assisted Retirement award dated September 1 (none for off-cycle). "
              "Approval goes to your BU-E approver, then HRIS. New narrated explainer and a picture for every step."),
    "emeritus": ("Published from the HCM process document: move from FERDC to Professor Emeritus with a position update and Change "
                 "Assignment (Emeritus, Active - No Payroll, part-time, 0 hours), effective the day after FERDC ends, never as a "
                 "termination and rehire. Includes the May 2024 exception for a second ongoing assignment. Approval goes to your BU-E "
                 "approver, then HRIS. New narrated explainer and a picture for every step."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

TRACK = s("Track the approval in Created by Me.",
          "Open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where each one is in approval.")

FERDC_STEPS = [
    s("Confirm the faculty member is moving to FERDC.",
      "FERDC (Faculty Early Retirement) applies when a faculty member fully retires and keeps health insurance for a set period after "
      "their retirement date. That includes faculty who get the Early Retirement Incentive (a lump payout) and those fully retiring with "
      "benefit continuation."),
    s("Open the faculty member's position.",
      "On the Home page, go to Our Workforce. Under Quick Actions, select Show More, then Positions under Workforce Structures. Search "
      "for the position and open it.",
      ["Our Workforce > Show More > Workforce Structures > Positions"]),
    s("Edit > Update: set the date and the action reason.",
      "Select Edit, then Update. The effective date is 08/16 for the standard cycle, or 01/01 for an off-cycle FERDC. The action reason "
      "is Assignment Category.",
      ["Standard: 08/16", "Off-cycle: 01/01", "Action Reason: Assignment Category"]),
    s("Update the position to FERDC.",
      "Change the job, name, assignment category, and FTE, then add a comment and Submit.",
      ["Job: 9960 Faculty Early Retirement Participant", "Name: Fclty Early Rtment Defrd, Univ",
       "Assignment Category: Faculty FERDC Program", "FTE: Full-Time"]),
    s("Set the payroll relationship to Regular Monthly.",
      "Open the faculty member's payroll relationship and check that the assigned payroll is Regular Monthly. If it isn't, update it "
      "to Regular Monthly."),
    s("Set costing at the assignment level.",
      "In the faculty member's costing, cost 100% at the assignment level to 380.05.38100.(blank).300.000.000.VUI. Leave the Account "
      "segment blank."),
    s("12/31 retirees: also cost at the element level.",
      "For a faculty member who retires on 12/31, add element level costing too: element FAR Earnings Results, account 5110."),
    s("Wait for the position update to sync.",
      "Don't add the award until the position update is approved and has reached the assignment. Until then, the award option may "
      "not be available."),
    s("Award the retirement incentive: Faculty Assisted Retirement.",
      "In Individual Compensation, add Faculty Retirement, then Faculty Assisted Retirement. Date it September 1, so it pays on "
      "September 30. It pays through FAR Earnings Results. There is no award for an off-cycle (01/01) FERDC.",
      ["Plan: Faculty Retirement", "Option: Faculty Assisted Retirement", "Date: September 1 (paid September 30)",
       "Off-cycle (01/01): no award"]),
    s("Approval: your BU-E approver, then HRIS.",
      "Each change goes to your business unit entity (BU-E) approver, then HRIS."),
    TRACK,
    s("After approval, check the record in Employment Info.",
      "Open the faculty member's Employment Info and confirm the FERDC position, job 9960, and Faculty FERDC Program on the effective date."),
]

EM_STEPS = [
    s("Confirm FERDC is ending and the Emeritus appointment is approved.",
      "Follow this course when a faculty member's FERDC period ends and they hold an approved Emeritus appointment."),
    s("Second ongoing assignment? Use the exception.",
      "If the faculty member also has a second, ongoing assignment, don't follow the steps below. Terminate both assignments, then "
      "rehire them into the Other (ongoing) assignment only. (Updated May 2024.)",
      ["Terminate both assignments", "Rehire into the Other (ongoing) assignment"]),
    s("Open the FERDC position.",
      "Our Workforce > Show More > Positions. Search for the faculty member's FERDC position and open it."),
    s("Edit > Update: the day after FERDC ends, reason Assignment Category.",
      "Select Edit, then Update. The effective date is the day after the FERDC period ends. The action reason is Assignment Category."),
    s("Change the position from FERDC to Professor Emeritus, and Submit.",
      "Change the position to Professor Emeritus, add a comment, and Submit."),
    s("Change Assignment: Emeritus, Active - No Payroll, 0 hours.",
      "Open Change Assignment for the faculty member, with the same effective date. Set the assignment to Emeritus, Active - No "
      "Payroll, part-time, 0 hours. Then Submit.",
      ["Assignment Category: Emeritus", "Assignment Status: Active - No Payroll", "Part-time, Working Hours: 0"]),
    s("Never a termination and rehire.",
      "Don't move a faculty member to Emeritus by terminating and rehiring them, or by ending one assignment and adding another. Use "
      "the position update and Change Assignment. The only exception is a second ongoing assignment."),
    s("Approval: your BU-E approver, then HRIS.", "Each change goes to your business unit entity (BU-E) approver, then HRIS."),
    TRACK,
    s("After approval, check the record in Employment Info.",
      "Open Employment Info and confirm Professor Emeritus, Emeritus, and Active - No Payroll from the day after FERDC ends."),
]

FERDC = dict(
    title_pre="Faculty early", title_em="retirement (FERDC)", name="FERDC", time="8 min",
    intro=["FERDC (Faculty Early Retirement) is the status for a faculty member who fully retires and keeps health insurance for a set "
           "period after their retirement date.",
           "You set it up in four parts: the position, payroll, costing, and, for the standard cycle, the retirement incentive award."],
    use_when="A faculty member is fully retiring and keeping health insurance coverage for a set period, with or without the Early Retirement Incentive.",
    steps=FERDC_STEPS,
    watch=["Leave the Account segment blank in the assignment costing.",
           "Wait for the position update to sync before you add the Faculty Assisted Retirement award.",
           "There is no Faculty Assisted Retirement award for an off-cycle (01/01) FERDC.",
           "Open item: where the incentive amount comes from, and who sends it to the HCM."],
    quiz=[dict(q="What is the standard effective date for a FERDC position update?", o=["08/16", "09/01", "12/31"], a=0,
               why="08/16 is the standard date; 01/01 is off-cycle."),
          dict(q="Which action reason do you use on the FERDC position update?",
               o=["Retirement", "Assignment Category", "Reclassification"], a=1,
               why="The position update uses the Assignment Category reason."),
          dict(q="How do you enter the Account segment in the assignment costing?",
               o=["5110", "Leave it blank", "Copy it from the old position"], a=1,
               why="Leave Account blank at the assignment level. 5110 is only for the 12/31 retiree element costing."),
          dict(q="When do you add the Faculty Assisted Retirement award?",
               o=["Before the position update", "After the position update syncs, dated September 1", "On September 30"], a=1,
               why="Wait for the sync, then date the award September 1 so it pays September 30.")],
    video={"src": "video/ferdc.mp4", "poster": "video/ferdc.jpg", "title": "Setting up FERDC in Oracle HCM", "narrated": True, "kind": "sim"},
    aid="Setting up FERDC, step by step",
    verify=["the Oracle pages for payroll relationship, costing, and Individual Compensation, which were rebuilt from standard Oracle",
            "where the incentive amount comes from, and who sends it to the HCM",
            "what Section 3 / FAR Earnings Results means on the award, as the process document lists it"],
    before=dict(tx="Set up FERDC", docs=[("Approved retirement agreement", "Attach")], cutoff="monthly", submits="You",
                checks=["The faculty member is fully retiring and keeping health insurance for a set period.",
                        "Effective date: 08/16 (standard) or 01/01 (off-cycle)."],
                approves=APPROVE, then="Add the award only after the position update syncs."),
)
EMERITUS = dict(
    title_pre="FERDC to", title_em="Emeritus", name="Emeritus", time="6 min",
    intro=["When a faculty member's FERDC period ends and they hold an approved Emeritus appointment, you move their record to "
           "Professor Emeritus.",
           "It's a position update and a Change Assignment, effective the day after FERDC ends. It is never a termination and rehire."],
    use_when="A faculty member's FERDC period is ending and their Emeritus appointment is approved.",
    steps=EM_STEPS,
    watch=["Never process Emeritus as a termination and rehire, or as end and add.",
           "A second ongoing assignment is the one exception: terminate both, then rehire into the Other assignment.",
           "Both changes take effect the day after FERDC ends."],
    quiz=[dict(q="How do you move a faculty member from FERDC to Emeritus?",
               o=["Terminate, then rehire as Emeritus", "Position update, then Change Assignment", "End the assignment and add a new one"], a=1,
               why="Use a position update and Change Assignment, never a termination and rehire."),
          dict(q="What assignment status does an Emeritus faculty member get?",
               o=["Active - Payroll Eligible", "Active - No Payroll", "Inactive"], a=1,
               why="Emeritus is Active - No Payroll, part-time, 0 hours."),
          dict(q="FERDC is ending and the faculty member also has an ongoing second assignment. What do you do?",
               o=["Change Assignment as usual", "Terminate both, then rehire into the Other assignment", "Leave FERDC in place"], a=1,
               why="That is the May 2024 exception."),
          dict(q="What effective date do you use?", o=["The FERDC start date", "The day after FERDC ends", "September 1"], a=1,
               why="Both changes take effect the day after the FERDC period ends.")],
    video={"src": "video/emeritus.mp4", "poster": "video/emeritus.jpg", "title": "Moving from FERDC to Emeritus in Oracle HCM",
           "narrated": True, "kind": "sim"},
    aid="Moving from FERDC to Emeritus, step by step",
    verify=["the Professor Emeritus job and position name to select", "the Change Assignment action and reason at Vanderbilt",
            "the Oracle pages, which were rebuilt from standard Oracle"],
    before=dict(tx="Move from FERDC to Emeritus", docs=[("Approved Emeritus appointment", "Attach")], cutoff=None, submits="You",
                checks=["FERDC is ending and the Emeritus appointment is approved.",
                        "No second ongoing assignment (if there is one, use the exception)."],
                approves=APPROVE, then="Check Employment Info after approval."),
)

def apply(courses, verify):
    import governance as G
    have = {c["slug"] for c in courses}
    base = {c["slug"]: c for c in COURSES_R}
    for slug, d in (("ferdc", FERDC), ("emeritus", EMERITUS)):
        c = courses[[x["slug"] for x in courses].index(slug)] if slug in have else copy.deepcopy(base[slug])
        if slug not in have: courses.append(c)
        c.pop("pending", None)
        c.update({k: d[k] for k in ("title_pre", "title_em", "name", "time", "intro", "use_when", "steps", "watch", "quiz", "video")})
        c["sources"] = [SOURCE]
        c["detailed"] = {"title": d["aid"], "source": SIM,
                         "steps": [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(d["steps"], 1)]}
        b = G.BEFORE.setdefault(slug, {})
        b.update(d["before"])
        verify[slug] = d["verify"]
    return courses
