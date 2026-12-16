"""Interns (Paid and Unpaid): rebuilt as an Oracle walkthrough (Dec 16, 2026).

Source: the HCM recording "Adding Interns (Paid and Unpaid) in Oracle" (guidde step guide, Dec 2026) and the HCM
direction that the same flow covers paid interns: turn on Payroll details and Salary and complete them from the
requisition, and set the intern up as a payroll-eligible Student Worker instead of an Affiliate. The earlier course's
primary beneficiary test (DOL Fact Sheet #71) stays, as step 1 and the quiz. The video is the source of truth: step titles
are its captions and the text is its narration (tools/video/hire-interns.html and narration json).
Runs after additional_compensation_dec16. Rules: no em or en dashes; fictional names only.
"""
import copy
from faculty_dec16 import s

CHANGED_ON = "Dec 16, 2026"
SLUG = "hire-interns"
SRC = "HCM recording, Dec 2026: Adding Interns (Paid and Unpaid) in Oracle"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, matched to an HCM recording of an "
       "intern set up with Create Work Relationship (Dec 2026). Names and numbers are fictional.")
NOTES = {SLUG: ("Rebuilt from the HCM recording Adding Interns (Paid and Unpaid) in Oracle: the Create Work Relationship flow "
                "for an unpaid intern, and what changes for a paid intern (Payroll details and Salary from the requisition; "
                "Active - Payroll Eligible, Student Worker). New narrated screen video and a picture for every step.")}

STEPS = [
    s('First, will the intern be paid? Unpaid only when the intern is the primary beneficiary. Unsure? Treat it as paid and ask your EC.',
      "First, will the intern be paid? A paid intern is an employee. An internship can be unpaid only when the intern, not Vanderbilt, is the primary beneficiary. That's the test in the Department of Labor's Fact Sheet #71. The work can't displace paid staff, and it lasts only as long as the learning. Not sure? Treat it as paid, and ask your EC before the start date."),
    s('Our Workforce, Show More, then Create Work Relationship.',
      'In Oracle, open Our Workforce, select Show More, and then Create Work Relationship.'),
    s('Search for the intern and select them.',
      'Search for the person who will do the internship, and select them.'),
    s('Info to include. Unpaid intern: leave every option off. Paid intern: turn on Payroll details and Salary.',
      "On Info to include, an unpaid intern needs none of these, so leave every option off. For a paid intern, turn on Payroll details and Salary. You'll complete them later from the requisition. Here, we'll follow an unpaid intern."),
    s('Worker Type: Employee. Start date: the day the internship starts.',
      'Worker Type is Employee. The start date is the day the internship starts.'),
    s('Legal Employer: Vanderbilt. Unpaid intern: Add Employee Work Relationship, reason Hire - Non-Employment Status.',
      "The legal employer is Vanderbilt. For an unpaid intern, the way to create it is Add Employee Work Relationship, and the reason is Hire - Non-Employment Status, because they aren't paid through us."),
    s('Business Unit, then the intern position the business unit created. Continue.',
      'Choose the business unit, then the position the business unit created for the intern, such as Non-Employee Affiliate Intern. Continue.'),
    s('Names, Biographical info, National identifiers: check that they are right. Continue.',
      'Check the name, birthday, citizenship, student ID, and Social Security number. Then continue.'),
    s("Addresses: add the intern's home address if it isn't listed.",
      "On Addresses, add the intern's home address if it isn't already listed, and save."),
    s('Position override: if the manager defaults to you, turn it off. Continue.',
      "Position override shows the position's location, working hours, and manager. If the manager defaults to you, as the HCM, turn it off. The intern reports to someone else. Continue."),
    s('Unpaid: Active - No Payroll, Person Type Affiliate. Paid: Active - Payroll Eligible, Student Worker.',
      'On Assignment, an unpaid intern is Active - No Payroll, with Person Type Affiliate. A paid intern is Active - Payroll Eligible, as a Student Worker, not an affiliate.'),
    s('Reporting Establishment: Vanderbilt. Location: from the position. Unpaid: Affiliated Individual.',
      'Reporting Establishment is The Vanderbilt University. Location comes from the position. For an unpaid intern, the category is Affiliated Individual.'),
    s('Hourly, and the weekly working hours. Working with Minors and Drives for University: Yes or No.',
      'Choose Hourly, and enter the weekly working hours, such as 20. Working with Minors: yes or no. Drives for the university: yes or no.'),
    s('Default Expense Account: the account for the work unit they will be in.',
      'Enter the default expense account for the work unit the intern will be in. Then continue.'),
    s('Managers: add the manager the intern will report to. Save, then Continue.',
      'On Managers, add the manager the intern will report to. Save, and continue.'),
    s('Paid intern: complete Payroll details and Salary with the values on the requisition.',
      'For a paid intern, two more pages come next: Payroll details and Salary. Complete them with the values on the requisition you were given.'),
    s('Work relationship info. Unpaid intern: New Hire Status, Excluded from the new hire report.',
      'On Work relationship info, set New Hire Status. For an unpaid intern, choose Excluded from the new hire report.'),
    s('Add comments and attachments, then Submit. It goes through approval.',
      'Add any comments and attachments, then submit. It goes through the approval process.'),
]
COURSE = dict(
    time="10 min",
    intro=["Use Create Work Relationship for every intern, paid or unpaid. A paid intern is an employee: turn on Payroll "
           "details and Salary and complete them from the requisition you were given, and set them up as Active - Payroll "
           "Eligible, Student Worker, instead of an Affiliate.",
           "An unpaid internship is allowed under federal wage law only when the intern, not the employer, is the primary "
           "beneficiary of the arrangement. The Department of Labor's Fact Sheet #71 explains the test courts use.",
           "Consult your engagement consultant (EC) about every intern, so the person is classified correctly. This matters "
           "most when you plan to set the internship up as unpaid."],
    use_when="Someone is bringing on an intern, paid or unpaid, and you need to decide whether the person must be paid and "
             "set them up in Oracle.",
    watch=["An unpaid intern who does regular work for the department may legally be an employee. Decide before the start "
           "date, not after. If the person turns out to be an employee, they are owed at least minimum wage and any "
           "overtime for the time worked.",
           "Unpaid: Active - No Payroll, Person Type Affiliate, reason Hire - Non-Employment Status, excluded from the new "
           "hire report.",
           "Paid: turn on Payroll details and Salary and use the requisition's values; Active - Payroll Eligible, Student "
           "Worker, not Affiliate.",
           "If the position's manager defaults to you, turn it off in Position override and add the real manager.",
           "I-9 and background check depend on the worker type: student workers need an I-9 only; staff need an I-9 and a "
           "background check; campus affiliates need a background check only.",
           "Open item: confirm with your EC whether any state where the intern works has stricter internship rules."],
    quiz=[dict(q="A department wants to pay an intern hourly. What do you turn on in Info to include?",
               o=["Nothing", "Payroll details and Salary", "Compensation and Direct reports"], a=1,
               why="A paid intern needs Payroll details and Salary, completed from the requisition."),
          dict(q="How is a paid intern set up on the Assignment page?",
               o=["Active - No Payroll, Affiliate", "Active - Payroll Eligible, Student Worker", "Inactive, Employee"], a=1,
               why="A paid intern is payroll eligible, as a Student Worker, not an affiliate."),
          dict(q="How is an unpaid intern set up?",
               o=["Active - No Payroll, Affiliate, Hire - Non-Employment Status", "Active - Payroll Eligible, Student Worker",
                  "As a pending worker"], a=0,
               why="They aren't paid through Vanderbilt: Active - No Payroll, Affiliate, and Hire - Non-Employment Status."),
          dict(q="What decides whether an unpaid internship is allowed under federal law?",
               o=["Whether the intern or the employer is the primary beneficiary", "Whether the intern signs a waiver",
                  "Whether the internship is under 90 days"], a=0,
               why="DOL Fact Sheet #71 uses the primary beneficiary test; a signed waiver does not change who benefits."),
          dict(q="An unpaid intern will cover a vacant staff role's daily work. What is the safest call?",
               o=["Proceed; they agreed to no pay", "Shorten the internship to a month", "Treat it as paid and talk with your EC first"], a=2,
               why="Displacing paid work points to an employment relationship, which requires pay.")],
    video={"src": "video/hire-interns.mp4", "poster": "video/hire-interns.jpg",
           "title": "Set up a paid or unpaid intern in Oracle HCM", "narrated": True, "kind": "sim"},
    aid="Set up a paid or unpaid intern, step by step",
    verify=["the action reason for a paid intern (the recording shows Hire - Non-Employment Status for an unpaid intern)",
            "the assignment category and New Hire Status for a paid intern",
            "the exact Person Type label for a paid intern (Student Worker) and its Assignment Status (Active - Payroll Eligible)",
            "which checks (I-9, background) apply to paid and unpaid interns",
            "who at Vanderbilt approves an unpaid internship against the primary beneficiary test",
            "any state-specific internship rules for NY, CA, FL, DC"],
    before=dict(tx="Create Work Relationship for an intern",
                docs=[("For a paid intern, the requisition with the pay details", "Required"),
                      ("Any internship agreement or supporting comments", "Optional")],
                cutoff="monthly", submits="You",
                checks=["Paid or unpaid is decided, with your EC if unsure.",
                        "The business unit has created the intern position.",
                        "Paid: Payroll details and Salary are on and match the requisition; Active - Payroll Eligible, "
                        "Student Worker.",
                        "Unpaid: Active - No Payroll, Affiliate, Hire - Non-Employment Status, excluded from the new hire report.",
                        "The manager is the person the intern reports to, not the position default."],
                approves="It goes through the work relationship approvals.",
                then="Track it in Created by Me."),
)


def apply(courses, verify):
    import governance as G
    h = next(c for c in courses if c["slug"] == SLUG)
    h.update({k: copy.deepcopy(COURSE[k]) for k in ("time", "intro", "use_when", "watch", "quiz", "video")})
    h.pop("pending", None)
    h["system"] = "Oracle HCM"
    h["steps"] = copy.deepcopy(STEPS)
    h["sources"] = [SRC] + [x for x in h.get("sources", []) if x.startswith("DOL")]
    h["detailed"] = {"title": COURSE["aid"], "source": SIM,
                     "steps": [dict(copy.deepcopy(x), img=f"step-{i:02d}.jpg") for i, x in enumerate(STEPS, 1)]}
    G.BEFORE[SLUG] = copy.deepcopy(COURSE["before"])
    verify[SLUG] = list(COURSE["verify"])
    return courses
