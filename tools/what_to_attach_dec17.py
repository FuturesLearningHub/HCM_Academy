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

# The steps mirror the video: a walkthrough of Change Salary in Oracle, after the HCM recording.
STEPS = [
    {"t": "Under Our Workforce, select Show More, then Change Salary.",
     "d": "Under Our Workforce, select Show More. Under Compensation, select Change Salary. This example uses Change "
          "Salary because it is a payroll-impacting transaction. Have the final, signed copy ready before you start.",
     "sub": [PAYROLL_SUB]},
    {"t": "Search for the person and select them.",
     "d": "Search by name or person number, and select the person."},
    {"t": "When and Why: the start date, the action Change Salary, and the reason.",
     "d": "Enter the date the salary change starts. For the action, choose Change Salary. Then choose the reason, for "
          "example Pay Increase - Annual Increase, and select Continue."},
    {"t": "Salary Details: enter the new salary amount, then Continue.",
     "d": "Enter the new salary amount. Oracle calculates the adjustment and the new annual salary. Select Continue."},
    {"t": "Document Records: select Add, choose Compensation Letters, and drag and drop the file.",
     "d": "Select Add and choose the document type. Letters about pay are Compensation Letters. Then drag and drop "
          "the final, signed letter. Document records hold final, signed copies only.",
     "sub": ["See Add a document record for the naming convention for each document type.",
             "Leave and accommodation records are stored outside Oracle Document Records."]},
    {"t": "Name it, enter the From Date and Issued On, and select Add.",
     "d": "Name it with the naming convention, for example Annual Increase. Enter the From Date and the Issued On "
          "date, add comments if needed, and select Add. The document is now part of the transaction."},
    {"t": "Comments and Attachments: say what is changing and why, and attach the same document.",
     "d": "Say what is changing and why, and attach the same document, so the people reviewing the approval can see "
          "it in both places.",
     "sub": [NOTICE[1],
             "So you don't load it again from Our Workforce > Document Records."]},
    {"t": "Select Submit. The document flows into Document Records once approved.",
     "d": "Once the transaction is approved, and only if it is approved, the document flows into the employee's "
          "Document Records. After approval, check that it shows on the employee's Document Records list."},
]

# How to read the table: what used to be steps 2 and 7, now beside the table.
READ_TABLE = ("Find your transaction in the table below. It groups transactions by category, with pay and payroll "
              "changes first. Status: Required means the course says you need it; Attach means attach or file it; "
              "If finance asks means your finance approver decides; To confirm means no document is named yet, so ask "
              "your FUM (financial unit manager) or your PCB consultant before you submit, and tell the course owner "
              "what you learn.")

WATCH_ADD = ("The document reaches Document Records only when the transaction is approved. If it's sent back, "
             "fix it and resubmit with the document still attached.")

QUIZ_PAY = {
    "q": "You submit a salary change for a VU Annual Salary Basis employee. Where does the signed letter go?",
    "o": ["Attached in Comments and Attachments only, with no document type",
          "In the transaction's Document Records section, and attached in Comments and Attachments",
          "Loaded to Document Records from Our Workforce after the change is approved"],
    "a": 1,
    "why": "Add it in the transaction's Document Records section and attach the same document in Comments and "
           "Attachments. It flows into the employee's Document Records once the transaction is approved.",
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
        "Create a Student Expense Only work relationship"]),
    ("Assignments, moves, and faculty status", [
        "Add an assignment (second job)", "Student and faculty assignment changes", "Transfer or promotion",
        "Set up FERDC", "Move from FERDC to Emeritus"]),
    ("Leave", ["FMLA or TMLA absence"]),
    ("Separations", [
        "Voluntary termination", "Involuntary termination (misconduct)", "Reduction in force",
        "End an assignment (more than one assignment)"]),
]

# Pay rows: the document now goes in the transaction, and loads to Document Records on approval.
REWORD = [(", attached and loaded to Document Records", ", added to the transaction"),
          ("; if pay changes, attached and loaded to Document Records", "; if pay changes, added to the transaction")]

NOTES = {SLUG: ("Follows the new document attachment process for payroll changes (HCM recording, shown on Change "
                "Salary): add the document in the transaction's Document Records section and attach the same "
                "document in Comments and Attachments; it flows into Document Records once approved. Adds the "
                "Oracle 26D note and the process document (PDF). The table is grouped by category, pay and "
                "payroll changes first.")}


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
    c["steps"] = [dict(x) for x in STEPS]
    c["steps_title"] = "Attach the document to a payroll change, step by step"
    c["intro"] = list(c["intro"]) + [READ_TABLE]
    c["video"] = dict(c["video"], kind="sim", title="Attach the document to a payroll change")
    c["notice"] = NOTICE
    c["files"] = [PDF]
    c["sources"] = list(c.get("sources", [])) + ['HCM recording, "Example of New Document Attachment Process for Payroll Changes" (Dec 17, 2026)']
    c["watch"] = list(c["watch"]) + [WATCH_ADD]
    qi = next(i for i, q in enumerate(c["quiz"]) if "Where does the approved document go" in q["q"])
    c["quiz"][qi] = QUIZ_PAY
    # job aid rows mirror the steps; one still per step, from the re-rendered video
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=s["t"], d=s["d"], img=f"step-{i:02d}.jpg", **({"sub": list(s["sub"])} if s.get("sub") else {}))
                      for i, s in enumerate(c["steps"], 1)]
    VERIFY[SLUG] = [v for v in VERIFY.get(SLUG, []) if "Document Records" not in v] + [
        "whether every pay transaction without its own Document Records section (Add additional compensation, "
        "Change working hours) loads its Comments and Attachments document to Document Records after 26D"]


def regroup_table(COURSES):
    """After course_content rebuilds the What to attach rows from governance: group them by category, pay first."""
    c = next(x for x in COURSES if x["slug"] == SLUG)
    c["table"]["rows"] = regroup(c["table"]["rows"])
    c["table"]["title"] = "What to attach, by category (draft)"
