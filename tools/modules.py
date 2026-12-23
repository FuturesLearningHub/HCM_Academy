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
                          "VU Payroll Calendar"],
                  lessons=["what-is-an-hcm", "shared-calendar"]),
             dict(slug="oracle-foundations", title="Oracle Foundations & Data Integrity",
                  covers=["Oracle HCM structure", "Person records", "System person types", "Work relationships", "Assignments",
                          "Jobs and positions", "Effective dating", "Finding a person", "Reading the employee record", "Approval workflows"],
                  lessons=["hcm-structure", "quick-actions-person-info"]),
             dict(slug="compliance-classification", title="Compliance & Worker Classification",
                  covers=["FERPA", "Worker types", "Independent contractor considerations",
                          "Background check requirements", "Employment eligibility requirements"],
                  lessons=["ferpa-for-staff", "i9-background-by-worker-type"]),   # Confidentiality and Secure Access Agreement removed (course owner, Dec 16, 2026)
         ]),
    dict(id="hiring", short="Hiring & Positions", title="Hiring & Position Management",
         blurb="Everything that fills a role: job architecture, the compensation memo, the position, the requisition, background checks, and the hire.",
         modules=[
             dict(slug="job-architecture-positions", title="Job Architecture & Position Foundations",
                  covers=["Job Architecture overview", "Career structure and levels", "Jobs versus positions",
                          "How Job Architecture supports hiring and talent processes"],
                  lessons=["job-architecture", "job-architecture-oracle"]),
             dict(slug="position-management", title="Position Management",
                  covers=["The hiring process from start to finish", "Compensation Memo process", "Create a position", "Update a position",
                          "Position governance and best practices"],
                  lessons=["hire-staff",   # the overview of the whole hire, right after Job Architecture Part 2 (course owner, Dec 23, 2026)
                           "compensation-memo", "create-position", "update-position"]),
             dict(slug="recruiting-setup", title="Recruiting & Hiring Setup",
                  covers=["Create a requisition", "Recruiting workflow overview", "Background check setup",
                          "Hiring approvals and documentation requirements"],
                  lessons=["create-requisition", "background-checks"]),
             dict(slug="hire-rehire", title="Hire & Rehire Employees",
                  covers=["Pending workers", "Convert pending worker", "Rehire processing",
                          "New hire validation requirements"],
                  lessons=["convert-pending-worker", "rehire-eligibility"]),
         ]),
    dict(id="populations", short="Special Populations", title="Special Employee Populations",
         blurb="Students, faculty and academic appointments, non-workers, interns, union workers, people with more than one assignment, and executive and external searches.",
         modules=[
             dict(slug="student-employment", title="Student Employment",
                  covers=["Student hiring process", "Student workers", "Student expense-only appointments", "Service free stipends"],
                  lessons=["student-hiring-process", "student-workers",
                           "student-expense-only",
                           "service-free-stipend"]),
             dict(slug="faculty-appointments", title="Faculty & Academic Appointments",
                  covers=["Faculty positions", "Faculty hiring process", "Faculty transactions", "Emeritus appointments", "FERDC appointments",
                          "Faculty assignment changes"],
                  lessons=["create-position-faculty",   # new course from an HCM recording; Hire a faculty member step 1 points here (Dec 16, 2026)
                           "hire-faculty",   # covers the faculty Oracle transactions and approvals, so that coming-soon topic was folded in (Dec 16, 2026)
                           "early-faculty-hire",
                           "ferdc", "emeritus",
                           "student-faculty-changes"]),
             dict(slug="nonworkers-interns", title="Non-Workers, Interns, & Special Worker Types",
                  covers=["Non-workers", "Paid and unpaid interns", "Union workers", "Special population hiring considerations"],
                  lessons=["hire-non-worker", "hire-interns",
                           "union-employees"]),
             dict(slug="multiple-assignments", title="Multiple Assignments & Work Relationships",
                  covers=["Add assignment versus add work relationship", "Multiple assignments", "Assignment structure considerations",
                          "Oracle transaction impacts"],
                  lessons=["add-assignment"]),
             dict(slug="external-executive-search", title="External & Executive Search",
                  covers=["When the external search process applies", "Engaging internal TA first", "The three sourcing models",
                          "Requisition assignment and the three gates"],
                  lessons=["executive-search"]),   # moved from Hiring & Positions (course owner, Dec 23, 2026)
         ]),
    dict(id="payroll", short="Payroll & Comp", title="Payroll & Compensation",
         blurb="Your part in payroll: the payroll calendar and cutoffs, UKG time cards, and off-cycle and watch list requests. Then individual compensation: one-time payments, supplements, and grossed-up payments.",
         modules=[
             dict(slug="payroll-timekeeping", title="Payroll & Timekeeping Fundamentals",
                  covers=["Payroll essentials", "Payroll cadence", "UKG time cards", "Time card corrections", "Time-off considerations",
                          "Common payroll errors", "Off-cycle payments and watch list requests"],
                  lessons=["hcm-role-in-payroll", "ukg-time-cards",
                           "payroll-cadence-by-state",   # built Dec 21, 2026, restructured from the course owner's review (tools/payroll_cadence_dec21.py)
                           "off-cycle-payment"]),   # moved from Individual Compensation (Dec 21, 2026, course owner); last, so its SCORM file stays 04-4
             dict(slug="individual-compensation", title="Individual Compensation",
                  covers=["Additional compensation: one-time payments, staff supplements, grossed-up (net) payments, ABBR, taxable items",
                          "Documentation requirements"],
                  lessons=["additional-compensation"]),
         ]),
    dict(id="changes", short="Employee Changes", title="Employee Changes",
         blurb="Changing an assignment, hours, salary, or manager; promotions and transfers; and separations and offboarding.",
         modules=[
             dict(slug="assignment-management", title="Assignment Management",
                  covers=["Change assignment", "Change working hours", "Direct reports updates", "Assignment maintenance best practices"],
                  lessons=["change-assignment", "change-working-hours", "direct-reports"]),
             dict(slug="promotions-transfers-salary", title="Promotions, Transfers, & Salary Changes",
                  covers=["Change salary", "Promotions and transfers: email PEBC for clearance", "Related approval requirements"],
                  lessons=["change-salary", "promotions-transfers"]),
             dict(slug="separations-offboarding", title="Separations & Offboarding",
                  covers=["Voluntary termination", "Involuntary termination", "Reduction in force (RIF)",
                          "End assignment versus terminate employment", "Offboarding requirements", "Multiple assignment separation scenarios"],
                  lessons=["voluntary-termination", "involuntary-termination", "reduction-in-force", "end-assignment-vs-terminate",
                           "offboarding-requirements"]),
         ]),
    dict(id="leave", short="Leave", title="Leave Administration",
         blurb="Who is eligible for benefits and PTO, recording time away and leaves of absence in Oracle, and how FLSA status changes the way a leave is processed.",
         modules=[
             dict(slug="benefits-pto-module", title="Benefits & PTO Eligibility",   # new (course owner, Dec 23, 2026)
                  covers=["Who is fully or partially benefits eligible", "Who gets PTO and holidays", "FMLA eligibility",
                          "Benefits while on leave"],
                  lessons=["benefits-pto-eligibility"]),
             dict(slug="leave-fundamentals", title="Leave Administration Fundamentals",
                  covers=["Leave status updates", "Leave workflows within Oracle", "Continuous leave processing",
                          "Intermittent leave processing", "FMLA absence administration"],
                  lessons=["leave-status-updates", "leave-workflows", "fmla-tmla-transactions"]),
             dict(slug="absence-records-module", title="Managing Employee Absence Records",
                  covers=["Absence records for a leave covered by PTO, short-term disability, and paid parental leave",
                          "Unpaid leave during short-term disability", "Paid parental leave hours", "FMLA hours"],
                  lessons=["absence-records"]),
             dict(slug="leave-by-employee-type", title="Leave Processing by Employee Type",
                  covers=["Exempt versus non-exempt leave processing", "Exempt time off",
                          "Employee type considerations for leave administration"],
                  lessons=["non-exempt-leave", "exempt-time-off"]),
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
