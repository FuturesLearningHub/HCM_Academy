# Payroll cadence (Dec 21, 2026). Replaces the "Payroll cadence" coming-soon lesson in Payroll & Timekeeping Fundamentals and
# unparks courses_researched "payroll-cadence-by-state" (same slug, new content).
# Restructured the same day from the course owner's review, before it goes to Payroll: the intro is the HCM's job (track and
# manage the work unit's time cards, approvals in by the VU Payroll Calendar deadlines), then five sections: (1) find the VU
# Payroll Calendar and its HCM Transaction Cutoff column, (2) one overview of pay periods by employee type, placed by
# Compensation, (3) know the cutoffs, catch time card issues and get them fixed with the manager, and fix and approve yourself
# if the manager is out, (4) run UKG reports every few days, (5) what a missed deadline does to payroll and the employee.
# The note on attaching documents is gone (the documentation requirements course covers it).
# Sources: facts other HCM Academy courses state (FROM), and payroll's UKG quick guides "Using Reports" and "Correcting
# Timesheets" (shipped with the course). Anything not stated is "To confirm with Payroll" in VERIFY. No dates are invented.
# The video comes first and the steps mirror it: board pages, with redrawn UKG Ready screens where the narration names UKG.
# COURSE has the same keys as a course in tools/course_content.py COURSES. Rules: no em or en dashes; no individual names.
SLUG = "payroll-cadence-by-state"
CHANGED_ON = "Dec 21, 2026"
TBC = "To confirm with Payroll"
CAL = "https://hr.vanderbilt.edu/compensation/payroll-calendar/"

# Where each fact comes from.
FROM = {
    "The VU Payroll Calendar is on the HR website; download the file and use the HCM Transaction Cutoff column":
        "Course owner's review (Dec 21, 2026)",
    "Compensation places each employee in a pay cadence group from their home address and job architecture placement":
        "Course owner's review (Dec 21, 2026)",
    "Exempt staff are paid monthly; hourly staff biweekly or weekly, a union role decides which": "Hire a staff member (Payroll details)",
    "Union employees: Payroll Weekly, time cards required": "Hiring union employees",
    "Semi-monthly only for exempt staff who live outside Tennessee when their state's rules require it":
        "I-9 and background checks by worker type (watch-outs)",
    "Pay periods: weekly Monday to Sunday, biweekly two weeks Sunday to Saturday, monthly the calendar month, Academic Monthly "
    "the 16th to the 15th, semi-monthly twice a month": "The Shared Administrative Calendar",
    "Academic Monthly for a 9 over 12 faculty appointment": "Hire a faculty member",
    "Monthly and semi-monthly: fully approved by the HCM Transaction Cutoff; pending approvals do not pay": "The Shared Administrative Calendar",
    "Time cards: employee submits, line manager approves (the HCM if unavailable), before the Monday noon deadline; payroll "
    "locks them": "UKG time cards",
    "The HCM can correct a submitted time card, approve it if the employee is not a student, and update an approved time card "
    "before it is paid; a paid time card's correction flows to the next scheduled paycheck": "UKG quick guide: Correcting Timesheets",
    "Quick Links, the popular reports, filter and sort, the ellipses menu, Report Hub": "UKG quick guide: Using Reports",
    "A missed cutoff pays as a retroactive adjustment in a later run; an off-cycle payment is requested by the HCM and decided "
    "by payroll": "The Shared Administrative Calendar; UKG time cards",
}
SOURCE = "Built from facts other HCM Academy courses state and payroll's UKG quick guides: " + "; ".join(sorted(set(FROM.values()))) + "."

NOTES = {
    SLUG: ("New course replacing the Payroll cadence coming-soon card. Your job as the HCM: track and manage your work unit's "
           "time cards, and get approvals in by the deadlines on the VU Payroll Calendar. Five sections: find the VU Payroll "
           "Calendar and its HCM Transaction Cutoff column; the pay periods by employee type (Compensation has already placed "
           "each employee); know the cutoffs and get time card issues fixed with the manager, or fix and approve them yourself "
           "if the manager is out; run UKG reports every few days; and what a missed deadline does to payroll and the "
           "employee. New narrated explainer with redrawn UKG Ready report screens, and payroll's UKG quick guides "
           "Using Reports and Correcting Timesheets. Open items are marked To confirm with Payroll."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


# The steps mirror the video, one step per board page. Sections: 1 (step 1), 2 (step 2), 3 (steps 3 to 5), 4 (steps 6 to 9),
# 5 (step 10).
STEPS = [
    s("Find the VU Payroll Calendar on the HR website, download the file, and use the HCM Transaction Cutoff column.",
      "Go to the VU Payroll Calendar on the HR website (Compensation, Payroll Calendar) and download the file. The key dates "
      "for you are in the HCM Transaction Cutoff column. Check it every pay period: holidays move the dates, so don't work "
      "from memory or from last year."),
    s("Pay periods by employee type. Compensation has already placed each employee in a pay cadence group.",
      "Non-exempt staff are paid biweekly: two weeks, Sunday to Saturday. Union employees are paid weekly: Monday to Sunday. "
      "Exempt staff are paid monthly: the calendar month. Exempt staff who live outside Tennessee are paid semi-monthly, twice "
      "a month, where their state's rules require it. Faculty on a 9 over 12 appointment are paid on Academic Monthly, the "
      "16th to the 15th. Weekly and biweekly pay comes from approved time cards; monthly pay comes from the salary on the "
      "record, with no time cards. You don't choose the group: Compensation has already decided it, from the employee's home "
      "address and their placement in the job architecture.",
      [f"{TBC}: which states put exempt staff on semi-monthly pay, and when the first semi-monthly payroll runs."]),
    s("Know the cutoffs: approved time cards by the Monday noon deadline, and transactions fully approved by the HCM Transaction Cutoff.",
      "For weekly and biweekly pay, time cards must be approved by the Time Card Due deadline: Monday at noon, Central time. "
      "For monthly and semi-monthly pay, transactions must be fully approved, not just submitted, by the HCM Transaction "
      "Cutoff. Pending approvals do not pay. Holiday weeks move the dates, so check the calendar.",
      [f"{TBC}: the exact cutoff for each payroll. Look it up on the VU Payroll Calendar; don't assume a date."]),
    s("Know your time card issues early, and get them fixed with the line manager in time to approve before the deadline.",
      "Missing punches, exceptions, and time cards that haven't been submitted all hold up pay. Contact the line manager as "
      "soon as you see one, with the employee's name, the pay period, and what's wrong, so the manager can fix and approve "
      "the time card before the deadline."),
    s("Manager out? You can fix the time card, Save, and approve it yourself before the deadline.",
      "As the HCM, you can open a submitted time card, make the changes, and Save. If the employee is not a student, you can "
      "also approve it from the same screen. Once a time card is approved, but not yet paid, only the line manager or you can "
      "still update it; it stays Approved and ready for payment. Quick guide: Correcting Timesheets.",
      [f"{TBC}: who approves a student's time card when the manager is out."]),
    s("Run UKG reports: on the UKG home page, scroll to Links. Quick Links has the most used reports.",
      "Quick Links, on the UKG home page, lists the reports you'll use most: under My Reports, Report Hub and My Saved Reports; "
      "under Time, All Timesheets (By Pay Period and Current), Approve Time Entries, Time Off Pending Approval, Calculated "
      "Time Summary, and Missing Punches; and under Accruals, Details. Quick guide: Using Reports."),
    s("All Timesheets (By Pay Period): who has submitted, the hours, and what still needs approval.",
      "Use this report for a snapshot of who on your team has submitted their time card and the hours they've worked. The "
      "Approval State column shows what still needs attention. Missing Punches lists missed punches, Approve Time Entries "
      "shows the daily entries, Time Off (Pending Approval) shows time off requests waiting on approval, and Accruals "
      "(Details) shows PTO and Legacy Sick balances."),
    s("Filter and sort the report, and run it every few days, especially before the deadline.",
      "Filter and sort with the boxes at the top of the report, the filter icon, or the ellipses menu: Refresh, Reset, Save "
      "View As, Manage Views, Sort, Add/Remove Columns, Export, and Print. Save the view you use, and run it every few days, "
      "not just on Monday morning. Fixing a few issues at a time makes the cutoff less overwhelming to review and approve."),
    s("More reports: open the main menu, then My Reports, then Report Hub.",
      "Select the three lines at the top left for the main menu, then My Reports, then Report Hub. Popular Solutions sorts "
      "reports into My Team, Time Management, Accruals, and Schedule, and My Saved Reports keeps the views you saved."),
    s("Miss the deadline, and payroll and the employee feel it: late or wrong pay, fixed in a later run.",
      "A time card that isn't approved, or a transaction that isn't fully approved, by the cutoff misses that payroll. The "
      "employee may be paid late, or paid wrong, and the fix comes later: a change after payroll is calculated pays as a "
      "retroactive adjustment in a later run, and a corrected paid time card flows to the employee's next scheduled "
      "paycheck. If the employee can't wait, you request an off-cycle payment, and payroll decides."),
]

COURSE = dict(
    slug=SLUG, topic="payroll", topic_label="Payroll & Timecards",
    title_pre="Payroll", title_em="cadence", name="Payroll cadence", system="UKG (Kronos)", time="7 min",
    sources=[SOURCE, "VU Payroll Calendar (HR website, Compensation)", "UKG (Kronos) quick guides: Using Reports; Correcting Timesheets"],
    intro=["As the HCM, you track and manage your work unit's time cards, and you make sure approvals are in by the deadlines "
           "on the University's VU Payroll Calendar. When a time card or a transaction misses its cutoff, someone is paid late "
           "or paid wrong.",
           "This course covers five things: finding the VU Payroll Calendar, the pay periods by employee type, knowing the "
           "cutoffs and getting time card issues fixed in time, running UKG reports to catch errors early, and what happens "
           "if a deadline is missed."],
    use_when="Every pay period: to find the cutoff dates, check your work unit's time cards, and get approvals in before the deadline.",
    steps=STEPS,
    table=dict(title="Pay periods and their cutoffs",
               head=["Who", "Paid", "Pay period", "What has to be done by the cutoff"],
               rows=[["Non-exempt staff", "Biweekly", "Two weeks, Sunday to Saturday",
                      "Time cards approved by the Time Card Due deadline (Monday noon, Central time)"],
                     ["Union employees", "Weekly", "Monday to Sunday",
                      "Time cards approved by the Time Card Due deadline (Monday noon, Central time)"],
                     ["Exempt staff", "Monthly", "The calendar month",
                      "Transactions fully approved by the HCM Transaction Cutoff; no time cards"],
                     ["Exempt staff living outside Tennessee, where the state requires it", "Semi-monthly", "Twice a month",
                      "Transactions fully approved by the HCM Transaction Cutoff; no time cards"],
                     ["Faculty on a 9 over 12 appointment", "Academic Monthly", "The 16th to the 15th",
                      "Transactions fully approved by the HCM Transaction Cutoff"]]),
    watch=["The dates are on the VU Payroll Calendar, in the HCM Transaction Cutoff column. Holidays move them.",
           "Submitted isn't enough. A time card or transaction pays only once it's approved by its cutoff.",
           "Run your UKG reports every few days, not just on Monday morning, so the cutoff isn't a scramble.",
           "The line manager fixes and approves first. If the manager is out, you can fix the time card and approve it.",
           f"Open item ({TBC}): the exact cutoff for each payroll, and which states put exempt staff on semi-monthly pay."],
    docs=[("VU Payroll Calendar (HR website)", CAL)],
    files=[("UKG quick guide: Using Reports (PDF)", "QuickGuide-Using-Reports.pdf"),
           ("UKG quick guide: Correcting Timesheets (PDF)", "QuickGuide-Correcting-Timesheets.pdf")],
    files_box=("Quick guides", "Payroll's UKG quick guides, with screenshots: the reports in section 4, and correcting and "
               "approving a time card in section 3."),
    quiz=[dict(q="Where do you find the key dates for your transactions?",
               o=["The HCM Transaction Cutoff column of the VU Payroll Calendar", "Last year's calendar",
                  "The UKG home page"], a=0,
               why="Download the VU Payroll Calendar from the HR website and use the HCM Transaction Cutoff column. Holidays move the dates."),
          dict(q="An exempt employee lives outside Tennessee. Who decides whether they're paid semi-monthly?",
               o=["You, when you enter the hire", "Compensation has already decided, from their home address and job architecture placement",
                  "The employee"], a=1,
               why="Compensation places each employee in a pay cadence group from their home address and their placement in the job architecture."),
          dict(q="It's Monday morning and the line manager is out. A non-student employee's time card has a missing punch. What can you do?",
               o=["Nothing until the manager is back", "Fix the time card, Save, and approve it before the noon deadline",
                  "Ask payroll to approve it"], a=1,
               why="As the HCM you can correct a submitted time card, Save, and approve it from the same screen if the employee is not a student."),
          dict(q="Why run All Timesheets (By Pay Period) every few days instead of only on Monday?",
               o=["UKG requires it", "To catch errors early, so the cutoff isn't overwhelming to review and approve",
                  "Reports expire"], a=1,
               why="Tracking completion and errors every few days, especially before the deadline, leaves time to get issues fixed and approved."),
          dict(q="A salary change for a monthly employee is still waiting on an approver at the HCM Transaction Cutoff. What happens?",
               o=["It pays this month anyway", "It misses that payroll and pays later as a retroactive adjustment",
                  "It is cancelled"], a=1,
               why="Pending approvals do not pay. A change after payroll is calculated is picked up as a retroactive adjustment in a later run.")],
    video={"src": "video/payroll-cadence-by-state.mp4", "poster": "video/payroll-cadence-by-state.jpg",
           "title": "Payroll cadence: the calendar, the cutoffs, and the UKG reports", "narrated": True, "kind": "board"},
    detailed={"title": "Payroll cadence, step by step",
              "source": ("Diagrams from the HCM Academy explainer video, with redrawn UKG Ready screens from the HCM Academy "
                         "training simulation and payroll's UKG quick guides. Names are fictional."),
              "steps": [dict({"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"}, **({"sub": x["sub"]} if x.get("sub") else {}))
                        for i, x in enumerate(STEPS, 1)]},
    pending=("Restructured from the course owner's review; not yet reviewed by Payroll. Confirm the items marked To confirm "
             "with Payroll before release."),
)

VERIFY = [
    "the exact cutoff for each payroll (weekly, biweekly, monthly, semi-monthly, Academic Monthly); the course points to the "
    "HCM Transaction Cutoff column of the VU Payroll Calendar and states no dates",
    "that the Monday noon time card deadline applies to both weekly and biweekly payrolls, and whether the VU Payroll Calendar "
    "lists it",
    "which states require semi-monthly pay for exempt staff, and when the first semi-monthly payroll runs",
    "whether the semi-monthly payroll has its own HCM Transaction Cutoff for each of its two pay dates",
    "who approves a student's time card when the line manager is out (the quick guide says the HCM can approve only "
    "non-student time cards)",
    "whether any non-exempt staff who are not in a union role are paid weekly",
]


def apply(courses, verify):
    """Replace the parked draft with this course; same pattern as the other dated modules."""
    import copy
    slugs = [x["slug"] for x in courses]
    c = copy.deepcopy(COURSE)
    if SLUG in slugs: courses[slugs.index(SLUG)] = c
    else: courses.append(c)
    verify[SLUG] = VERIFY
    return courses
