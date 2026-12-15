# Student Expense Only, published from the HCM step guide and screen recording "Creating Work Relationships for Student Expense
# Only" (Dec 15, 2026). It replaces the "Student Expense Only" coming-soon lesson in Student Employment (Special Employee
# Populations) and the parked draft in tools/courses_researched.py. The guide walks the real flow: Employment Info > More Actions >
# Create Work Relationship, Worker Type Employee, the receipt date as the start date, Hire - Non-Employment Status, the Student
# Expense Only position, a domestic US address, Active - No Payroll and Person Type Affiliate, Salaried, the Default Expense
# Account (account 6115), New Hire Status excluded, attachments, then the Chief Business Officer. The recording is a real record;
# the explainer rebuilds its screens with fictional people. COURSE has the same keys as a course in tools/course_content.py
# COURSES. Rules: no em or en dashes; no individual names.
SLUG = "student-expense-only"
CHANGED_ON = "Dec 15, 2026"
SOURCE = "Creating Work Relationships for Student Expense Only, HCM guide and recording, Dec 2026"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, rebuilt from the HCM recording \"Creating Work "
       "Relationships for Student Expense Only\". Names, numbers, and dates are fictional; check labels against your screen.")
NOTES = {
    SLUG: ("New course from the Creating Work Relationships for Student Expense Only guide and recording, replacing the coming-soon "
           "card. The real setup: Employment Info > More Actions > Create Work Relationship, Worker Type Employee, the receipt or "
           "invoice date as the start date (no more than 90 days back), Add Employee Work Relationship with reason Hire - "
           "Non-Employment Status, Position Student Expense Only, a domestic US address (the department's if needed), Assignment "
           "Status Active - No Payroll, Person Type Affiliate, Salaried, Working with Minors No, a Default Expense Account with "
           "account 6115, New Hire Status excluded from the new hire report, and approval by the Chief Business Officer. The earlier "
           "draft said the Oracle setup was not documented and pointed to nonworker person types; the worker type is Employee. New "
           "narrated explainer and a picture for every step."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


STEPS = [
    s("Find the student in Employment Info.",
      "On the Oracle home page, go to Our Workforce. Under Quick Actions, select Employment Info, then search for the student and "
      "select them. Use this process only for a student who needs expense reimbursement and has no active employment work "
      "relationship with the University.",
      ["Our Workforce > Quick Actions > Employment Info"]),
    s("Click More Actions (the three dots), then Create Work Relationship.",
      "In the student's Employment Info overview, click the three dots next to Change Assignment to open More Actions. Select "
      "Create Work Relationship. A guided flow opens.",
      ["More Actions > Create Work Relationship"]),
    s("Info to include: leave every option off and click Continue.",
      "The first section offers phone, email, payroll details, salary, compensation, and direct reports. You don't need any of "
      "them. Click Continue to go to When and why."),
    s("Worker Type: Employee.",
      "The worker type is always Employee. That way Oracle recognizes the student as an employee when they create the expense.",
      ["Worker Type: Employee"]),
    s("Start date: the date on the receipt or invoice.",
      "The work relationship start date must be the date on the student's receipt or invoice for reimbursement. Entries should not "
      "go back more than 90 days.",
      ["Start date: the receipt or invoice date", "No more than 90 days back"]),
    s("Add Employee Work Relationship, with the reason Hire - Non-Employment Status.",
      "Legal Employer defaults to The Vanderbilt University. For What's the way to create the work relationship?, select Add "
      "Employee Work Relationship. For Why are you adding a work relationship?, select Hire - Non-Employment Status.",
      ["Legal Employer: The Vanderbilt University (default)", "Way: Add Employee Work Relationship",
       "Reason: Hire - Non-Employment Status"]),
    s("Pick the Business Unit, then Position: Student Expense Only.",
      "Select the business unit that corresponds to the work the student completed. For Position, select Student Expense Only "
      "from the list. Then click Continue.",
      ["Position: Student Expense Only"]),
    s("Names, Biographical info, National identifiers: review and continue.",
      "These sections show the student's name, biographical information, and national identifiers from their record. You don't "
      "change anything. Click Continue through each one."),
    s("Addresses: a domestic US address.",
      "The address must be a domestic US address. The country defaults to United States. If you don't have the student's address "
      "on hand, enter the department's address in its place. Save it, then click Continue.",
      ["Country: United States", "No address on hand: the department's address"]),
    s("Position override: no changes. Click Continue.",
      "You don't need to change anything in Position override. The job, department, and the other values come from the Student "
      "Expense Only position."),
    s("Assignment Status: Active - No Payroll. Person Type: Affiliate.",
      "On the Assignment page, start in the upper left. Change Assignment Status to Active - No Payroll. Then change Person Type "
      "to Affiliate.",
      ["Assignment Status: Active - No Payroll", "Person Type: Affiliate"]),
    s("Reporting Establishment and Assignment Category.",
      "Reporting Establishment is The Vanderbilt University. Assignment Category is Affiliated Individual with no employment "
      "relationship.",
      ["Reporting Establishment: The Vanderbilt University",
       "Assignment Category: Affiliated Individual with no employment relationship"]),
    s("Hourly Paid or Salaried: Salaried. Working with Minors: No.",
      "Hourly Paid or Salaried is a required field. Choose Salaried: it cuts down on the chance of conflicts with payroll. For "
      "Working with Minors, select No.",
      ["Hourly Paid or Salaried: Salaried", "Working with Minors: No"]),
    s("Default Expense Account: search for the combination, with account 6115.",
      "Enter the Default Expense Account so payroll can submit an expense report. Click the three dots and search for the "
      "combination: the financial unit of the program, then the department and function codes. HCMs can use account 6115, other "
      "supplies. Highlight the right combination and click Apply.",
      ["Account 6115: other supplies", "Example: 300.10.30500.6115.071.000.000.STU.0"]),
    s("Managers: the line manager defaults to the FUM. Click Continue.",
      "The default line manager is the FUM (financial unit manager) for the financial unit. You can continue through this "
      "section."),
    s("Work relationship info: New Hire Status, Excluded from the new hire report.",
      "In Work relationship info, you only update New Hire Status. Select Excluded from the new hire report, then click Continue.",
      ["New Hire Status: Excluded from the new hire report"]),
    s("Attach the student's details, then Submit. It goes to the Chief Business Officer.",
      "In Comments and attachments, add any screenshots from the student that show their address, the timeframe, or other "
      "details, so the approver can verify the request. Click Submit. The request is routed to the Chief Business Officer."),
    s("After approval, tell the student how to submit an expense report.",
      "Approval can take a day or two. You get an approval notification once the student expense relationship is established. "
      "Then connect with the student and tell them how to submit an expense report."),
]

COURSE = dict(
    slug=SLUG, topic="students", topic_label="Students",
    title_pre="Set up Student Expense", title_em="Only", name="Student Expense Only", system="Oracle HCM", time="8 min",
    sources=[SOURCE],
    intro=["Student Expense Only is how you set up a student so they can be reimbursed for expenses. You create a work "
           "relationship with the Student Expense Only position. Oracle sees the student as an employee when they create the "
           "expense, but the assignment is Active - No Payroll.",
           "Use it only for a student with no active employment work relationship with the University. The start date is the date "
           "on the receipt or invoice. After you submit, the Chief Business Officer approves it, and then the student can submit an "
           "expense report."],
    use_when=("A student with no active employment work relationship needs to be reimbursed for an expense, and you need to set up "
              "the record so they can submit an expense report."),
    steps=STEPS,
    table=dict(title="Values for a Student Expense Only work relationship",
               head=["Field", "Value"],
               rows=[["Worker Type", "Employee"],
                     ["Start date", "The date on the receipt or invoice (no more than 90 days back)"],
                     ["Legal Employer", "The Vanderbilt University (default)"],
                     ["What's the way to create the work relationship?", "Add Employee Work Relationship"],
                     ["Why are you adding a work relationship?", "Hire - Non-Employment Status"],
                     ["Position", "Student Expense Only"],
                     ["Address", "Domestic US; the department's address if none on hand"],
                     ["Assignment Status", "Active - No Payroll"],
                     ["Person Type", "Affiliate"],
                     ["Reporting Establishment", "The Vanderbilt University"],
                     ["Assignment Category", "Affiliated Individual with no employment relationship"],
                     ["Hourly Paid or Salaried", "Salaried"],
                     ["Working with Minors", "No"],
                     ["Default Expense Account", "The program's combination, account 6115 (other supplies)"],
                     ["New Hire Status", "Excluded from the new hire report"]]),
    watch=["Only for a student with no active employment work relationship. It reimburses expenses and pays nothing: the "
           "assignment is Active - No Payroll.",
           "The start date is the receipt or invoice date, no more than 90 days back.",
           "Enter the Default Expense Account and attach the student's details. Then the Chief Business Officer approves it.",
           "Student Expense Only needs no I-9 and no background check, and it is excluded from the new hire report. If the student "
           "is paid for work, use the Student Workers setup."],
    docs=[("Oracle: Work Relationships", "https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/work-relationships.html")],
    quiz=[dict(q="Which Worker Type do you pick for Student Expense Only?",
               o=["Employee", "Nonworker", "Contingent Worker"], a=0,
               why="The worker type is always Employee, so Oracle recognizes the student as an employee when they create the expense."),
          dict(q="What start date do you enter?",
               o=["The date you enter the work relationship", "The date on the receipt or invoice", "The first day of the term"], a=1,
               why="The start date is the date on the receipt or invoice, no more than 90 days back."),
          dict(q="On the Assignment page, what are Assignment Status and Person Type?",
               o=["Active - Payroll Eligible and Employee", "Active - No Payroll and Affiliate", "Active - No Payroll and Employee"],
               a=1, why="Change Assignment Status to Active - No Payroll and Person Type to Affiliate."),
          dict(q="You don't have the student's address. What do you enter?",
               o=["Leave the address blank", "The department's address", "Any address the student gives, in any country"], a=1,
               why="It must be a domestic US address. If you don't have one on hand, enter the department's address."),
          dict(q="Who approves the request after you submit it?",
               o=["HRIS", "The Chief Business Officer", "Payroll"], a=1,
               why="The request is routed to the Chief Business Officer. Approval can take a day or two.")],
    video={"src": "video/student-expense-only.mp4", "poster": "video/student-expense-only.jpg",
           "title": "Set up Student Expense Only in Oracle HCM", "narrated": True, "kind": "sim"},
    detailed={"title": "Student Expense Only, step by step", "source": SIM,
              "steps": [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]},
)

# "Before you submit" block, same shape as tools/governance.py BEFORE (optional for the lead to wire in).
BEFORE = dict(tx="Create a Student Expense Only work relationship",
              docs=[("Screenshots from the student: address, timeframe, other details", "Attach")],
              checks=["The student has no active employment work relationship.",
                      "The start date is the receipt or invoice date, no more than 90 days back.",
                      "Assignment Status Active - No Payroll, Person Type Affiliate, Salaried.",
                      "The Default Expense Account is filled in (account 6115).",
                      "New Hire Status is Excluded from the new hire report."],
              cutoff=None, submits="You", approves="The Chief Business Officer.",
              then="Approval can take a day or two. Then tell the student how to submit an expense report.")

VERIFY = [
    "whether the business unit is the unit that reimburses the expense (the guide says the unit that corresponds to the work the student completed)",
    "whether 90 days back is a hard limit or a recommendation (the guide says it is recommended)",
    "whether account 6115 is the only account HCMs should use, and which function to pick (the recording used STU)",
    "what to do for a student who already has an active employment work relationship (the guide only says this process is not for them)",
    "whether the work relationship needs an end date, or is ended after the reimbursement",
    "whether a student with no Social Security number can be set up, and how",
    "whether the Chief Business Officer is the only approver, or HRIS also approves",
    "the section count: the recording shows 10 sections, then 11 once Position override appears after the position is picked",
    "that a regular HCM (not a super-user) sees More Actions > Create Work Relationship on Employment Info",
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
