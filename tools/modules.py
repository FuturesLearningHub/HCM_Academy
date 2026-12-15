# HCM Academy sections and modules (Dec 11, 2026).
# From "HCM Academy Content Restructure Playground" (Validation Tracker, Proposed Layout): 7 sections, 22 modules.
# Each module is its own page (modules/<slug>/) and its own SCORM file for Oracle (tools/build_scorm.py).
# A lesson is an existing course (its slug) or, with no course yet, a (title, description, time) row shown as coming soon.
# The sheet's Leave modules had no section heading; they are Section 6 here.
# Not in the proposed layout, so no longer listed: Out of State Risk Assessment, Pay transparency, Regional benefits and leave.
# apply(COURSES) runs last in tools/course_content.py: each course gets its section (topic, topic_label) and module.
# Rules: no em or en dashes; no individual names.

SOON = lambda t, d, m="10 min": {"soon": t, "d": d, "time": m}

SECTIONS = [
    dict(id="foundations", short="HCM Foundations", title="HCM Foundations",
         blurb="What the HCM role is, the Oracle HCM basics every HCM needs first, and the compliance rules that apply to every record.",
         modules=[
             dict(slug="hcm-role", title="The HCM Role",
                  covers=["What is an HCM?", "HCM responsibilities and expectations",
                          "Key partners and ownership (HRIS, Talent Acquisition, Compensation, Payroll, Employee Relations, PEBC)",
                          "Shared Administrative Calendar"],
                  lessons=["what-is-an-hcm", "shared-calendar"]),
             dict(slug="oracle-foundations", title="Oracle Foundations & Data Integrity",
                  covers=["Oracle HCM structure", "Person records", "System person types", "Work relationships", "Assignments",
                          "Jobs and positions", "Effective dating", "Finding a person", "Reading the employee record", "Approval workflows"],
                  lessons=["hcm-structure", "quick-actions-person-info"]),
             dict(slug="compliance-classification", title="Compliance & Worker Classification",
                  covers=["Confidentiality and Secure Access Agreement", "FERPA", "Worker types", "Independent contractor considerations",
                          "Background check requirements", "Employment eligibility requirements"],
                  lessons=[SOON("Confidentiality and Secure Access Agreement (annual)",
                                "Your responsibilities for protecting employee data. Required every year."),
                           "ferpa-for-staff", "i9-background-by-worker-type"]),
         ]),
    dict(id="hiring", short="Hiring & Positions", title="Hiring & Position Management",
         blurb="Everything that fills a role: job architecture, the compensation memo, the position, the requisition, background checks, and the hire.",
         modules=[
             dict(slug="job-architecture-positions", title="Job Architecture & Position Foundations",
                  covers=["Job Architecture overview", "Career structure and levels", "Jobs versus positions",
                          "How Job Architecture supports hiring and talent processes"],
                  lessons=["job-architecture", "job-architecture-oracle"]),
             dict(slug="position-management", title="Position Management",
                  covers=["Compensation Memo process", "Create a position", "Update a position", "Position governance and best practices"],
                  lessons=["compensation-memo", "create-position", "update-position"]),
             dict(slug="recruiting-setup", title="Recruiting & Hiring Setup",
                  covers=["Create a requisition", "Recruiting workflow overview", "Background check setup",
                          "Hiring approvals and documentation requirements"],
                  lessons=["create-requisition", "background-checks"]),
             dict(slug="external-executive-search", title="External & Executive Search",
                  covers=["When the external search process applies", "Engaging internal TA first", "The three sourcing models",
                          "Requisition assignment and the three gates"],
                  lessons=["executive-search"]),
             dict(slug="hire-rehire", title="Hire & Rehire Employees",
                  covers=["Pending workers", "Convert pending worker", "Rehire processing", "Staff hiring scenarios",
                          "New hire validation requirements"],
                  lessons=["convert-pending-worker", "rehire-eligibility", "hire-staff"]),
         ]),
    dict(id="populations", short="Special Populations", title="Special Employee Populations",
         blurb="Students, faculty and academic appointments, non-workers, interns, union employees, and people with more than one assignment.",
         modules=[
             dict(slug="student-employment", title="Student Employment",
                  covers=["Student hiring process", "Student workers", "Student expense-only appointments", "Service free stipends"],
                  lessons=["student-hiring-process", "student-workers",
                           "student-expense-only",
                           SOON("Service Free Stipend", "Setting up a service free stipend the right way.")]),
             dict(slug="faculty-appointments", title="Faculty & Academic Appointments",
                  covers=["Faculty hiring process", "Faculty transactions", "Emeritus appointments", "FERDC appointments",
                          "Faculty assignment changes"],
                  lessons=[SOON("Faculty hiring process and requirements", "The full faculty hiring process and what each step requires."),
                           "early-faculty-hire",
                           SOON("Oracle transactions and approvals for faculty", "The Oracle transactions and approval paths for faculty."),
                           "ferdc", "emeritus",
                           "student-faculty-changes"]),
             dict(slug="nonworkers-interns", title="Non-Workers, Interns, & Special Worker Types",
                  covers=["Non-workers", "Paid and unpaid interns", "Union employees", "Special population hiring considerations"],
                  lessons=["hire-non-worker", "hire-interns",
                           SOON("Union Employees", "Hiring into union positions and the rules that apply.")]),
             dict(slug="multiple-assignments", title="Multiple Assignments & Work Relationships",
                  covers=["Add assignment versus add work relationship", "Multiple assignments", "Assignment structure considerations",
                          "Oracle transaction impacts"],
                  lessons=["add-assignment"]),
         ]),
    dict(id="payroll", short="Payroll & Comp", title="Payroll & Compensation",
         blurb="Your part in payroll, UKG time cards, and individual compensation: one-time payments, supplements, grossed-up payments, and off-cycle requests.",
         modules=[
             dict(slug="payroll-timekeeping", title="Payroll & Timekeeping Fundamentals",
                  covers=["Payroll essentials", "Payroll cadence", "UKG time cards", "Time card corrections", "Time-off considerations",
                          "Common payroll errors"],
                  lessons=["hcm-role-in-payroll", "ukg-time-cards",
                           SOON("Payroll cadence", "How often each group is paid, and what that means for your cutoffs.")]),
             dict(slug="individual-compensation", title="Individual Compensation",
                  covers=["One-time payments", "Staff supplements", "Grossed-up additional compensation",
                          "Off-cycle payments and watch list requests", "Documentation requirements"],
                  lessons=["sign-on-bonus", "staff-supplement", "net-one-time-stipend", "off-cycle-payment"]),
         ]),
    dict(id="changes", short="Employee Changes", title="Employee Changes",
         blurb="Changing an assignment, hours, salary, or manager; promotions and transfers; and separations and offboarding.",
         modules=[
             dict(slug="assignment-management", title="Assignment Management",
                  covers=["Change assignment", "Change working hours", "Direct reports updates", "Assignment maintenance best practices"],
                  lessons=["change-assignment", "change-working-hours", "direct-reports"]),
             dict(slug="promotions-transfers-salary", title="Promotions, Transfers, & Salary Changes",
                  covers=["Change salary", "Promotions", "Transfers", "Requisition versus non-requisition transactions",
                          "Related approval requirements"],
                  lessons=["change-salary", "promote", "transfer-without-requisition"]),
             dict(slug="separations-offboarding", title="Separations & Offboarding",
                  covers=["Voluntary termination", "Involuntary termination", "Reduction in force (RIF)",
                          "End assignment versus terminate employment", "Offboarding requirements", "Multiple assignment separation scenarios"],
                  lessons=["voluntary-termination", "involuntary-termination", "reduction-in-force", "end-assignment-vs-terminate",
                           "offboarding-requirements"]),
         ]),
    dict(id="leave", short="Leave", title="Leave Administration",
         blurb="Recording time away and leaves of absence in Oracle, and how FLSA status changes the way a leave is processed.",
         modules=[
             dict(slug="leave-fundamentals", title="Leave Administration Fundamentals",
                  covers=["Leave status updates", "Leave workflows within Oracle", "Continuous leave processing",
                          "Intermittent leave processing", "FMLA absence administration"],
                  lessons=[SOON("Leave status updates", "Update leave status as a leave starts, changes, and ends."),
                           "leave-workflows", "fmla-tmla-transactions"]),
             dict(slug="leave-by-employee-type", title="Leave Processing by Employee Type",
                  covers=["Exempt versus non-exempt leave processing", "Exempt time off",
                          "Employee type considerations for leave administration"],
                  lessons=[SOON("Differences in processing leaves for Exempt vs Non-Exempt employees",
                                "How FLSA status (exempt or non-exempt) changes the way you process a leave."),
                           "exempt-time-off"]),
         ]),
    dict(id="records", short="Costing & Records", title="Costing, Records, & Reporting",
         blurb="Where pay is charged, the documents each transaction needs, and the reports that show your area's data.",
         modules=[
             dict(slug="costing-fundamentals-module", title="Costing Fundamentals",
                  covers=["Costing essentials", "Enter costing", "Costing maintenance", "Common costing scenarios"],
                  lessons=["costing-fundamentals", "enter-edit-costing"]),
             dict(slug="document-records", title="Document Records & Audit Requirements",
                  covers=["Add a document record", "Required documentation by transaction", "Payroll audit requirements",
                          "Recordkeeping best practices"],
                  lessons=["add-document-record", "what-to-attach"]),
             dict(slug="reporting-fundamentals", title="Reporting Fundamentals",
                  covers=["BI reporting overview", "Departmental Playbook", "Running standard reports", "Basic analytics and reporting tools"],
                  lessons=["bi-intro-playbook"]),
             dict(slug="advanced-reporting", title="Advanced Reporting",
                  covers=["Reporting 201", "Reporting 301", "Advanced report creation", "Data analysis and report interpretation"],
                  lessons=["reporting-201", "reporting-301"]),
         ]),
]

MODULES = [m for s in SECTIONS for m in s["modules"]]
for i, s in enumerate(SECTIONS, 1):
    s["no"] = f"{i:02d}"
    for m in s["modules"]:
        m["section"] = s
        m["slugs"] = [x for x in m["lessons"] if isinstance(x, str)]

# old landing topic ids (assessment questions, saved links) to the new section ids
OLD_TOPIC = {"start": "foundations", "recruiting": "hiring", "payroll": "payroll", "positions": "changes",
             "leave": "leave", "costing": "records", "students": "populations", "records": "records"}


def apply(courses):
    by = {c["slug"]: c for c in courses}
    seen = set()
    for m in MODULES:
        for n, sl in enumerate(m["slugs"], 1):
            c = by[sl]                     # KeyError means a lesson names a course that does not exist
            assert sl not in seen, f"{sl} is in two modules"; seen.add(sl)
            s = m["section"]
            c.setdefault("topic_orig", c["topic"])   # owners default by the old topic (governance.py)
            c["topic"], c["topic_label"] = s["id"], s["title"]
            c["module"] = m
    missing = [c["slug"] for c in courses if c["slug"] not in seen]
    assert not missing, f"courses in no module: {missing}"
    courses.sort(key=lambda c: ORDER[c["slug"]])   # course order (Lesson n of m, the Playbook) follows the modules
    return courses

ORDER = {sl: i for i, sl in enumerate(sl for m in MODULES for sl in m["slugs"])}
