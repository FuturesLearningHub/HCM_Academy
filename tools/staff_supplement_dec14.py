# Add a staff supplement, rebuilt from the HCM step guide and screen recording "Adding Staff Supplements in Oracle" (Dec 14, 2026).
# The guide walks the real flow: Our Workforce > Quick Actions > Individual Compensation, search the employee, check prior
# compensation, Add, Plan "Add Staff Supplement", Option (the reason), Start Date, Ongoing or an end date, Periodicity, Process
# Separately, Amount, Save, comments and attachments, Submit, then Business Officer, HRIS, and payroll. The recording is in a test
# environment; the explainer rebuilds its screens in the production look with fictional people. apply(COURSES, VERIFY) runs after
# feedback_dec03 and before videos_dec14 in tools/course_content.py. Rules: no em or en dashes; no individual names.
SLUG = "staff-supplement"
CHANGED_ON = "Dec 14, 2026"
SOURCE = "Adding Staff Supplements in Oracle, HCM guide and recording, Dec 2026"
NOTES = {
    SLUG: ("Rebuilt from the Adding Staff Supplements in Oracle guide and recording: the Quick Actions path, a check for prior "
           "compensation, Plan Add Staff Supplement with the reason as the Option, the start date as the day you enter it, "
           "Periodicity, when Process Separately is No (a non-discretionary bonus), and the approval route: Business Officer, then "
           "HRIS, then payroll."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Open Individual Compensation from Quick Actions.",
      "On the Oracle home page, go to Our Workforce. Under Quick Actions, select Individual Compensation. Supplements are recurring "
      "payments in addition to their base salary.",
      ["Our Workforce > Quick Actions > Individual Compensation"]),
    s("Search the employee and select them.",
      "Search by name, business title, work email, or person number, then select the employee in the results."),
    s("Check for previous compensation.",
      "On the Additional Compensation page, select Show prior compensation to see any compensation already on the record. If there "
      "is none, you won't see any information there."),
    s("Click Add, then choose Add Staff Supplement as the plan.",
      "Add opens the Additional compensation panel. Under Plan, select Add Staff Supplement.",
      ["Plan: Add Staff Supplement"]),
    s("Option: choose the reason for the supplement.",
      "Under Option, choose the one that best fits why the person is getting the supplement (see the table below). Ask your FUM "
      "(financial unit manager) which one they want.",
      ["Administrative Supplement", "Interim Appointment Supplement", "Temporary Supplement"]),
    s("Start date: the date you enter it.",
      "For the start date, put the date you are entering the supplement."),
    s("Leave Ongoing on, or turn it off and enter an end date.",
      "If the supplement is ongoing, leave Ongoing on. If it has an end date, turn Ongoing off and enter the end date.",
      ["No known end: leave Ongoing on, and put a reminder on your calendar to end it.",
       "Known end: turn Ongoing off and enter the End Date."]),
    s("Periodicity: Periodically.",
      "Select Periodically as the periodicity.",
      ["Periodicity: Periodically"]),
    s("Process Separately: Yes, unless it is a non-discretionary bonus.",
      "Select Yes. The only time you want it processed together is a non-discretionary bonus: then any overtime hours worked in "
      "that time frame are calculated at the new rate of pay that includes the additional compensation.",
      ["Process Separately: Yes", "Non-discretionary bonus: processed together, so overtime uses the new rate"]),
    s("Enter the amount.",
      "Enter the amount the person is going to get. It's an easy field to skip, so check it before you save."),
    s("Click Save and check the supplement in the list.",
      "After you save, the supplement shows on the Additional Compensation page: the plan, the option, the start date and end date "
      "(or Ongoing), the amount, and Processing Type Recurring."),
    s("Add comments and attachments, then Submit.",
      "In the comments and attachments section, add the documents that support why the person is getting the supplement, such as "
      "the interim pay letter. HRIS requires supporting documentation. Then click Submit."),
    s("Approval: Business Officer, then HRIS, then payroll.",
      "The supplement goes to the Business Officer for approval. Once approved, it goes to HRIS, who approve it. Then it is fed into "
      "payroll. Open Created by Me on the Oracle home screen to see where it is.",
      ["1. Business Officer", "2. HRIS", "3. Payroll"]),
    s("After approval, check the record in Employment Info.",
      "Return to Employment Info, open the employee's record, and confirm the supplement shows correctly on its effective date."),
]

COURSE = dict(
    intro=["A staff supplement pays someone extra for extra duties over a period, such as acting in a vacant leadership role at "
           "$2,000 a month until the backfill. It is recurring, so it keeps paying each payroll until its end date.",
           "You add it in Individual Compensation with the Add Staff Supplement plan. The Option says why the person is getting it. "
           "After you submit, it goes to the Business Officer, then HRIS, then payroll."],
    watch=["Process Separately is Yes. The only exception is a non-discretionary bonus, which is processed together.",
           "Ongoing supplements keep paying until someone ends them. Set a reminder.",
           "Attach the documents that support the supplement. Approval goes to the Business Officer, then HRIS, then payroll.",
           "Not for faculty, post-docs, students, or temps. Faculty have their own supplements."],
    quiz=[dict(q="Where do you choose Administrative, Interim Appointment, or Temporary Supplement?",
               o=["Plan", "Option", "Periodicity"], a=1,
               why="The plan is Add Staff Supplement. The Option is the reason for the supplement."),
          dict(q="When do you set Process Separately to No?",
               o=["Never", "For a non-discretionary bonus", "When the supplement is Ongoing"], a=1,
               why="A non-discretionary bonus is processed together, so overtime in that period is calculated at the new rate."),
          dict(q="You don't know when the extra duties end. What do you do with the end date?",
               o=["Guess a date", "Leave it Ongoing", "Leave the whole supplement off"], a=1,
               why="Leave it Ongoing, and set yourself a reminder to end it."),
          dict(q="Who approves a staff supplement after you submit it?",
               o=["Only payroll", "The Business Officer, then HRIS, then it goes to payroll", "The employee"], a=1,
               why="It goes to the Business Officer, then HRIS. Once approved, it is fed into payroll.")],
    verify=["the start date: the guide says the date you enter it; the earlier course said the first day of the target payroll month",
            "the comments and attachments section: the guide says there should be one, but the recorded test flow showed a single section",
            "whether any staff supplement option counts as a non-discretionary bonus (Process Separately No)",
            "whether the amount is per payroll or the total for the period",
            "whether Pay Value, State, County, City, and Full-Time Equivalent stay blank or at their defaults"],
    before=dict(checks=["The plan is Add Staff Supplement, and the Option is the reason your FUM asked for.",
                        "The start date is the date you enter it.",
                        "Periodicity is Periodically, and Process Separately is Yes (No only for a non-discretionary bonus).",
                        "The amount is filled in.",
                        "An end date is set, or Ongoing is on with a reminder to end it."],
                approves="The Business Officer, then HRIS.",
                then="It is fed into payroll and pays every payroll until it ends. Someone has to end an ongoing supplement."),
)

def apply(courses, verify):
    import governance as G
    c = courses[[x["slug"] for x in courses].index(SLUG)]
    c["steps"] = STEPS
    c.update({k: COURSE[k] for k in ("intro", "watch", "quiz")})
    c["time"] = "8 min"
    if c.get("table"):
        c["table"] = dict(c["table"], title="Which option (from the award compensation guide)",
                          head=["Option (code)"] + list(c["table"]["head"][1:]))
    c["sources"] = [SOURCE] + [x for x in c.get("sources", []) if x != SOURCE]
    G.BEFORE.setdefault(SLUG, {}).update(COURSE["before"])
    verify[SLUG] = COURSE["verify"]
    return courses
