"""Three leave courses from HCM recordings (Dec 17, 2026; recorded Dec 16, 2026, HCM Academy Support: Employee Leave
Processes, each with its guidde step guide):

  non-exempt-leave      Managing Non-Exempt Employee Leave and Payroll in UKG and Oracle. Replaces the Coming soon item
                        "Differences in processing leaves for Exempt vs Non-Exempt employees" (Leave Processing by Employee Type).
  leave-status-updates  Leave status updates, from "Managing Employee Leave Status and Assignment Changes". Replaces the
                        Coming soon item of the same name (Leave Administration Fundamentals).
  absence-records       Managing employee absence records in Oracle, from "Managing Employee Absence Entries in Oracle". The
                        course of a new module, Managing Employee Absence Records.

The video is the source of truth: step titles are its captions and the text is its narration (tools/video/<slug>.html
and narration json). Rules: no em or en dashes; fictional names only. Runs before the table rebuild in course_content.
"""
import copy

CHANGED_ON = "Dec 17, 2026"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM and UKG, matched to an HCM recording "
       "(Dec 2026). Names, numbers, and dates are fictional; check labels against your screen.")
SIM_ORA = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, matched to an HCM recording "
           "(Dec 2026). Names, numbers, and dates are fictional; check labels against your screen.")


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


# ---------------------------------------------------------------------------------------------------- non-exempt-leave
NE = "non-exempt-leave"
NE_STEPS = [
    s("Non-exempt leave: the hours go in UKG, the leave status goes in Oracle.",
      "A non-exempt employee is paid from their UKG timesheet, so the leave hours go there, day by day. The leave status "
      "goes on their assignment in Oracle."),
    s("Open UKG. Search for the employee, then open All Timesheets.",
      "Open UKG from the Vanderbilt logins page or single sign-on. Search for the employee's name and go to All Timesheets.",
      ["UKG > search the employee > All Timesheets"]),
    s("Open the timesheet for the leave. Add a line on the right assignment, with the hours for the day.",
      "Open the upcoming timesheet that covers the leave. For each day out, add a line, check it is on the right assignment, "
      "and enter the hours, such as 8. If you don't, the day is neither paid nor taken from the right balance."),
    s("Time Off pay codes: TMLA and FMLA for the leave. Add the pay code that pays it, such as paid parental leave.",
      "In the example, the leave is for the birth of a child: a line with the Time Off pay code TMLA, a line with FMLA, and "
      "a line for paid parental leave. Search the pay code list for it."),
    s("Do it for every day out, in every pay period. Save.",
      "Enter every day the employee is out, in every pay period the leave covers, and Save."),
    s("Each payroll cycle, submit the timesheet for the employee.",
      "When each biweekly payroll cycle comes up, submit the timesheet on the employee's behalf."),
    s("Then Oracle: Change Assignment, and change the leave status.",
      "Open Oracle Cloud from the Vanderbilt logins page. Go to Our Workforce, Change Assignment, and search for the "
      "employee. Under When and why, change the leave status (see Leave status updates). Continue past Position override.",
      ["Our Workforce > Change Assignment"]),
    s("On paid leave, the employee stays payroll eligible. Then Submit.",
      "The employee is paid through parental leave, so their Assignment Status stays payroll eligible: Paid Leave - Payroll "
      "Eligible. Continue past Seniority dates, and Submit."),
    s("Exempt or non-exempt, the Oracle side is the same. What differs is where the hours go.",
      "Exempt time off is entered in Oracle. A non-exempt employee's leave hours go on the UKG timesheet. The leave status "
      "change in Oracle is the same for both."),
]
NE_COURSE = dict(
    name="Managing Non-Exempt Employee Leave and Payroll in UKG and Oracle",
    title_pre="Managing non-exempt employee leave and payroll in", title_em="UKG and Oracle",
    time="8 min", system="UKG (Kronos) and Oracle HCM",
    use_when="A non-exempt (hourly) employee is going out on an approved leave, and their time and status need recording.",
    intro=["A non-exempt employee is paid from their UKG timesheet. When they go out on an approved leave, you record the "
           "leave hours there, day by day, with the right pay codes, so the time is paid and taken from the right balance.",
           "Then you change their leave status on their assignment in Oracle. That part is the same for exempt and non-exempt "
           "employees: what differs is where the hours go."],
    watch=["Enter every day the employee is out, in every pay period, on the right assignment. A day left off is neither "
           "paid nor taken from the right balance.",
           "In an open pay period, Save. Submit the timesheet for the employee when the payroll cycle comes up.",
           "Exempt time off goes in Oracle, not UKG (see Manage exempt time off).",
           "Never upload medical information to Oracle or UKG."],
    quiz=[dict(q="A non-exempt employee goes out on approved leave. Where do their leave hours go?",
               o=["Oracle Absences", "Their UKG timesheet, day by day", "Nowhere: the leave team enters them"], a=1,
               why="Non-exempt employees are paid from UKG, so the leave hours go on their timesheet for every day out."),
          dict(q="What happens if a day out is left off the timesheet?",
               o=["Nothing; Oracle fills it in", "The day is neither paid nor taken from the right balance",
                  "Payroll pays 8 hours by default"], a=1,
               why="Every day out needs its line, on the right assignment, with its hours and pay codes."),
          dict(q="What do you do in Oracle for a non-exempt employee's leave?",
               o=["Change the leave status with Change Assignment", "Add an absence for every day",
                  "Nothing: UKG covers it"], a=0,
               why="The hours go in UKG. The leave status change in Oracle is the same as for an exempt employee."),
          dict(q="What is different between exempt and non-exempt leave?",
               o=["Only exempt employees need a leave status", "Where the hours go: Oracle for exempt, UKG for non-exempt",
                  "Non-exempt leave needs no approval"], a=1,
               why="The Oracle status change is the same. Exempt time off is entered in Oracle; non-exempt hours go in UKG.")],
    video={"src": f"video/{NE}.mp4", "poster": f"video/{NE}.jpg",
           "title": "Non-exempt employee leave and payroll in UKG and Oracle", "narrated": True, "kind": "sim"},
    aid="Managing non-exempt employee leave and payroll, step by step",
    src="HCM recording, Dec 16, 2026: Managing Non-Exempt Employee Leave and Payroll in UKG and Oracle",
    verify=["whether the TMLA, FMLA, and paid parental leave lines stack on the same day (8 hours each), or whether FMLA "
            "and TMLA only mark the paid hours",
            "the Assignment Status for a non-exempt employee on paid parental leave: the recording kept Active - Payroll "
            "Eligible; Leave status updates uses Paid Leave - Payroll Eligible",
            "the When and why action and reason for this change (the recording names a leave status action and a leave "
            "reason but they are unclear)",
            "the UKG pay code name for paid parental leave"],
)

# ---------------------------------------------------------------------------------------------------- leave-status-updates
LS = "leave-status-updates"
LS_STEPS = [
    s("The dates come from the approval letter the leave team emails you.",
      "The Leave team emails you the approval letter, and the leave dates are in it. For FMLA or TMLA for a birth "
      "or adoption, some areas also require the parental leave calendar the leave team generates, to track the dates."),
    s("Our Workforce, Change Assignment. Search for the employee and select them.",
      "Go to Our Workforce and select Change Assignment. Search by name, business title, work email, or person number, and "
      "select the employee.",
      ["Our Workforce > Change Assignment"]),
    s("Info to include: nothing extra. Continue.",
      "Leave every section off and select Continue."),
    s("When and why: the date the leave starts. The way: Change Leave Status.",
      "Enter the date the leave starts. For the way to change the assignment, select Change Leave Status."),
    s("Why: the type of leave. Approved FMLA for the employee's own condition: Leave - Medical Leave.",
      "Select the reason that matches the approval. In the example the employee has approved FMLA for their own medical "
      "condition, so the reason is Leave - Medical Leave. Continue past Position override."),
    s("Using PTO or paid leave to cover it? Assignment Status: Paid Leave - Payroll Eligible.",
      "The employee will use PTO to cover the absence, so set Assignment Status to Paid Leave - Payroll Eligible."),
    s("Seniority dates to adjust? Continue. If not, Submit.",
      "Select Continue only if you need to adjust seniority dates. If not, select Submit."),
    s("Back from leave: Change Assignment again. Change Leave Status, and the return reason.",
      "When the employee returns, open Change Assignment for them again. Enter the return date, select Change Leave Status, "
      "and the reason for a return from paid leave. Continue past Info to include and Position override."),
    s("Set Assignment Status back to Active - Payroll Eligible. Submit.",
      "Change the Assignment Status from Paid Leave - Payroll Eligible back to Active - Payroll Eligible. Continue to adjust "
      "seniority dates if you need to; if not, Submit."),
]
LS_COURSE = dict(
    name="Leave status updates",
    title_pre="Leave status", title_em="updates",
    time="6 min", system="Oracle HCM",
    use_when="An employee is starting an approved leave, or returning from one, and their assignment needs the leave status.",
    intro=["When an employee goes out on an approved leave, you change their leave status in Oracle with Change Assignment. "
           "When they come back, you change it again, back to active.",
           "The dates come from the approval letter the Leave team emails you. The status you pick depends on "
           "how the leave is paid: covered by PTO or paid leave, the employee stays payroll eligible."],
    watch=["Take the dates from the approval letter, not from the employee or the manager.",
           "Use the way Change Leave Status, not Assignment Change.",
           "Don't forget the return: change the status back to Active - Payroll Eligible when the employee comes back.",
           "Never upload medical information to Oracle."],
    quiz=[dict(q="Where do the leave dates come from?",
               o=["The employee's manager", "The approval letter the Leave team emails you", "UKG"], a=1,
               why="The leave team emails the approval letter, and the dates are in it."),
          dict(q="Which way to change the assignment do you select?",
               o=["Assignment Change", "Change Leave Status", "Primary Indicator"], a=1,
               why="A leave starts and ends with Change Leave Status, under When and why."),
          dict(q="An employee on approved FMLA will use PTO to cover the absence. Which Assignment Status?",
               o=["Active - No Payroll", "Paid Leave - Payroll Eligible", "Furlough - Payroll Eligible"], a=1,
               why="Paid by PTO, the employee stays payroll eligible on paid leave."),
          dict(q="The employee is back from leave. What do you change?",
               o=["Nothing; the leave ends on its own", "Assignment Status back to Active - Payroll Eligible",
                  "Terminate and rehire"], a=1,
               why="Change Assignment again, Change Leave Status, and set the status back to Active - Payroll Eligible.")],
    video={"src": f"video/{LS}.mp4", "poster": f"video/{LS}.jpg", "title": "Leave status updates in Oracle HCM",
           "narrated": True, "kind": "sim"},
    aid="Leave status updates, step by step",
    src="HCM recording, Dec 16, 2026: Managing Employee Leave Status and Assignment Changes",
    verify=["the exact reason labels: Leave - Medical Leave for the employee's own condition, and the reason for a return "
            "from paid leave",
            "the Assignment Status for an unpaid leave (the list also shows Unpaid Leave - Payroll Eligible)",
            "which areas require the parental leave calendar"],
)

# ---------------------------------------------------------------------------------------------------- absence-records
AR = "absence-records"
AR_STEPS = [
    s("Before you start: the approval email from the Leave team, with the dates.",
      "The approval dates come from the Leave team in PEBC, in an email to you. In the example, the employee is "
      "out on FMLA and TMLA, covered by PTO, short-term disability, and paid parental leave."),
    s("Open the employee's Absences and Entitlements. On Existing Absences, select Add.",
      "Go to Our Workforce, Absences, and open the employee. Their Absences and Entitlements page lists Existing Absences. "
      "Select Add.",
      ["Our Workforce > Absences > the employee > Existing Absences > Add"]),
    s("PTO for the short-term disability waiting period. Reason: Sick. Submit.",
      "In the example the employee uses two weeks of PTO to cover the waiting period before short-term disability starts. "
      "Add a PTO absence from the first day of the leave, select the reason Sick, since it is for a leave of absence, and "
      "Submit."),
    s("Short-term disability: add Unpaid Leave for those dates, so the employee isn't paid twice.",
      "While short-term disability pays the employee, add an Unpaid Leave absence for those dates, so they aren't paid by "
      "both the university and the disability insurer. In the example it starts on day 15 and runs six weeks."),
    s("Comments: STDI and the approval dates. Optional, but handy later. Submit.",
      "You can put STDI and the approval dates in Comments. It isn't required, but it helps later. Then Submit."),
    s("Paid parental leave: Add, Parental Leave. Enter the actual date of birth.",
      "For the rest of the leave, add a Parental Leave absence. Enter the expected and the actual childbirth dates: confirm "
      "the actual date of birth."),
    s("Enter the actual start and end dates. Oracle flags anything over the 320 hours. Submit.",
      "Enter the date paid parental leave starts and when it ends. There are 320 hours available; if the dates go over, "
      "Oracle flags it. Then Submit."),
    s("Once approved, enter the related FMLA transactions: 480 hours. TMLA isn't tracked here.",
      "Once everything is approved, enter the related transactions for the FMLA hours while the employee is out: 480 hours "
      "(see Enter FMLA and TMLA leave correctly). You don't track TMLA in the absence record."),
    s("After the 480 FMLA hours: PTO or paid parental leave, as the leave is set up.",
      "Once the employee uses their 480 FMLA hours, the time out is PTO or paid parental leave, depending on how their "
      "leave is structured."),
]
AR_COURSE = dict(
    name="Managing employee absence records in Oracle",
    title_pre="Manage employee absence records in", title_em="Oracle",
    time="8 min", system="Oracle Absence Management",
    use_when="An employee is out on an approved leave covered by more than one type of time: PTO, short-term disability, "
             "paid parental leave, and FMLA.",
    intro=["A long leave is often covered by several types of time in a row: PTO for the waiting period, short-term "
           "disability, then paid parental leave, with FMLA running alongside. Each one is its own entry in the employee's "
           "absence record in Oracle.",
           "Enter them from the approval email the Leave team sends you, in order, so the employee is paid "
           "correctly and never twice."],
    watch=["While short-term disability pays the employee, record Unpaid Leave for those dates, so they aren't paid twice.",
           "Paid parental leave has 320 hours. Oracle flags dates that go over.",
           "FMLA is 480 hours, entered as related transactions once everything is approved. TMLA isn't tracked in the absence "
           "record.",
           "Never upload medical information to Oracle."],
    quiz=[dict(q="An employee uses PTO for the waiting period before short-term disability. Which reason do you select?",
               o=["Vacation", "Sick", "Personal"], a=1,
               why="The PTO covers a leave of absence, so the reason is Sick."),
          dict(q="Short-term disability is paying the employee. What do you add for those dates?",
               o=["Nothing", "Unpaid Leave, so they aren't paid twice", "PTO"], a=1,
               why="An Unpaid Leave absence for those dates keeps the employee from being paid by both the university and "
                   "the insurer."),
          dict(q="How many hours of paid parental leave are available?",
               o=["320", "480", "160"], a=0,
               why="320 hours. Oracle flags dates that go over."),
          dict(q="How are the FMLA hours for the leave entered, and when?",
               o=["480 hours, as related transactions, once everything is approved",
                  "320 hours, on the absence record, when the leave starts",
                  "480 hours, on the timesheet, after the employee returns"], a=0,
               why="FMLA is 480 hours, entered as related transactions once everything is approved.")],
    video={"src": f"video/{AR}.mp4", "poster": f"video/{AR}.jpg", "title": "Managing employee absence records in Oracle",
           "narrated": True, "kind": "sim"},
    aid="Managing employee absence records, step by step",
    src="HCM recording, Dec 16, 2026: Managing Employee Absence Entries in Oracle",
    verify=["the menu path to an employee's Absences and Entitlements page",
            "the absence type for short-term disability, if there is one, beside the Unpaid Leave entry",
            "how and where the related FMLA transactions are entered once everything is approved"],
)

COURSES_NEW = {NE: (NE_COURSE, NE_STEPS, SIM), LS: (LS_COURSE, LS_STEPS, SIM_ORA), AR: (AR_COURSE, AR_STEPS, SIM_ORA)}
NOTES = {NE: ("New course from the HCM recording Managing Non-Exempt Employee Leave and Payroll in UKG and Oracle. Replaces "
              "the Coming soon item Differences in processing leaves for Exempt vs Non-Exempt employees."),
         LS: ("New course from the HCM recording Managing Employee Leave Status and Assignment Changes. Replaces the Coming "
              "soon item Leave status updates."),
         AR: ("New course from the HCM recording Managing Employee Absence Entries in Oracle, in a new module, Managing "
              "Employee Absence Records.")}


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    base = by["exempt-time-off"]
    for slug, (C, steps, sim) in COURSES_NEW.items():
        h = copy.deepcopy(base)
        h["slug"] = slug
        for k in ("pending", "table", "videos"): h.pop(k, None)
        h.update({k: copy.deepcopy(C[k]) for k in ("name", "title_pre", "title_em", "time", "system", "use_when", "intro",
                                                  "watch", "quiz", "video")})
        h["steps"] = copy.deepcopy(steps)
        h["sources"] = [C["src"]]
        h["docs"] = []
        h["detailed"] = {"title": C["aid"], "source": sim,
                         "steps": [dict(copy.deepcopy(x), img=f"step-{i:02d}.jpg") for i, x in enumerate(steps, 1)]}
        courses.insert(courses.index(base), h)
        verify[slug] = list(C["verify"])
    return courses
