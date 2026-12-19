# Union Employees, published from the HCM step guide and recording "Configuring Hiring and Payroll Details for Union Employees"
# (HCM Academy Support session, Dec 18, 2026). It replaces the "Union Employees" coming-soon lesson in Non-Workers, Interns, &
# Special Worker Types (Special Employee Populations). The recording walks Hire an Employee for a union hire and points out where
# it differs from a regular hire: Business Unit Business Services (union workers are typically in dining or facilities), the
# position, the usual personal, communication, and address pages, then the Assignment page (Person Type Staff - Union, Union
# Member Yes, Bargaining Unit Labors Int'l Union of N.A.) and Payroll details (Payroll Weekly, VU Weekly Time Definition, time
# cards required), and Salary (VU Hourly Salary Basis, the agreed hourly wage). The recording is a real record; the explainer
# rebuilds its screens with fictional people. COURSE has the same keys as a course in tools/course_content.py COURSES.
# Rules: no em or en dashes; no individual names.
SLUG = "union-employees"
CHANGED_ON = "Dec 18, 2026"
SOURCE = "Configuring Hiring and Payroll Details for Union Employees, HCM guide and recording, Dec 18, 2026"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, rebuilt from the HCM recording \"Configuring "
       "Hiring and Payroll Details for Union Employees\". Names, numbers, and dates are fictional; check labels against your screen.")
NOTES = {
    SLUG: ("New course from the Configuring Hiring and Payroll Details for Union Employees guide and recording, replacing the "
           "coming-soon card. Hire an Employee as for any hire, with the union differences: Business Unit Business Services "
           "(union workers are typically in dining or facilities), Person Type Staff - Union, Union Member Yes, Bargaining Unit "
           "Labors Int'l Union of N.A. (the only choice), Payroll Weekly instead of biweekly or monthly, Overtime Period VU "
           "Weekly Time Definition for the payroll and the assignment, time cards required, and the VU Hourly Salary Basis with "
           "the agreed hourly wage. New narrated explainer and a picture for every step."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


# The steps mirror the video, one step per caption.
STEPS = [
    s("Our Workforce, Quick Actions, Hire an Employee. Info to include: turn on Payroll details and Salary.",
      "Under Our Workforce, in Quick Actions, select Hire an Employee. On Info to include, choose the sections to complete. A "
      "union hire goes through Payroll details and Salary, so turn those on."),
    s("When and why: the hire date, Legal Employer The Vanderbilt University, Hire, and Hire - Employment.",
      "Enter the hire date, for example 1/4/2027. Choose Legal Employer The Vanderbilt University, the way to hire Hire, and "
      "the reason Hire - Employment. These are the same as for any hire."),
    s("Business Unit: union workers are typically in dining or facilities, part of Business Services.",
      "Select the business unit the employee will reside in. Union workers are typically in dining or facilities, which are "
      "part of Business Services."),
    s("Position: the position you are hiring the employee into, for example Cook Assistant. Continue.",
      "Select the position you are hiring the employee into, for example Cook Assistant in 36546 - Rand Dining Center. The "
      "position fills the job, department, location, and hours. Select Continue."),
    s("Personal details: the name, gender, date of birth, and US citizen or permanent resident status.",
      "The person number is generated automatically. Enter the employee's last and first name, gender, date of birth, and "
      "whether the employee is a US citizen or permanent resident."),
    s("National identifiers: be sure to enter the employee's correct national ID. Save, then Continue.",
      "Select National identifiers. Choose the country and National ID Type, and enter the employee's correct national ID. "
      "Save, then select Continue."),
    s("Communication info: add the employee's phone and email details. Continue.",
      "Add the phone details (type and number) and the email details, and save each. Then select Continue."),
    s("Addresses: add the employee's home address. Save, then Continue.",
      "Select Address, choose the type Home Address, search for the address, and save. Then select Continue."),
    s("Position override: review the values from the position and check them for accuracy. Continue.",
      "The assignment takes its values from the position. Review them and check them for accuracy, then select Continue."),
    s("Assignment: the main union difference. Person Type: Staff - Union, not Staff - Exempt or Non-Exempt.",
      "The main differences for union hires are on the Assignment and Payroll details pages. On Assignment, set Person Type "
      "to Staff - Union. A regular staff hire uses Staff - Exempt or Staff - Non-Exempt. Fill in the other required fields "
      "as for any hire."),
    s("Union Member: Yes. Bargaining Unit: Labors Int'l Union of N.A., the only choice.",
      "Set Union Member to Yes, and fill in the Bargaining Unit. There is only one: Labors Int'l Union of N.A. These are the "
      "union differences on the Assignment page."),
    s("Assignment Category is required. Select a value before you continue, then Continue.",
      "Assignment Category is a required field on the Assignment page. Select a value before you continue, then select "
      "Continue."),
    s("Managers: Add, the manager, Manager Type Line manager, Save. Continue.",
      "On Managers, select Add, choose the employee's manager, set Manager Type to Line manager, and Save. Then select "
      "Continue. This page is the same as for any hire."),
    s("Work relationship info: Include in the new hire report. Continue.",
      "Select Include in the new hire report. Payroll uses the new hire report to report new hires to the State of "
      "Tennessee, and a union hire is an employee. Then select Continue."),
    s("Payroll details: Payroll Weekly, not biweekly or monthly. Overtime period VU Weekly Time Definition. Time card Yes.",
      "Under Payroll Frequency, set Payroll to Weekly. A union employee is paid weekly, instead of biweekly, or monthly for "
      "exempt staff. Set Overtime Period for Payroll to VU Weekly Time Definition and Time Card Required for Payroll to Yes, "
      "then Save."),
    s("Other Info: Overtime Period for Assignment VU Weekly Time Definition. Time Card Required for Assignment: Yes.",
      "Tax Reporting Unit is The Vanderbilt University. Set Overtime Period for Assignment to VU Weekly Time Definition and "
      "Time Card Required for Assignment to Yes: the time card is required. Select Continue."),
    s("Salary: Salary Basis VU Hourly Salary Basis. Then enter the employee's agreed hourly wage.",
      "Choose the salary basis VU Hourly Salary Basis, then enter the employee's agreed upon hourly wage as the Salary Amount, "
      "for example 21.50 USD Hourly. Oracle shows the annual salary."),
    s("You are now ready to submit and hire the union employee. Submit.",
      "Review the pages, then select Submit to hire the union employee."),
]

COURSE = dict(
    slug=SLUG, topic="recruiting", topic_label="Recruiting",
    title_pre="Hire a union", title_em="employee", name="Hiring union employees", system="Oracle HCM", time="8 min",
    sources=[SOURCE],
    intro=["A union employee is hired with Hire an Employee, like any other employee. Union workers are typically in dining or "
           "facilities, which are part of Business Services.",
           "Most pages are the same as for a regular hire. The differences are on the Assignment page (Person Type, Union Member, "
           "and Bargaining Unit), on Payroll details (weekly payroll, the weekly overtime period, and time cards required), and "
           "in the salary basis."],
    use_when="You are hiring an employee into a union position, typically in dining or facilities (Business Services).",
    steps=STEPS,
    table=dict(title="Values for a union hire",
               head=["Field", "Value"],
               rows=[["Business Unit", "Business Services (union workers are typically in dining or facilities)"],
                     ["Position", "The union position you are hiring into, for example Cook Assistant"],
                     ["Person Type", "Staff - Union (not Staff - Exempt or Staff - Non-Exempt)"],
                     ["Union Member", "Yes"],
                     ["Bargaining Unit", "Labors Int'l Union of N.A. (the only choice)"],
                     ["Payroll", "Weekly (instead of biweekly, or monthly for exempt staff)"],
                     ["Overtime Period for Payroll", "VU Weekly Time Definition"],
                     ["Time Card Required for Payroll", "Yes"],
                     ["Overtime Period for Assignment", "VU Weekly Time Definition"],
                     ["Time Card Required for Assignment", "Yes"],
                     ["Salary Basis", "VU Hourly Salary Basis"],
                     ["Salary Amount", "The employee's agreed hourly wage"]]),
    watch=["Union workers are typically in dining or facilities: Business Unit Business Services.",
           "On Assignment, choose Person Type Staff - Union, set Union Member to Yes, and fill in the Bargaining Unit.",
           "Payroll is Weekly, with VU Weekly Time Definition for the payroll and the assignment. Time cards are required.",
           "Salary: VU Hourly Salary Basis and the employee's agreed hourly wage."],
    docs=[("Oracle: How You Hire an Employee", "https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/hire-an-employee.html")],
    quiz=[dict(q="Union workers are typically in dining or facilities. Which Business Unit do you choose?",
               o=["Business Services", "Finance: Operations", "The union's name"], a=0,
               why="Dining and facilities are part of Business Services."),
          dict(q="Which Person Type does a union employee get?",
               o=["Staff - Non-Exempt", "Staff - Union", "Employee"], a=1,
               why="On Assignment, set Person Type to Staff - Union, then Union Member Yes and the Bargaining Unit."),
          dict(q="What payroll does a union employee have?",
               o=["Biweekly", "Regular Monthly", "Weekly, with VU Weekly Time Definition"], a=2,
               why="Payroll is Weekly instead of biweekly or monthly, and the overtime period is VU Weekly Time Definition."),
          dict(q="Is a time card required for a union employee?",
               o=["Yes, for the payroll and the assignment", "No", "Only for overtime"], a=0,
               why="Set Time Card Required for Payroll and Time Card Required for Assignment to Yes."),
          dict(q="Which salary basis do you use?",
               o=["VU Hourly Salary Basis", "A monthly salary basis", "Leave it blank"], a=0,
               why="Choose VU Hourly Salary Basis, then enter the agreed hourly wage.")],
    video={"src": "video/union-employees.mp4", "poster": "video/union-employees.jpg",
           "title": "Hire a union employee in Oracle HCM", "narrated": True, "kind": "sim"},
    detailed={"title": "Union employee hire, step by step", "source": SIM,
              "steps": [dict({"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"}, **({"sub": x["sub"]} if x.get("sub") else {}))
                        for i, x in enumerate(STEPS, 1)]},
)

# "Before you submit" block, same shape as tools/governance.py BEFORE.
BEFORE = dict(tx="Hire a union employee",
              docs=[],
              checks=["Business Unit Business Services and the right union position.",
                      "The employee's correct national ID.",
                      "Person Type Staff - Union, Union Member Yes, Bargaining Unit Labors Int'l Union of N.A.",
                      "Payroll Weekly; Overtime Period VU Weekly Time Definition for the payroll and the assignment.",
                      "Time Card Required Yes for the payroll and the assignment.",
                      "Salary Basis VU Hourly Salary Basis with the agreed hourly wage."],
              docs_none="The video doesn't attach anything.",
              cutoff=None, submits="You", approves=None,   # course owner: state only what the video says (Dec 18, 2026)
              then="You submit the hire.")

VERIFY = [
    "which Info to include sections to turn on for a union hire (the recording does not show the selection; the flow includes "
    "Payroll details and Salary)",
    "which Assignment Category value to select for a union employee (required; the recording does not show the value chosen)",
    "whether union hires are ever outside Business Services, and whether Labors Int'l Union of N.A. is the only bargaining unit",
    "whether the agreed hourly wage comes from a union wage scale, and where HCMs find it",
]


def apply(courses, verify):
    """Replace or add the course; same pattern as the other dated modules."""
    import copy
    slugs = [x["slug"] for x in courses]
    c = copy.deepcopy(COURSE)
    c["diff"] = ("Different for union hires", [10, 11, 15, 16, 17])   # Person Type, union fields, weekly payroll, overtime and time card, salary basis
    if SLUG in slugs: courses[slugs.index(SLUG)] = c
    else: courses.append(c)
    try:
        import governance as G
        G.BEFORE.setdefault(SLUG, {}).update(BEFORE)
    except ImportError:
        pass
    try:   # the What to attach table groups every governance row by category: this hire goes under Hiring
        import what_to_attach_dec17 as W
        hiring = next(txs for cat, txs in W.CATEGORIES if cat == "Hiring")
        if BEFORE["tx"] not in hiring: hiring.append(BEFORE["tx"])
    except ImportError:
        pass
    verify[SLUG] = VERIFY
    return courses
