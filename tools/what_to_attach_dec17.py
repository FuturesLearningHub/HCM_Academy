"""What to attach: the new document attachment process for payroll changes (Dec 17, 2026).

Source: the HCM recording "Example of New Document Attachment Process for Payroll Changes" (PDF and video), shown on
Change Salary. In the transaction's Document Records section you select Add, choose the document type, drag and drop
the file, name it, enter From Date and Issued On, and select Add. Then you attach the same document in Comments and
Attachments so the approvers see it. Once the transaction is approved, and only then, the document flows into the
employee's Document Records. Course owner's note: following the Oracle 26D update, attachments added to transactions
load into Document Records.

The table is regrouped by category, with pay and payroll changes first. Every row of the earlier table is kept.
"""

CHANGED_ON = "Dec 17, 2026"
SLUG = "what-to-attach"

NOTICE = ("Oracle 26D update",
          "Following the Oracle 26D update, the system will now take attachments added to transactions and load them "
          "into document records.")

PDF = ("Example of New Document Attachment Process for Payroll Changes (PDF)",
       "New_Document_Attachment_Process_Payroll_Changes.pdf")

PAYROLL_SUB = ("A change is payroll-impacting when it changes salary or hourly rate, adds one-time or recurring pay, "
               "changes the payroll frequency or the salary basis (VU Hourly or VU Annual Salary Basis), or changes the "
               "amount or timing of pay after the fact (retro).")

# The standard: "Payroll-Impacting Documentation Requirements" (HCM process update, one page).
STANDARD = ("Supporting documentation is required whenever a transaction changes an employee's pay or payroll schedule. "
            "The document must support the approved amount, effective date, and transaction details entered in Oracle. "
            "Required approvals must be obtained before submission. One document, two required locations: attach it to "
            "the transaction, and load the same document to the employee's Document Records.")

# The steps mirror the video: the standard on cards, a walkthrough of Change Salary in Oracle (after the HCM
# recording), loading Document Records, then the table for every other transaction.
STEPS = [
    {"t": "A document is required whenever a change affects pay or the payroll schedule.",
     "d": "Supporting documentation is required whenever a transaction changes an employee's pay or payroll schedule.",
     "sub": ["Compensation: an increase or decrease in salary or hourly rate.",
             "Additional pay: one-time or recurring additional compensation.",
             "Payroll frequency: weekly, biweekly, semi-monthly, monthly, or other changes.",
             "Payroll basis: VU Hourly Salary Basis, VU Annual Salary Basis, or other basis changes.",
             "Other pay impacts: retroactive changes or updates affecting amount or timing."]},
    {"t": "It must support the approved amount, effective date, and details. Approvals first.",
     "d": "The document must support the approved amount, the effective date, and the transaction details you enter "
          "in Oracle. Get the required approvals before you submit. Use the final, signed copy; a draft is not the record."},
    {"t": "One document, two locations: the transaction and Document Records.",
     "d": "Attach it to the transaction, in Comments and Attachments. Then load the same document to the employee's "
          "Document Records. Both locations are required. Attaching to the transaction does not replace Document Records."},
    {"t": "Under Our Workforce, select Show More, then Change Salary.",
     "d": "Under Our Workforce, select Show More. Under Compensation, select Change Salary. This example uses Change "
          "Salary because it is a payroll-impacting transaction."},
    {"t": "Search for the person and select them.",
     "d": "Search by name or person number, and select the person."},
    {"t": "When and Why: the start date, the action Change Salary, and the reason.",
     "d": "Enter the date the salary change starts. For the action, choose Change Salary. Then choose the reason, for "
          "example Pay Increase - Annual Increase, and select Continue."},
    {"t": "Salary Details: choose the salary basis, enter the new salary amount, then Continue.",
     "d": "Choose the salary basis, for example VU Annual Salary Basis. Enter the new salary amount. Oracle calculates "
          "the adjustment and the new annual salary. Select Continue."},
    {"t": "Document Records: select Add, choose Compensation Letters, and drag and drop the file.",
     "d": "Select Add and choose the document type. Letters about pay are Compensation Letters. Then drag and drop "
          "the final, signed letter.",
     "sub": ["See Add a document record for the naming convention for each document type.",
             "Leave and accommodation records are stored outside Oracle Document Records."]},
    {"t": "Name it, enter the From Date and Issued On, and select Add.",
     "d": "Name it with the naming convention, for example Annual Increase. Enter the From Date and the Issued On "
          "date, add comments if needed, and select Add. The document is now part of the transaction."},
    {"t": "Comments and Attachments: say what is changing and why, and attach the same document.",
     "d": "Say what is changing and why, and attach the same document, so the people reviewing the approval can see "
          "it in both places.",
     "sub": [NOTICE[1]]},
    {"t": "Select Submit. The document flows into Document Records once approved.",
     "d": "Once the transaction is approved, and only if it is approved, the document flows into the employee's "
          "Document Records."},
    {"t": "Then check Document Records: Our Workforce, Show More, Document Records, and find the person.",
     "d": "Under Our Workforce, select Show More. Under Document Records, select Document Records, and find the person."},
    {"t": "Not there yet? Select Add and upload the same approved document. Both locations are required.",
     "d": "If the approved document is not there yet, select Add. Choose the document type, upload the same document, "
          "name it, enter the dates, and select Add. Attaching to the transaction does not replace Document Records."},
    {"t": "Every other transaction: use the table. To confirm? Ask your FUM or PCB consultant first.",
     "d": "The table lists the document each course names, by category, and its status today. When it says To confirm, "
          "ask your FUM (financial unit manager) or your PCB consultant before you submit, and tell the course owner "
          "what you learn."},
]

INTRO = [STANDARD,
         "For every other transaction, the table below lists what each course says about documents. Where a course does "
         "not name a document yet, the table says To confirm, and the owner for that area will confirm what is required."]

WATCH = ["A change to pay or the payroll schedule needs a supporting document, in both locations: the transaction and "
         "Document Records.",
         "File final, signed copies that match the approved amount, effective date, and details you enter in Oracle.",
         "Get the required approvals before you submit."]

WATCH_ADD = ("The document reaches Document Records only when the transaction is approved. If it's sent back, "
             "fix it and resubmit with the document still attached.")

QUIZ_PAY = {
    "q": "You submit a salary change for a VU Annual Salary Basis employee. Where does the signed letter go?",
    "o": ["Attached in Comments and Attachments only",
          "Attached to the transaction in Comments and Attachments, and in the employee's Document Records",
          "In the employee's Document Records only"],
    "a": 1,
    "why": "Both locations are required. Attach it in Comments and Attachments, and load the same document to the "
           "employee's Document Records. Attaching to the transaction does not replace Document Records.",
}

# Categories, pay and payroll first. Every transaction in the earlier table has to land in one of them.
CATEGORIES = [
    ("Pay and payroll changes", [
        "Change salary", "Add additional compensation", "Change Assignment", "Change working hours",
        "Hire before the start date", "Request an off-cycle payment or a watch list item",
        "Approve a time card", "Enter PTO on a time card"]),
    ("Costing", ["Enter costing for a person", "Change existing costing"]),
    ("Positions and requisitions", [
        "Create a position", "Update a position (including a reclassification)", "Create a requisition",
        "Create a position for a faculty member"]),
    ("Hiring", [
        "Convert a pending worker (hire)", "Hire a faculty member", "Create Work Relationship for an intern",
        "Create a Student Expense Only work relationship",
        "Add a service free stipend assignment"]),
    ("Assignments, moves, and faculty status", [
        "Add an assignment (second job)", "Student and faculty assignment changes", "Transfer or promotion",
        "Set up FERDC", "Move from FERDC to Emeritus"]),
    ("Leave", ["FMLA or TMLA absence"]),
    ("Separations", [
        "Voluntary termination", "Involuntary termination (misconduct)", "Reduction in force",
        "End an assignment (more than one assignment)"]),
]

# Pay rows: both required locations, after the Payroll-Impacting Documentation Requirements one-pager.
REWORD = [(", attached and loaded to Document Records", ", attached to the transaction and loaded to Document Records"),
          ("; if pay changes, attached and loaded to Document Records", "; if pay changes, attached to the transaction and loaded to Document Records")]

NOTES = {SLUG: ("Follows the Payroll-Impacting Documentation Requirements one-pager: a document is required whenever a "
                "change affects pay or the payroll schedule, it must support the approved amount, effective date, and "
                "details, and it goes in both locations, the transaction and Document Records. The Oracle steps follow "
                "the HCM recording on Change Salary. Adds the Oracle 26D note and the process document (PDF). The table "
                "is grouped by category, pay and payroll changes first.")}


def regroup(rows):
    by_tx = {}
    for r in rows:
        assert len(r) == 3, r
        by_tx.setdefault(r[0], []).append(r)
    out, used = [], set()
    for cat, txs in CATEGORIES:
        out.append([cat])
        for tx in txs:
            assert tx in by_tx, f"What to attach: {tx!r} is not in the table"
            for r in by_tx[tx]:
                d = r[1]
                for a, b in REWORD:
                    d = d.replace(a, b)
                out.append([r[0], d, r[2]])
            used.add(tx)
    left = set(by_tx) - used
    assert not left, f"What to attach: rows with no category: {sorted(left)}"
    return out


def apply(COURSES, VERIFY):
    c = next(x for x in COURSES if x["slug"] == SLUG)
    assert len(c["steps"]) == 6, len(c["steps"])
    c["steps"] = [dict(s) for s in STEPS]
    c["intro"] = list(INTRO)
    c["video"] = dict(c["video"], kind="sim")
    c["notice"] = NOTICE
    c["files"] = [PDF]
    c["sources"] = list(c.get("sources", [])) + ['HCM process update, "Payroll-Impacting Documentation Requirements"', 'HCM recording, "Example of New Document Attachment Process for Payroll Changes" (Dec 17, 2026)']
    c["watch"] = WATCH + [WATCH_ADD]
    qi = next(i for i, q in enumerate(c["quiz"]) if "Where does the approved document go" in q["q"])
    c["quiz"][qi] = QUIZ_PAY
    # job aid rows mirror the steps; one still per step, from the re-rendered video
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=s["t"], d=s["d"], img=f"step-{i:02d}.jpg", **({"sub": list(s["sub"])} if s.get("sub") else {}))
                      for i, s in enumerate(c["steps"], 1)]
    VERIFY[SLUG] = [v for v in VERIFY.get(SLUG, []) if "Document Records" not in v] + [
        "whether every pay transaction without its own Document Records section (Add additional compensation, "
        "Change working hours) loads its Comments and Attachments document to Document Records after 26D",
        "whether a document that flows into Document Records on approval still needs adding from Our Workforce > "
        "Document Records (the one-pager says both locations are required)"]


def regroup_table(COURSES):
    """After course_content rebuilds the What to attach rows from governance: group them by category, pay first."""
    c = next(x for x in COURSES if x["slug"] == SLUG)
    c["table"]["rows"] = regroup(c["table"]["rows"])
    c["table"]["title"] = "What to attach, by category"
