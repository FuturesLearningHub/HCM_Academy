# Voluntary termination, rebuilt from the HCM recording "Processing Voluntary Terminations in Oracle" (Dec 11, 2026).
# The recording walks the four Redwood pages of Terminate Employment on Vanderbilt's Oracle. Answers from the
# course owner on the same day: approval goes to the BU-E approver, then HRIS; a typical resignation is action
# Resignation, reason Voluntary Separation; Recommendation Authorized By stays blank when rehire is Yes.
# apply(COURSES, VERIFY) runs after feedback_dec03 in tools/course_content.py. Rules: no em or en dashes; no individual names.

import governance as G

CHANGED_ON = "Dec 11, 2026"
SLUG = "voluntary-termination"
SOURCE = "HCM recording: Processing Voluntary Terminations in Oracle, Dec 2026"
NOTES = {SLUG: ("Rebuilt from the HCM recording of a resignation in Vanderbilt's Oracle: the resignation letter comes first; "
                "action Resignation with reason Voluntary Separation; Recommended for Rehire, Assignment Status Post Termination "
                "(End - Payroll Eligible), and Last Working Day named; the seniority dates page is review only; the comment and "
                "resignation letter go on the last page; approval goes to your BU-E approver, then HRIS. New narrated explainer video "
                "and a picture for every step in the job aid.")}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Get the resignation letter from the line manager.",
      "Before you open Oracle, get the employee's resignation letter or email from their line manager. It must show the last day "
      "they will work at Vanderbilt. You attach it to the termination, so it is kept in their document records."),
    s("Open Terminate Employment and select the employee.",
      "On the Home page, go to Our Workforce. Under Quick Actions, select Show More, then Terminate Employment under Employment. "
      "Search by the person's name, work email, or person number. They should be the first result. Check the business title, "
      "then select their name.",
      ["Our Workforce > Show More > Employment > Terminate Employment", "Search: name, work email, or person number"]),
    s("When and why: enter the notification date.",
      "Terminate Employment has four pages: When and why, Work relationship termination info, Seniority dates, and Comments "
      "and attachments. The notification date is the day the employee told you they are resigning, such as the date on "
      "their resignation letter."),
    s("Change the termination date to their last day.",
      "Oracle copies the notification date into the termination date. Change it to the last day they will work at Vanderbilt. "
      "For example, notified December 10 with three weeks' notice: the termination date is December 31. Oracle notes that "
      "the employee can see their termination details, because the type is voluntary."),
    s("Action: Resignation. Reason: Voluntary Separation.",
      "What are you terminating stays on Work relationship. Termination Action fills in as Resignation, and Termination Type as "
      "Voluntary. For Termination Reason, select Voluntary Separation when they found another opportunity or are leaving for "
      "personal reasons. The list also has reasons for other cases, such as Resignation - Military. Then select Continue."),
    s("Revoke User Access: After termination, unless today is their last day.",
      "Work relationship termination info is page 2 of 4. After termination keeps their access while they are still working, "
      "and removes it once the termination date passes. Select Immediately only when today is their last day."),
    s("Recommended for Rehire: Yes.",
      "It starts as Not Specified. Select Yes. No needs official documentation from People, Culture, and Belonging (PCB) "
      "giving the reason: a line manager can't make that decision alone. When it is Yes, leave Recommendation Authorized By blank."),
    s("Assignment Status Post Termination: End - Payroll Eligible.",
      "Make sure it reads End - Payroll Eligible. Their pay stops after the termination date, and payroll can still process "
      "their final pay."),
    s("Last Working Day: the last day they work.",
      "Enter the last day they work at Vanderbilt, from the line manager's notice. If their last day is December 31, enter "
      "December 31. Then select Continue."),
    s("Seniority dates: review, then Continue.",
      "Page 3 of 4 shows their seniority dates and length of service. It is for review only. Select Continue."),
    s("Add a comment, attach the resignation letter, and Submit.",
      "On Comments and attachments, add a comment such as: the employee is resigning effective December 31. Attach the "
      "resignation letter, then select Submit."),
    s("Approval: your BU-E approver, then HRIS.",
      "The termination goes to your business unit entity (BU-E) approver, then HRIS. Once HRIS approves it, the employee is "
      "officially resigned in Oracle, and payroll is notified. There is no separate payroll step."),
    s("Track the approval in Created by Me.",
      "Open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where each one is in approval."),
    s("After approval, check the record in Employment Info.",
      "Return to Employment Info, open the employee's record, and confirm the termination shows on its effective date."),
]

INTRO = ["Use this when an employee resigns. The termination stops pay and notifies payroll, so there is no separate payroll step.",
         "Start with the resignation letter: you need the employee's last day from their line manager before you open Oracle."]

WATCH = ["Change the termination date. Oracle fills in the notification date, which is rarely their last day.",
         "Recommended for Rehire No needs official documentation from PCB. A line manager can't decide it alone.",
         "The termination stops pay. Don't send a separate payroll request."]

QUIZ = [
    dict(q="Oracle filled the termination date with the notification date. What do you do?",
         o=["Leave it", "Change it to the employee's last day", "Clear it"], a=1,
         why="Oracle copies the notification date. Change the termination date to the last day they will work."),
    dict(q="An employee resigns for a job elsewhere. Which action and reason?",
         o=["Action Resignation, reason Voluntary Separation", "Action Involuntary termination, reason Resigned",
            "Action Resignation, reason Resignation in Lieu of Discharge for Performance"], a=0,
         why="A typical resignation is action Resignation, reason Voluntary Separation."),
    dict(q="A line manager asks you to mark the employee No for rehire. What do you need?",
         o=["Nothing, the manager decides", "Official documentation from PCB", "An email from payroll"], a=1,
         why="No needs official documentation from People, Culture, and Belonging. A line manager can't decide it alone."),
    dict(q="Their last day is next week. When should access be revoked?",
         o=["Immediately", "After termination"], a=1,
         why="After termination keeps their access while they still work. Immediately is for when today is their last day."),
]

VIDEO = {"src": f"video/{SLUG}.mp4", "poster": f"video/{SLUG}.jpg", "title": "Processing a resignation in Oracle HCM",
         "narrated": True, "kind": "sim"}
AID = "Processing a resignation, step by step"
SIM = "Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM. Names are fictional."

def apply(courses, verify):
    c = {x["slug"]: x for x in courses}[SLUG]
    c.update(intro=INTRO, steps=STEPS, watch=WATCH, quiz=QUIZ, time="8 min", video=VIDEO,
             use_when="An employee resigns.")
    c["sources"] = [SOURCE] + [x for x in c["sources"] if x != SOURCE]
    c["detailed"] = {"title": AID, "source": SIM,
                     "steps": [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]}
    b = G.BEFORE[SLUG]
    b["checks"] = ["The resignation letter shows the last day, and it's attached.",
                   "Notification date is the day they told you. Termination date is their last day.",
                   "Action Resignation, reason Voluntary Separation (or the reason that fits).",
                   "Recommended for Rehire is Yes, unless PCB documented a No.",
                   "Assignment Status Post Termination is End - Payroll Eligible.",
                   "Direct reports are moved to a new manager before the termination date."]
    b["approves"] = "Your business unit entity (BU-E) approver, then HRIS."
    b["then"] = "Once HRIS approves it, the employee is resigned in Oracle and payroll is notified. Don't send a separate payroll request."
    verify[SLUG] = ["the Comments and attachments page (not shown in the recording)",
                    "the full Termination Reason list for resignations",
                    "that a regular HCM (not a super-user) sees Our Workforce and this quick action"]
    return courses
