"""Faculty hiring from three HCM recordings (Dec 16, 2026).

Sources (HCM Academy Support: Faculty Hiring Processes, recorded Dec 15, 2026, with guidde step guides):
  "Creating Position Numbers for Faculty Appointments", "Hiring New Faculty Members in Oracle", and
  "Entering Faculty ABBR Process".
  - create-position: the Redwood New Position page is one long form (Basic details, Budget details, Grades, Additional info,
    Comments and attachments). Oracle fills in Code (the position number) as soon as the page opens. The faculty rules from
    the recording are added as notes.
  - early-faculty-hire: the Hire an Employee labels now match the recorded flow (Info to include, When and why, Assignment),
    and the summer ABBR step says how the plan is entered.
  - hire-faculty: a new course for the whole faculty hire, filling the "Faculty hiring process" coming-soon slot. It covers the
    ABBR for semester hires and 9 over 12, and the ABBR through Individual Compensation after the hire.
Runs after overtime_state_dec16 and before jobaid_images_dec14 and modules.apply. Every edit checks the old text first.
Rules: no em or en dashes; fictional names only; American English.
"""
import copy

CHANGED_ON = "Dec 16, 2026"
REC = ("HCM recordings, Dec 15, 2026: Creating Position Numbers for Faculty Appointments; Hiring New Faculty Members in "
       "Oracle; Entering Faculty ABBR Process")
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, matched to an HCM recording of a faculty "
       "hire (Dec 2026). Names and numbers are fictional.")

NOTES = {
    "create-position": ("Matched to an HCM recording of a faculty position: Add Position opens one New Position form, and "
                        "Oracle fills in the Code (the position number) right away. Faculty notes added: the effective date "
                        "about a month before the start, Faculty category, Single incumbent, Term/Flex NA, no start or end "
                        "time, and the signed appointment letter."),
    "early-faculty-hire": ("The Hire an Employee steps and video now match an HCM recording of a faculty hire: Info to include, "
                           "When and why, and the Assignment page. The summer step says how to add the ABBR."),
    "hire-faculty": ("New course from HCM recordings of a faculty hire: Hire an Employee page by page, the semester and 9 over 12 "
                     "payrolls, the ABBR, a relocation payment, and the appointment letter. New narrated video and a picture for "
                     "every step."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


# ---------------------------------------------------------------- create-position (step number, field, old start, new)
CP = [
    (2, "d", "Sign in to Oracle Cloud",
     "Sign in to Oracle Cloud with single sign-on (SSO). On the Home page, go to Our Workforce and select Show More. Under "
     "Workforce Structures, click Positions. Search by name, code, parent position, or incumbent, and use the Status filter "
     "(Active) to see every active position in your business unit."),
    (3, "t", "Click Add", "Click Add Position."),
    (3, "d", "A new position opens",
     "The New Position page opens: one long form, starting with Basic details. Cancel and Submit stay at the top."),
    (4, "sub+", None,
     "Faculty position: set it about a month before the start date, or earlier, so it is approved by the hire date. For a "
     "January 1 start, use December 1. Every faculty position is unique to one faculty member."),
    (5, "t", "Status: Active. Action reason: New Position.", "Action Reason: New Position. Status: Active."),
    (5, "d", "New positions always use these two values.",
     "New positions always use these two values. Status defaults to Active; leave it."),
    (6, "t", "Business unit and name.", "Business unit and name. Oracle fills in the code."),
    (6, "d", "Pick your business unit.",
     "Type your business unit slowly and select it (for example, College of Arts and Science). Name is what you call the "
     "position (for example, Accounting Manager). You don't enter a code: Oracle fills in Code, the position number you use on "
     "the requisition or the hire. Note it so you can find the position later."),
    (6, "sub+", None,
     "Faculty: copy the title from the appointment letter and paste it, so the spelling matches the letter."),
    (7, "d", "Oracle calls it work unit.",
     "Oracle calls it work unit. At Vanderbilt you may hear it called the department. Select it from the list (for example, "
     "12420 - Economics)."),
    (8, "sub+", None,
     "Faculty: type the title (for example, Assistant) or the faculty job code (for example, 2035) and select the job. The "
     "list shows each job's name and code, and Job Code fills in."),
    (9, "sub+", None,
     "Pick the building and floor (for example, Calhoun Hall 4th Floor); Location Code fills in. For a satellite office, such "
     "as New York, select that location."),
    (10, "sub+", None, "Faculty positions: Faculty."),
    (11, "d", "FTE is calculated",
     "FTE is calculated from standard working hours of 40: FTE = working hours ÷ standard working hours. For a 20-hour "
     "position: 20 ÷ 40 = FTE 0.5. Typing 20 into Standard working hours makes it 20 ÷ 20 = FTE 1 by mistake. This is the "
     "most common position error. Full Time or Part Time: 30 to 40 hours is Full time; under 30, set Part time. Leave both "
     "Frequency fields at Weekly."),
    (12, "d", "Headcount 1 is Single incumbent.",
     "Headcount 1 is Single incumbent. More than 1 is Pooled, and the FTE multiplies: 3 full-time seats = 3 × (40 ÷ 40) = "
     "FTE 3. Vanderbilt doesn't use None or Shared. Seats in different locations need separate positions, each with its own "
     "headcount. Hiring Status defaults to Approved; leave it."),
    (12, "sub+", None, "Faculty positions are always Single incumbent: never pooled."),
    (13, "d", "Overlap lets you recruit",
     "Overlap lets you recruit and hire into the position while the current incumbent is still on payroll. Term or Flex is a "
     "required field, so set it on purpose. Leave Start Time and End Time blank: entering them has stopped hires from "
     "processing."),
    (13, "sub+", None, "Faculty positions: Term/Flex is NA."),
    (14, "sub+", None,
     "Faculty position: attach the signed appointment letter, usually from the dean's office or faculty affairs (it varies by "
     "school). In Comments, put the name, department, and start date, for example: Snow White, Econ, new hire as of 1/1/27. "
     "The comment shows in the approval email."),
    (13, "t", "Overlap allowed: Yes. Then set Regular or Temporary, and Term or Flex.",
     "Overlap allowed: Yes. Leave Start Time and End Time blank. Set Term or Flex."),
]
CP_WATCH = ("Faculty positions: Assignment Category Faculty, Single incumbent, Term/Flex NA, no Start Time or End Time, and "
            "the signed appointment letter attached.")
CP_VERIFY = ["the Workforce Structures route to Positions (the recording starts on the Positions page)",
             "the Business Unit and Frequency lists, which were still loading in the recording"]

# ---------------------------------------------------------------- early-faculty-hire
EF = [
    (3, "d", "On the Home page, go to Our Workforce.",
     "On the Home page, go to Our Workforce. Under Quick Actions, select Hire an Employee. On Info to include, turn on Payroll "
     "details and Compensation, and leave Salary off. On When and why, enter the hire date; Legal Employer is The Vanderbilt "
     "University."),
    (5, "d", "In the employment details, select the 99032 position",
     "On When and why, select the 99032 position. On the Assignment page, check these values: they come from the position "
     "and are read-only there, so set them on the 99032 position. If one is wrong, fix it on Position override."),
    (10, "d", "Submit a Hire an Employee transaction.",
     "Submit a Hire an Employee transaction. On Info to include, turn on Payroll details and Compensation, and leave Salary "
     "off. The hire date is the first period in which the faculty member gets paid. Use the payroll for the academic year, "
     "such as Academic Monthly."),
    (14, "d", "If the faculty member becomes benefits eligible",
     "If the faculty member becomes benefits eligible in the summer before the contract starts, the hire date is the period "
     "eligibility begins. Their salary is zero until the academic year, so add the Annual Base Benefit Rate (ABBR): in "
     "Compensation, click Add, select Plan Annual Base Benefit Rate and Option Annual Base Benefit Rate, enter their actual "
     "salary, clear Ongoing, and end it the day before the salary starts (for example, 8/15)."),
    (9, "t", "After approval: costing, direct deposit, then rehire at the start.",
     "After approval: costing, direct deposit, then terminate and rehire at the start."),
    (11, "t", "No salary yet: add Individual Compensation and the appointment type.",
     "No salary yet: add the payment in Compensation, and the appointment type."),
    (11, "d", "Leave the salary out of the hire. Add Individual Compensation with Plan",
     "Leave the salary out of the hire: Salary stays off on Info to include. On the Compensation page, click Add, choose Plan "
     "Add One-Time or Recurring Payment and the right option, such as Lump Sum Payment, and enter the amount. On the Assignment "
     "page, select the correct Faculty Appointment Type."),
]
EF_VERIFY_OLD = "the Hire an Employee pages, which were rebuilt from standard Oracle in the Vanderbilt look"
EF_VERIFY_NEW = "the Position override and Work relationship info pages, which the faculty hire recording doesn't show"
EF_VERIFY_ADD = ["whether the affiliate values (0 hours, Temporary, Part time, Affiliated Individual) are set on the 99032 "
                 "position or on Position override, since the hire shows them read-only",
                 "where FTE and Full time are set for a partial load faculty member, since the hire shows them read-only"]

# ---------------------------------------------------------------- hire-faculty (new)
SLUG = "hire-faculty"
STEPS = [
    s("Before you start: the position, the new employee form, and the signed appointment letter.",
      "Create the faculty position first and note its number (see Create a position). Get the new employee form, which your "
      "HCM usually coordinates with the department, with the new hire's personal details and preferred email. Have the signed "
      "appointment letter: it sets the dates, the salary, and the appointment."),
    s("Open Hire an Employee.",
      "On the Home page, go to Our Workforce. Under Quick Actions, select Hire an Employee.",
      ["Our Workforce > Quick Actions > Hire an Employee"]),
    s("Info to include: turn on Payroll details and Salary. Compensation only when it's needed.",
      "These add their pages to the hire. Turn on Compensation only if the faculty member gets a supplement, or, for a "
      "semester hire, an ABBR. Leave Direct reports off unless the person is coming in as a chair or "
      "director, which is rare. Click Continue.",
      ["Semester hire: Salary and Compensation on. The ABBR goes in Compensation.",
       "Early hire paid only a relocation or moving amount before the salary starts: Salary off, Compensation on (see Early "
       "faculty hire)."]),
    s("When and why: the hire date, Hire, and Hire - Employment.",
      "When is the employee hire date?: the start date, for example 1/1/27. Legal Employer: The Vanderbilt University, the only "
      "option. What's the way to hire an employee?: Hire. Why are you hiring an employee?: Hire - Employment.",
      ["The other reasons on the list: Hire - Non-Employment Status, Hire - Service Free Appointment, Reestablish Employment."]),
    s("Business unit and position.",
      "Type the business unit slowly and select it. Then paste the position number into Position and select the position: the "
      "list shows each position's name, code, job, and department. Click Continue."),
    s("Personal details: the name, gender, date of birth, and citizenship.",
      "Last Name and First Name as on the appointment letter. Middle Name and Preferred First Name are optional; use Preferred "
      "First Name for a professional name the person goes by. Gender, Date of Birth, and US Citizen or Permanent Resident are "
      "required. Oracle generates the person number."),
    s("National identifier: check it twice, then Save.",
      "Click National identifiers. Country is United States; enter the National ID Type and the Social Security number. A "
      "wrong number is very hard to fix, so check it before you save. Leave Issue Date and Expiration Date blank. Click Save "
      "and wait until the section is read-only."),
    s("Communication info: the email from the new employee form.",
      "Click Email details, select Home Email, enter the preferred email, and Save. A phone is optional: Phone details, Home "
      "Mobile Phone, the area code and number only. Move on when each one shows read-only."),
    s("Addresses: the home address.",
      "Click Address and enter the home address, not a mailing address. Select the match Oracle suggests and Save; it shows "
      "as Primary. Click Continue. Next is Position override. It lists what the assignment takes from the position: Job, Grade, Department, Location, Assignment "
      "Category, Regular or Temporary, Full Time or Part Time, Working Hours, and Manager Name, with the position's value "
      "beside each. Leave the switches as they are and click Continue. You can change these on the assignment later.",
      ["The banner: a switch is disabled while Synchronize from Position is on. Off keeps the assignment value; on takes it "
       "from the position."]),
    s("Assignment: Active - Payroll Eligible, and Person Type Faculty.",
      "Assignment Status: Active - Payroll Eligible. Active - No Payroll means the person isn't paid. Person Type: Faculty. "
      "Business Unit, Position, Job, Department, and Assignment Category come from the position and are read-only; leave "
      "Grade as it is."),
    s("Assignment: location and hours.",
      "Location: where they will work. Working at Home: No for faculty on campus. Hourly Paid or Salaried: Salaried; all "
      "faculty are salaried. Working Hours: the weekly hours, for example 10 for one course, Weekly. Leave Start Time and End "
      "Time blank."),
    s("Assignment: Faculty Appointment Type and the expense account.",
      "Faculty Appointment Type defaults to Non-Faculty Appointment. Change it, for example to Faculty - Independent "
      "Appointment for someone hired only to teach. Working with Minors is required. Default Expense Account: the "
      "department's account (instructional, for teaching). Click Continue."),
    s("Managers: add the line manager.",
      "Click Add, select the manager, set Manager Type to Line manager, and Save. Click Continue."),
    s("Work relationship info: include them in the new hire report.",
      "Select Include in the new hire report for every faculty employee. Payroll uses the report to report new hires to the State of Tennessee. Select Exclude only for someone who is not an employee, such "
      "as Student Expense Only or a service free stipend."),
    s("Payroll details: Academic Monthly for 9 over 12, otherwise Regular Monthly.",
      "Payroll: Academic Monthly for a 9 over 12 appointment. Otherwise, such as a one-semester appointment, Regular Monthly. "
      "Monthly payrolls need no time card, so leave the time card setting blank unless the person is biweekly. Save, then "
      "Continue."),
    s("Salary: pick the salary basis, then the annual amount.",
      "Salary Basis: VU 9 over 12 Salary Basis for a 9 over 12 appointment, with the salary on the appointment letter. "
      "Otherwise VU Annual Salary Basis. Salary Amount is annual: for a faculty member teaching just one semester, use a "
      "salary calculator to get the annualized salary, enter that amount, and keep the calculation to attach."),
    s("Compensation: the ABBR for a semester hire.",
      "Click Add. Plan: Annual Base Benefit Rate; Option: Annual Base Benefit Rate. Enter the actual salary from the "
      "appointment letter, clear Ongoing, and set the end date from the letter (spring: 1/1 to 5/15). Never leave it ongoing. "
      "Save.",
      ["9 over 12: no ABBR, unless they start early with no salary (for example, July 1 to 8/15). Then add the ABBR with their "
       "actual salary, ending 8/15.",
       "Already hired? Our Workforce > Quick Actions > Individual Compensation. Set the Effective As-of Date filter to the "
       "start date, select the person, click Add, and add the ABBR the same way. Then Continue, attach the appointment letter, "
       "and Submit."]),
    s("Compensation: a relocation or other one-time payment.",
      "Add it on the same hire: click Add, Plan Add One-Time or Recurring Payment, Option Relocation, and the amount. A "
      "one-time payment has no end date. Save. To change a line before you submit, use its More menu: Edit or Delete."),
    s("Comments and attachments: the appointment letter, then Submit.",
      "Attach the signed appointment letter, and the salary spreadsheet if you used one. Add a comment that says what the "
      "hire is and who pays for it, for example: Hiring for Spring 2027. Charged to A&S. Click Submit."),
    s("Track the approval in Created by Me.",
      "Open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where each one is in "
      "approval."),
]
COURSE = dict(
    title_pre="Hire a faculty", title_em="member", name="Hire a faculty member", time="14 min",
    intro=["Faculty are hired with Hire an Employee, into a position you created for that faculty member. The signed "
           "appointment letter drives the dates, the salary, and the appointment type.",
           "Most of the hire is the same for every faculty member. What changes is the payroll and the pay: Regular Monthly "
           "with an Annual Base Benefit Rate (ABBR) for a semester appointment, or Academic Monthly for 9 over 12."],
    use_when="You hire a new faculty member into a faculty position, including a semester appointment or a 9 over 12 appointment.",
    steps=STEPS,
    watch=["Check the Social Security number before you save it. A wrong number is very hard to fix.",
           "Never leave an ABBR ongoing. End it on the date in the appointment letter.",
           "9 over 12 hires get no ABBR, unless they start early with no salary.",
           "Include faculty in the new hire report. Exclude is only for people who aren't employees.",
           "Attach the signed appointment letter, and the salary spreadsheet if you used one."],
    quiz=[dict(q="You're hiring an adjunct for the spring semester only. Which payroll, and what goes in Compensation?",
               o=["Academic Monthly, no compensation", "Regular Monthly, with an ABBR that ends on the letter's end date",
                  "Biweekly, with a time card"], a=1,
               why="Semester hires are Regular Monthly, and the ABBR with an end date goes in Compensation."),
          dict(q="A 9 over 12 faculty member starts with the academic year. Do you add an ABBR?",
               o=["Yes, always", "No. The salary matches the letter, and there's no ABBR", "Only if they are part time"], a=1,
               why="9 over 12 hires get no ABBR unless they start early with no salary."),
          dict(q="What do you select for the new hire report on a faculty hire?",
               o=["Include in the new hire report", "Exclude", "Leave it blank"], a=0,
               why="Every faculty employee is included. Payroll uses the report to report new hires to the State of Tennessee."),
          dict(q="You set up an ABBR for a spring hire. What about Ongoing?",
               o=["Leave it on", "Clear it and set the end date from the appointment letter", "It doesn't matter"], a=1,
               why="Never leave an ABBR ongoing. End it on the appointment letter's date, for spring 5/15."),
          dict(q="A new faculty member's relocation payment goes where?",
               o=["A separate transaction next month", "Compensation on the same hire: Add One-Time or Recurring Payment, "
                  "Option Relocation", "Salary"], a=1,
               why="Add it in Compensation on the hire. A one-time payment has no end date.")],
    video={"src": "video/hire-faculty.mp4", "poster": "video/hire-faculty.jpg",
           "title": "Hire a faculty member in Oracle HCM", "narrated": True, "kind": "sim"},
    aid="Hire a faculty member, step by step",
    verify=["whether Compensation is turned on for a semester hire's ABBR, or only for a supplement (faculty reviewers: only for a supplement)",
            "the Work relationship info page, which the recording doesn't show",
            "the phone and address entry forms, and the ABBR's Ongoing and end date fields, which the recording doesn't show",
            "the National ID Type for a Social Security number (the recording used a placeholder)",
            "where the faculty salary calculator is kept, and who owns it"],
    before=dict(tx="Hire a faculty member", docs=[("Signed appointment letter", "Required"),
                                                  ("Salary calculation, if used", "Attach")],
                cutoff="monthly", submits="You",
                checks=["The faculty position exists, and you have its number.",
                        "The new employee form, with the preferred email and home address.",
                        "Semester or 9 over 12? It decides the payroll, the salary, and the ABBR."],
                approves="Your hire approval path.",
                then="Track it in Created by Me. Check costing on day one."),
)


def _edit(c, edits, slug):
    st = c["steps"]
    for n, field, old, new in edits:
        x = st[n - 1]
        if field == "sub+":
            assert new not in (x.get("sub") or []), f"{slug} step {n}: already added"
            x["sub"] = (x.get("sub") or []) + [new]
        else:
            assert x[field].startswith(old), f"{slug} step {n}: {field} starts {x[field][:40]!r}"
            x[field] = new
    d = c.get("detailed")
    if d:
        assert len(d["steps"]) == len(st), slug
        for row, x in zip(d["steps"], st):
            row["t"], row["d"] = x["t"], x["d"]
            if x.get("sub"): row["sub"] = list(x["sub"])


def apply(courses, verify):
    import governance as G
    by = {c["slug"]: c for c in courses}

    c = by["create-position"]
    assert len(c["steps"]) == 16, len(c["steps"])
    _edit(c, CP, "create-position")
    c["watch"].append(CP_WATCH)
    c["sources"] = list(c.get("sources") or []) + [REC]
    verify.setdefault("create-position", []).extend(CP_VERIFY)

    e = by["early-faculty-hire"]
    assert len(e["steps"]) == 15, len(e["steps"])
    _edit(e, EF, "early-faculty-hire")
    e["sources"] = list(e.get("sources") or []) + [REC]
    if e.get("detailed"): e["detailed"]["source"] = SIM
    v = verify.get("early-faculty-hire", [])
    assert EF_VERIFY_OLD in v, v
    v[v.index(EF_VERIFY_OLD)] = EF_VERIFY_NEW
    v.extend(EF_VERIFY_ADD)

    if SLUG not in by:
        h = copy.deepcopy(e)
        h["slug"] = SLUG
        for k in ("pending", "table"): h.pop(k, None)
        courses.append(h)
        by[SLUG] = h
    h = by[SLUG]
    h.update({k: copy.deepcopy(COURSE[k]) for k in ("title_pre", "title_em", "name", "time", "intro", "use_when", "steps",
                                                   "watch", "quiz", "video")})
    h["sources"] = [REC]
    h["docs"] = []
    h["detailed"] = {"title": COURSE["aid"], "source": SIM,
                     "steps": [dict(x, img=f"step-{i:02d}.jpg") for i, x in enumerate(STEPS, 1)]}
    G.BEFORE[SLUG] = copy.deepcopy(COURSE["before"])
    verify[SLUG] = list(COURSE["verify"])
    return courses
