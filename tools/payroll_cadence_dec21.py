# Payroll cadence (Dec 21, 2026). Replaces the "Payroll cadence" coming-soon lesson in Payroll & Timekeeping Fundamentals and
# unparks courses_researched "payroll-cadence-by-state" (same slug, new content). There is no recording or guide for this course:
# every fact below is one another HCM Academy course already states, named in FROM. Anything the site does not state (exact
# cutoff dates, which states put exempt staff on semi-monthly pay, who changes the payroll when someone moves) is marked
# "To confirm with Payroll" and listed in VERIFY. No dates are invented. The explainer is a board (cards), with the Oracle and
# UKG screens from other courses shown where the narration names a system (house rule).
# COURSE has the same keys as a course in tools/course_content.py COURSES. Rules: no em or en dashes; no individual names.
SLUG = "payroll-cadence-by-state"
CHANGED_ON = "Dec 21, 2026"
TBC = "To confirm with Payroll"

# Where each fact comes from (the courses that already state it).
FROM = {
    "Exempt staff are paid monthly; hourly staff biweekly or weekly, a union role decides which": "Hire a staff member (Payroll details)",
    "Union employees: Payroll Weekly, VU Weekly Time Definition, time cards required": "Hiring union employees",
    "Semi-monthly only for exempt staff who live outside Tennessee when their state's rules require it; fewer than 100 people":
        "I-9 and background checks by worker type (watch-outs)",
    "Pay periods: weekly Monday to Sunday, biweekly two weeks Sunday to Saturday, monthly the calendar month, Academic Monthly "
    "the 16th to the 15th, semi-monthly twice a month": "The Shared Administrative Calendar",
    "Academic Monthly for a 9 over 12 faculty appointment": "Hire a faculty member",
    "Monthly and semi-monthly: fully approved by the HCM Transaction Cutoff; no time cards": "The Shared Administrative Calendar",
    "Time cards: employee submits, line manager approves (the HCM if unavailable), before the Monday noon deadline; payroll "
    "locks them": "UKG time cards",
    "A missed cutoff pays as a retroactive adjustment in a later run": "The Shared Administrative Calendar",
    "A payroll frequency change needs supporting documentation, in the transaction and Document Records": "What to attach",
}
SOURCE = "Built from facts other HCM Academy courses state: " + "; ".join(sorted(set(FROM.values()))) + "."

NOTES = {
    SLUG: ("New course replacing the Payroll cadence coming-soon card. It brings together what the other courses already say: "
           "non-exempt staff are paid biweekly, union employees weekly, exempt staff monthly, and exempt staff who live outside "
           "Tennessee semi-monthly when their state requires it. For each cadence, what the cutoff is: approved time cards by "
           "the Time Card Due deadline for weekly and biweekly pay, and fully approved transactions by the HCM Transaction "
           "Cutoff for monthly and semi-monthly pay. Exact dates stay on the HR/Payroll Calendar; open items are marked "
           "To confirm with Payroll. New narrated explainer and a picture for every step."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


# The steps mirror the video, one step per board page.
STEPS = [
    s("Start with the person: exempt or non-exempt, union or not, and where they live.",
      "How often someone is paid follows from who they are. Exempt status, a union role, and, for exempt staff, living outside "
      "Tennessee decide the payroll. You don't decide exempt or non-exempt status yourself; Compensation does."),
    s("Non-exempt staff: biweekly. Two weeks, Sunday to Saturday, paid from approved time cards.",
      "Hourly, non-exempt staff are paid biweekly. The pay period is two weeks, Sunday to Saturday. Their pay comes from "
      "submitted, approved time cards."),
    s("Union employees: weekly. Monday to Sunday, VU Weekly Time Definition, time cards required.",
      "A union employee is paid weekly instead of biweekly. On the hire, Payroll is Weekly, the overtime period is VU Weekly "
      "Time Definition, and time cards are required. The weekly pay period is Monday to Sunday. Course: Hiring union employees."),
    s("Exempt staff: monthly. The calendar month, paid a salary, with no time cards.",
      "Salaried exempt staff are paid on the monthly payroll (Regular Monthly), from the salary on the record. The pay period "
      "is the calendar month, and there are no time cards.",
      ["Faculty on a 9 over 12 appointment are paid on Academic Monthly, the 16th to the 15th. Course: Hire a faculty member."]),
    s("Exempt staff outside Tennessee: semi-monthly, twice a month, only where the state requires it.",
      "Exempt employees move to semi-monthly pay only if they live outside Tennessee and their state's rules require it. It's a "
      "small population: fewer than 100 people across the university. The 2027 HR/Payroll Calendar adds the semi-monthly "
      "payroll.",
      [f"{TBC}: which states, and when the first semi-monthly payroll runs."]),
    s("Weekly and biweekly: the cutoff is approved time cards, by the Time Card Due deadline.",
      "The employee submits the time card and the line manager approves it, or you do if the manager is unavailable, before "
      "the Monday noon deadline. Payroll then locks the time cards to process pay. Deadlines are in Central time, and holiday "
      "weeks move them. Follow up every week for weekly employees and every pay period for biweekly employees. Course: UKG "
      "time cards.",
      ["Pay changes on the record, such as a new rate, also need to be approved by the HCM Transaction Cutoff for the pay period."]),
    s("Monthly and semi-monthly: the cutoff is the HCM Transaction Cutoff. Fully approved, not just submitted.",
      "Each payroll has its own HCM Transaction Cutoff on the HR/Payroll Calendar. A transaction counts only once it is fully "
      "approved, so leave time for every approver and track it in Created by Me. Pending approvals do not pay.",
      [f"{TBC}: the exact cutoff date for each payroll. Look it up on the calendar; don't assume a date."]),
    s("Miss the cutoff, and the change pays later as a retroactive adjustment.",
      "A change that arrives after payroll is calculated is picked up as a retroactive adjustment in a later run. The person "
      "may be paid late or need a correction. If a correction needs an off-cycle payment, you submit the off-cycle request "
      "and payroll approves or denies it."),
    s("Changing someone's payroll frequency? Attach the document, in the transaction and Document Records.",
      "A change to payroll frequency (weekly, biweekly, semi-monthly, or monthly) affects pay, so it needs supporting "
      "documentation. Attach it to the transaction and load the same document to the employee's Document Records. Course: "
      "What to attach.",
      [f"{TBC}: who starts the change when an exempt employee moves to or from a state that requires semi-monthly pay."]),
]

COURSE = dict(
    slug=SLUG, topic="payroll", topic_label="Payroll & Timecards",
    title_pre="Payroll", title_em="cadence", name="Payroll cadence", system="Overview", time="6 min",
    sources=[SOURCE, "Vanderbilt HR/Payroll Calendar (People Experience, Pay Calendar page)"],
    intro=["Vanderbilt runs more than one payroll. Non-exempt staff are paid biweekly, union employees weekly, and exempt staff "
           "monthly. Exempt staff who live outside Tennessee are paid semi-monthly when their state's rules require it.",
           "Each cadence has its own cutoff. Weekly and biweekly pay depends on approved time cards. Monthly and semi-monthly "
           "pay depends on transactions fully approved by the HCM Transaction Cutoff. The dates themselves are on the "
           "HR/Payroll Calendar."],
    use_when="You need to know how often someone is paid, or which cutoff a time card or transaction has to meet.",
    steps=STEPS,
    table=dict(title="Cadences and their cutoffs",
               head=["Who", "Paid", "Pay period", "What has to be done by the cutoff"],
               rows=[["Non-exempt staff", "Biweekly", "Two weeks, Sunday to Saturday",
                      "Time cards approved by the Time Card Due deadline (Central time)"],
                     ["Union employees", "Weekly", "Monday to Sunday",
                      "Time cards approved by the Time Card Due deadline (Central time)"],
                     ["Exempt staff", "Monthly (Regular Monthly)", "The calendar month",
                      "Transactions fully approved by the HCM Transaction Cutoff; no time cards"],
                     ["Exempt staff living outside Tennessee, where the state requires it", "Semi-monthly", "Twice a month",
                      "Transactions fully approved by the HCM Transaction Cutoff; no time cards"],
                     ["Faculty on a 9 over 12 appointment", "Academic Monthly", "The 16th to the 15th",
                      "Transactions fully approved by the HCM Transaction Cutoff"]]),
    watch=["Exact dates are on the HR/Payroll Calendar. Don't work from memory or from last year; holidays move them.",
           "Pending approvals do not pay. Submitted is not enough: the transaction must be fully approved by the cutoff.",
           "The line manager approves time cards first. If the manager is unavailable, you fix and approve them before the "
           "Monday noon deadline.",
           f"Open item ({TBC}): the exact HCM Transaction Cutoff for each payroll, and which states put exempt staff on "
           "semi-monthly pay."],
    docs=[("Vanderbilt: Pay Calendar (People Experience)", "https://hr.vanderbilt.edu/compensation/payroll-calendar/")],
    quiz=[dict(q="A new hourly, non-exempt staff member is not in a union role. How often are they paid?",
               o=["Biweekly", "Monthly", "Semi-monthly"], a=0,
               why="Non-exempt staff are paid biweekly, two weeks from Sunday to Saturday. Union employees are paid weekly."),
          dict(q="Which exempt employees are paid semi-monthly?",
               o=["All exempt staff from 2027", "Those who live outside Tennessee, where their state's rules require it",
                  "Anyone who asks"], a=1,
               why="Semi-monthly pay is only for exempt employees living outside Tennessee whose state requires it: fewer than 100 people."),
          dict(q="What has to happen by the cutoff for a biweekly employee's pay?",
               o=["The time card is submitted and approved by the Time Card Due deadline", "Nothing; pay is automatic",
                  "The salary is re-entered each period"], a=0,
               why="Weekly and biweekly pay comes from approved time cards. The line manager approves, or you do if the manager is unavailable."),
          dict(q="A salary change for a monthly employee is still waiting on an approver at the HCM Transaction Cutoff. What happens?",
               o=["It pays this month anyway", "It misses that payroll and pays later as a retroactive adjustment",
                  "It is cancelled"], a=1,
               why="Pending approvals do not pay. A change after payroll is calculated is picked up as a retroactive adjustment in a later run.")],
    video={"src": "video/payroll-cadence-by-state.mp4", "poster": "video/payroll-cadence-by-state.jpg",
           "title": "Payroll cadence: who is paid when, and the cutoffs", "narrated": True, "kind": "board"},
    detailed={"title": "Payroll cadence, step by step",
              "source": ("Diagrams from the HCM Academy explainer video, with screens from the HCM Academy training simulation. "
                         "Names are fictional."),
              "steps": [dict({"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"}, **({"sub": x["sub"]} if x.get("sub") else {}))
                        for i, x in enumerate(STEPS, 1)]},
    pending=("Built from facts other HCM Academy courses already state; there is no Payroll recording or guide for it yet. "
             "Not yet reviewed by Payroll: confirm the items marked To confirm with Payroll before release."),
)

VERIFY = [
    "the exact HCM Transaction Cutoff for each payroll (weekly, biweekly, monthly, semi-monthly, Academic Monthly); the course "
    "points to the HR/Payroll Calendar and states no dates (an earlier changes note said the 18th in most months for monthly pay)",
    "that the Monday noon time card deadline applies to both weekly and biweekly payrolls",
    "which states require semi-monthly pay for exempt staff, and when the first semi-monthly payroll runs",
    "the Oracle Payroll value for semi-monthly pay (the site names Weekly, Biweekly, Regular Monthly, and Academic Monthly only)",
    "who starts a payroll frequency change when an exempt employee moves to or from a state that requires semi-monthly pay, "
    "and the documentation Payroll expects",
    "whether any non-exempt staff who are not in a union role are paid weekly",
    "whether the semi-monthly payroll has its own HCM Transaction Cutoff for each of its two pay dates",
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
