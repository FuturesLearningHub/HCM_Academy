# Service Free Stipend, published from the HCM step guide and recording "Managing Service-Free Stipend Assignments in Oracle"
# (HCM Academy Support session, Dec 17, 2026). It replaces the "Service Free Stipend" coming-soon lesson in Student Employment
# (Special Employee Populations) and the parked draft in tools/courses_researched.py. The recording walks the Graduate School's
# baseline process: Employment Info with the Effective As-of Date on the first of the month, the student's assignments, Add
# Assignment (Service-Free Award, Business Unit Graduate Education, a Service Free Stipend position), the assignment details and
# Default Expense Account (account 6740), the Graduate School's line manager, payroll details (Regular Monthly), the Service Free
# Stipends compensation for one month, comments, approval, and then Costing for Persons on the new assignment. The recording is a
# real record; the explainer rebuilds its screens with fictional people. COURSE has the same keys as a course in
# tools/course_content.py COURSES. Rules: no em or en dashes; no individual names.
SLUG = "service-free-stipend"
CHANGED_ON = "Dec 18, 2026"
SOURCE = "Managing Service-Free Stipend Assignments in Oracle, HCM guide and recording, Dec 2026"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, rebuilt from the HCM recording \"Managing "
       "Service-Free Stipend Assignments in Oracle\". Names, numbers, and dates are fictional; check labels against your screen.")
NOTES = {
    SLUG: ("New course from the Managing Service-Free Stipend Assignments in Oracle guide and recording, replacing the coming-soon "
           "card. The real setup: Employment Info with the Effective As-of Date on the first of the month, check the student's "
           "assignments (an active one for this stipend means Individual Compensation instead), Add Assignment with the reason "
           "Service-Free Award, Business Unit Graduate Education and the Service Free Stipend position for the stipend type, "
           "Reporting Establishment The Vanderbilt University, Salaried, Working with Minors No, a Default Expense Account with "
           "account 6740, the Graduate School's line manager, Regular Monthly payroll with no time card, the Service Free Stipends "
           "plan for one month, comments, approval by the Chief Business Officer and then HRS, and costing on the new assignment. "
           "The earlier draft said the assignment, element, costing, and tax handling were not documented. New narrated "
           "explainer and a picture for every step."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


# The steps mirror the video, one step per caption.
STEPS = [
    s("Before you start, have the stipend details in hand.",
      "You need the student's person number, the stipend type (for example a GLI travel grant, a PhD award, or an NSF award), "
      "the amount, the month it pays, and the department's COA string for costing. A service free stipend pays a student who "
      "performs no services for it.",
      ["Any work or services for pay: use the student worker setup instead."]),
    s("Employment Info: set the Effective As-of Date to the first of the month, then search the person number.",
      "Under Our Workforce, select Employment Info. Set the Effective As-of Date to the first of the month the stipend pays, for "
      "example 1/1/2027. Keeping every date on the first of the month keeps the record and the costing consistent. Then search "
      "by the student's person number and select them."),
    s("Check the student's assignments. Already have an active one for this stipend? Use Individual Compensation.",
      "Open Select assignment and review what the student has, for example Enrolled Student, a Graduate Student Research "
      "Assistant role, or an earlier Service Free Stipends assignment. An existing one may belong to another financial unit. If "
      "an active service free stipend assignment for this stipend exists, submit Individual Compensation on it instead.",
      ["Check the student's tax status. A 1042 scholar may be set up another way, or paid another way (for example a travel "
       "stipend through an expense report). Ask before you start."]),
    s("No assignment yet? Open More Actions, then Add Assignment.",
      "In the student's Employment Info, open More Actions (the three dots) and select Add Assignment. A guided flow opens."),
    s("When and why: the start date is the first of the month. Reason: Service-Free Award.",
      "Enter the first of the month as the assignment start date, for example 1/1/2027. For why you are adding the assignment, "
      "choose Service-Free Award."),
    s("Business Unit: Graduate Education. Position: the Service Free Stipend for this type. Continue.",
      "Choose Business Unit Graduate Education. Then pick the position that matches the stipend: Service Free Stipend GLI for "
      "a GLI travel grant, Service-Free Stipend PhD Award for a PhD award, or Service-Free Stipend NSF for an NSF award. "
      "Select Continue."),
    s("Position override: let Oracle fill the assignment from the position. Continue.",
      "Leave the position override as it is, so the assignment takes the position's values. The manager is the one value you "
      "change later, on the Managers page."),
    s("Assignment: Reporting Establishment The Vanderbilt University, Salaried, Working with Minors No.",
      "Leave most details as they are. Make sure Reporting Establishment is The Vanderbilt University; it is sometimes blank. "
      "Hourly Paid or Salaried defaults to Salaried. Working with Minors is No nearly every time."),
    s("Default Expense Account: the department's COA, with account 6740.",
      "Enter the department's COA string, with the natural account 6740 (miscellaneous expense). Then select Continue."),
    s("Managers: change the line manager to the Graduate School's manager. Save, then Continue.",
      "The line manager comes from the position. Change it to the Graduate School's manager for service free stipends, save, "
      "and select Continue."),
    s("Payroll details: Regular Monthly, Time Card Required No, Tax Reporting Unit The Vanderbilt University.",
      "Choose payroll frequency Regular Monthly, Time Card Required No, and Tax Reporting Unit The Vanderbilt University. Leave "
      "the overtime period blank, and save.",
      ["A 1042 scholar uses a different payroll; confirm which one before you submit."]),
    s("Compensation: Add, plan Service Free Stipends, option Service Free Stipends.",
      "In Compensation, select Add. Choose the plan Service Free Stipends and the option Service Free Stipends.",
      ["A 1042 scholar uses the 1042 stipend option."]),
    s("Dates: start the first of the month, turn Ongoing off, and end on the last day of the month.",
      "Enter the first of the month as the start date, for example 1/1/2027. Turn Ongoing off and enter the last day of the "
      "month as the end date, for example 1/31/2027, so the stipend pays once."),
    s("Enter the amount, then Save. The processing type shows Recurring.",
      "Enter the stipend amount, for example 1,000.00, paid periodically, and save. The processing type shows Recurring; the "
      "end date stops it after one month."),
    s("Comments: what the stipend is, who it is for, the department, and the month. Then Submit.",
      "Describe the stipend so the approvers can see it at a glance, for example GLI Travel Grant, Graduate School, January "
      "2027. Select Submit. The Chief Business Officer approves it, then HRS reviews it, and Oracle sends you a notification."),
    s("After approval, cost the new assignment: Costing for Persons, Effective As-of Date the first of the month.",
      "Note the new assignment number in Employment Info. Under Our Workforce, select Costing for Persons. In Advanced Search, "
      "set the Effective As-of Date to the assignment start date, find the student, and select the new assignment. Then "
      "Actions, Create, Create Costing."),
    s("Enter the department's COA at 100%, Account blank. No project? The project segments stay zeros. Submit.",
      "Enter the department's COA string from the stipend details, at 100%. Leave the Account blank. If the stipend is paid "
      "from a project, enter the project and organization details; if not, the project segments stay all zeros. Select "
      "Submit."),
]

COURSE = dict(
    slug=SLUG, topic="students", topic_label="Students",
    title_pre="Set up a service free", title_em="stipend", name="Service Free Stipend", system="Oracle HCM", time="10 min",
    sources=[SOURCE],
    intro=["A service free stipend pays a student a stipend, such as a travel grant or an award, when the student performs no "
           "services for it. In Oracle it is an assignment with a Service Free Stipend position and the Service Free Stipends "
           "compensation, costed to the department.",
           "This is the Graduate School's baseline process. You add the assignment for one month, starting on the first. After the "
           "Chief Business Officer and HRS approve it, you enter the costing on the new assignment."],
    use_when=("A student will receive a stipend, such as a travel grant or an award, and will not perform any work or services "
              "for it."),
    steps=STEPS,
    table=dict(title="Values for a service free stipend assignment",
               head=["Field", "Value"],
               rows=[["Effective As-of Date", "The first of the month the stipend pays"],
                     ["Assignment start date", "The first of the month"],
                     ["Why are you adding an assignment?", "Service-Free Award"],
                     ["Business Unit", "Graduate Education"],
                     ["Position", "Service Free Stipend GLI, Service-Free Stipend PhD Award, or Service-Free Stipend NSF"],
                     ["Reporting Establishment", "The Vanderbilt University"],
                     ["Hourly Paid or Salaried", "Salaried"],
                     ["Working with Minors", "No"],
                     ["Default Expense Account", "The department's COA, account 6740 (miscellaneous expense)"],
                     ["Line manager", "The Graduate School's manager for service free stipends"],
                     ["Payroll frequency", "Regular Monthly (a 1042 scholar uses a different payroll)"],
                     ["Time Card Required", "No"],
                     ["Tax Reporting Unit", "The Vanderbilt University"],
                     ["Compensation plan and option", "Service Free Stipends (a 1042 scholar uses the 1042 stipend option)"],
                     ["Compensation dates", "The first to the last day of the month, Ongoing off"],
                     ["Costing", "The department's COA at 100%, Account blank, on the new assignment"]]),
    watch=["Service free means no work or services. A student paid for work is a student worker, with an I-9.",
           "Already have an active stipend assignment for this? Submit Individual Compensation instead of adding another.",
           "Keep every date on the first of the month, and end the compensation on the last day of the month.",
           "After approval, enter the costing on the new assignment. Check the student's tax status first; a 1042 scholar is "
           "set up differently."],
    docs=[("Oracle: Work Relationships", "https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/work-relationships.html")],
    quiz=[dict(q="The student already has an active service free stipend assignment for this stipend. What do you do?",
               o=["Add another assignment", "Submit Individual Compensation on that assignment", "End it and start again"], a=1,
               why="If an appropriate assignment exists and is active, submit Individual Compensation instead of adding one."),
          dict(q="What date do you use for the Effective As-of Date and the assignment start?",
               o=["Today's date", "The first of the month the stipend pays", "The date the grant was awarded"], a=1,
               why="Use the first of the month. It keeps the dates consistent and makes the costing easier."),
          dict(q="Which Business Unit and reason do you choose?",
               o=["Graduate Education, Service-Free Award", "The student's school, Hire Employment", "Graduate Education, "
                  "Hire - Non-Employment Status"], a=0,
               why="Why: Service-Free Award. Business Unit: Graduate Education."),
          dict(q="How do you make the stipend pay for one month only?",
               o=["Leave Ongoing on", "Turn Ongoing off and end it on the last day of the month", "Enter the amount as one "
                  "twelfth"], a=1,
               why="Start on the first of the month, turn Ongoing off, and end on the last day of the month."),
          dict(q="When do you enter the costing?",
               o=["Before you submit the assignment", "After the assignment is approved, on the new assignment",
                  "Costing is not needed"], a=1,
               why="After approval, get the new assignment number and enter the department's COA in Costing for Persons.")],
    video={"src": "video/service-free-stipend.mp4", "poster": "video/service-free-stipend.jpg",
           "title": "Set up a service free stipend in Oracle HCM", "narrated": True, "kind": "sim"},
    detailed={"title": "Service free stipend, step by step", "source": SIM,
              "steps": [dict({"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"}, **({"sub": x["sub"]} if x.get("sub") else {}))
                        for i, x in enumerate(STEPS, 1)]},
)

# "Before you submit" block, same shape as tools/governance.py BEFORE.
BEFORE = dict(tx="Add a service free stipend assignment",
              docs=[("Comments: the stipend, the student, the department, and the month", "Enter")],
              checks=["The student performs no services for the stipend.",
                      "No active stipend assignment for this already exists (if one does, use Individual Compensation).",
                      "Every date is the first of the month; the compensation ends on the last day of the month.",
                      "Reason Service-Free Award, Business Unit Graduate Education, the right Service Free Stipend position.",
                      "Default Expense Account with account 6740; line manager is the Graduate School's manager.",
                      "Regular Monthly payroll, no time card, plan and option Service Free Stipends."],
              cutoff=None, submits="You", approves="The Chief Business Officer, then HRS reviews it.",
              then="After approval, enter the costing on the new assignment in Costing for Persons.")

VERIFY = [
    "the exact rule by tax status: which students get the standard setup, and how a 1042 scholar is set up or paid instead",
    "the payroll name for a 1042 scholar (the recording says it as IC 20 Regular Monthly) and the 1042 stipend option's exact name",
    "the exact position names (Service Free Stipend GLI, Service-Free Stipend PhD Award, Service-Free Stipend NSF) and whether "
    "there are others",
    "whether the Business Unit is always Graduate Education, or the awarding school's unit for stipends outside the Graduate School",
    "who the Graduate School's line manager is for service free stipends, by role",
    "whether the costing Account stays blank, or takes a clearing account when the stipend is on a project under audit",
    "whether a stipend that pays over several months is one assignment with an end date, or Individual Compensation each month",
]


def apply(courses, verify):
    """Replace or add the course; same pattern as the other dated modules."""
    import copy
    slugs = [x["slug"] for x in courses]
    c = copy.deepcopy(COURSE)
    if SLUG in slugs: courses[slugs.index(SLUG)] = c
    else: courses.append(c)
    try:
        import governance as G
        G.BEFORE.setdefault(SLUG, {}).update(BEFORE)
    except ImportError:
        pass
    verify[SLUG] = VERIFY
    return courses
