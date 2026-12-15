# Involuntary termination, rebuilt from the HCM guide and screen recording "Processing Involuntary Terminations Using Oracle"
# (Dec 15, 2026). The guide walks the real flow: get documentation from the people advisor and the hiring manager first, then
# Our Workforce > Quick Actions > Show More > Employment > Terminate Employment, search the employee and click the name, When and
# why (notification date, termination date, Termination Action changed from Resignation to Involuntary Termination, Termination
# Reason), Work relationship termination info (Last Working Day, Revoke User Access Immediately, Recommended for Rehire),
# Seniority dates, comments and attachments, Submit, then the manager and the other approvals. The recording is in a test
# environment; the explainer rebuilds its screens in the production look with fictional people. The state final pay table and
# watch-out from term_laws_dec14 stay on the course. apply(COURSES, VERIFY) runs after staff_supplement_dec14 and before
# term_laws_dec14 and videos_dec14 in tools/course_content.py (it also refreshes the job aid steps if videos_dec14 already ran).
# Rules: no em or en dashes; no individual names.
import term_laws_dec14 as TL

SLUG = "involuntary-termination"
CHANGED_ON = "Dec 15, 2026"
SOURCE = "Processing Involuntary Terminations Using Oracle, HCM guide and recording, Dec 2026"
NOTES = {
    SLUG: ("Rebuilt from the Processing Involuntary Terminations Using Oracle guide and recording: documentation from the people "
           "advisor and hiring manager first, the Show More path to Terminate Employment, Termination Action changed from "
           "Resignation to Involuntary Termination (Termination is still voluntary), the full Termination Reason list, Revoke User "
           "Access Immediately, the rehire rule, Seniority dates, attachments, and the approval route starting with the manager."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

REASONS = ["During Orientation", "End At-Will Administrator Appointment", "End of Time-Limited Funding", "Ineligible to Work",
           "Job Abandonment", "Misconduct", "Performance", "Reduction in Force", "Unable to Return from Leave",
           "Vaccine Requirement Non-Compliant"]

STEPS = [
    s("Get the documentation first.",
      "For an involuntary termination, get documentation from the people advisor and the hiring manager. For example, if someone "
      "wasn't meeting certain requirements, the documentation should include the hiring manager, the line manager, and the people "
      "advisor involved. Once you have it, follow the same Terminate Employment process as any termination."),
    s("Open Terminate Employment from Show More.",
      "On the Oracle home page, go to Our Workforce. Under Quick Actions, select Show More. Under Employment, select Terminate "
      "Employment.",
      ["Our Workforce > Quick Actions > Show More > Employment > Terminate Employment"]),
    s("Search the employee and click their name.",
      "In the search bar, search for the person's name or person number. Click the name in the results. It takes you directly to "
      "When and why."),
    s("Enter the Termination Notification Date and the Termination Date.",
      "Under When and why, enter the termination notification date. If their last day is also today, leave the Termination Date "
      "as today's date."),
    s("Termination Action: change it to Involuntary Termination.",
      "Termination Action always populates as Resignation, so it needs to be changed. If you select Termination, it is still "
      "considered voluntary. Select Involuntary Termination. Termination Type then shows Involuntary.",
      ["Death", "Involuntary Termination (use this one)", "Resignation (the default)", "Retirement",
       "Termination (still voluntary)"]),
    s("Termination Reason: the one that most aligns with why.",
      "Choose the reason that most aligns with why the person is being involuntarily terminated, such as Performance, Misconduct, "
      "or Job Abandonment.",
      REASONS),
    s("Click Continue.",
      "This moves you to Work relationship termination info."),
    s("Last Working Day: today, if their last day is today.",
      "Under Work relationship termination info, enter the last working day. If their last day is today, enter today's date."),
    s("Revoke User Access: Immediately.",
      "It defaults to After termination. For an involuntary termination whose last day is today, select Immediately. You want to "
      "make sure they no longer have access to Vanderbilt systems."),
    s("Recommended for Rehire: No, if the people advisor says so.",
      "If the people advisor has stated the person is not recommended for rehire, select No. If they made no mention of it, or "
      "say it's fine, the person can still be rehire eligible: select Yes. Not Specified is the default.",
      ["Not recommended by the people advisor: No", "No mention, or the people advisor says it's fine: Yes",
       "Assignment Status Post Termination shows End - Payroll Eligible."]),
    s("Click Continue and check Seniority dates.",
      "Seniority dates shows the worker seniority date and length of service for Vanderbilt University and for the legal employer. "
      "Check them, then click Continue."),
    s("Add comments and attach the documentation.",
      "In comments and attachments, add a comment and attach the documentation from the people advisor and the hiring manager."),
    s("Click Submit.",
      "The termination goes to the manager, then through all the necessary approvals. Then it is processed in the system."),
    s("Track the approval in Created by Me.",
      "Open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where each one is in "
      "approval."),
    s("After approval, check the record in Employment Info.",
      "Return to Employment Info, open the employee's record, and confirm the termination shows correctly on its effective date."),
]

COURSE = dict(
    intro=["Use this when an employee is terminated involuntarily, for example for performance, misconduct, or job abandonment.",
           "Before you open Oracle, get documentation from the people advisor and the hiring manager. In Oracle, the key changes "
           "are the Termination Action, which starts as Resignation, and Revoke User Access, which starts as After termination."],
    use_when=("An employee is terminated involuntarily, such as for performance, misconduct, or job abandonment, and you have "
              "documentation from the people advisor and the hiring manager."),
    watch=["Termination Action populates as Resignation. Change it to Involuntary Termination: Termination is still considered "
           "voluntary.",
           "Get the documentation from the people advisor and the hiring manager before you start, and attach it.",
           "Revoke User Access defaults to After termination. When the last day is today, select Immediately.",
           "Recommended for Rehire is No only when the people advisor says the person is not recommended. Not Specified is the "
           "default.",
           TL.WATCH],
    quiz=[dict(q="What do you need before you start an involuntary termination in Oracle?",
               o=["Documentation from the people advisor and the hiring manager", "The employee's resignation letter",
                  "An off-cycle request"], a=0,
               why="Involuntary terminations need documentation from the people advisor and the hiring manager first."),
          dict(q="Termination Action populates as Resignation. What do you select?",
               o=["Termination", "Involuntary Termination", "Leave it as Resignation"], a=1,
               why="Termination is still considered voluntary. Select Involuntary Termination, and the type shows Involuntary."),
          dict(q="Where is Terminate Employment?",
               o=["Our Workforce > Quick Actions > Show More > Employment", "Me > Quick Actions", "Our Workforce > Apps > Payroll"],
               a=0, why="It isn't in the first Quick Actions list. Select Show More, then Terminate Employment under Employment."),
          dict(q="The last day is today. What do you choose for Revoke User Access?",
               o=["After termination", "Immediately", "Leave it blank"], a=1,
               why="It defaults to After termination. Select Immediately so they no longer have access to Vanderbilt systems."),
          dict(q="The people advisor made no mention of rehire. What do you select for Recommended for Rehire?",
               o=["No", "Yes", "Not Specified"], a=1,
               why="If the people advisor made no mention of it or says it's fine, the person can still be rehire eligible: Yes.")],
    verify=["whether the people advisor is the same contact the earlier course called the PCB consultant",
            "the fourth guided-flow section after Seniority dates: the guide says comments and attachments, but the recording ends "
            "on Seniority dates",
            "the approval route after the manager (the earlier course said the business unit entity approver, then HRIS)",
            "who goes in Recommendation Authorized By (left blank in the recording)",
            "whether the Termination Date defaults to the notification date",
            "Revoke User Access and Last Working Day when the last day is not today",
            "Misconduct shows the action reason code SEP_VOL_MISCONDUCT, a voluntary code, in the test environment"],
    before=dict(docs=[("Documentation from the people advisor and the hiring manager", "Attach")],
                checks=["Documentation from the people advisor and the hiring manager is in hand.",
                        "Termination Action is Involuntary Termination, not Resignation or Termination.",
                        "The Termination Reason most aligns with why.",
                        "Revoke User Access is Immediately when the last day is today.",
                        "Recommended for Rehire matches what the people advisor said."],
                submits="You, with the people advisor's and hiring manager's documentation",
                approves="The manager, then the other required approvals.",
                then="Once approved, it is processed in the system and Oracle notifies payroll."),
)

def apply(courses, verify):
    import governance as G
    c = courses[[x["slug"] for x in courses].index(SLUG)]
    c["steps"] = STEPS
    c.update({k: COURSE[k] for k in ("intro", "use_when", "watch", "quiz")})
    c["time"] = "7 min"
    c["sources"] = [SOURCE] + [x for x in c.get("sources", []) if x != SOURCE]
    if c.get("detailed"):   # videos_dec14 already ran: keep the job aid in step with the new steps
        c["detailed"]["steps"] = [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]
    G.BEFORE.setdefault(SLUG, {}).update(COURSE["before"])
    verify[SLUG] = COURSE["verify"]
    return courses
