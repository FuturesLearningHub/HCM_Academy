"""What to attach, Dec 21, 2026. Runs last.

Follows the Dec 17 recording with the course owner and their notes on the Dec 21 draft:
- The document goes in two places, and both are loaded at the same time, inside the transaction: the transaction's
  Document Records section and Comments and Attachments.
- Adding it in the transaction's Document Records section replaces the old separate upload to the employee's
  Document Records. Easier than before, and the course says so.
- It applies to any payroll-impacting transaction, not only Change Salary. The video clicks through one Change
  Salary example, says it is only one example, and makes the Document Records and Comments and Attachments
  sections the main content.
- Only once the transaction is approved does the document flow into the employee's Document Records. If it is
  rejected, it does not. The employee's Document Records page is shown only as where to find it afterward.
"""

CHANGED_ON = "Dec 21, 2026"
SLUG = "what-to-attach"

PDF = ("Payroll-Impacting Documentation Requirements (PDF)", "Payroll_Impacting_Documentation_Requirements.pdf")

# The steps mirror the re-rendered video, one per caption.
STEPS = [
    {"t": "A document is required whenever a change affects pay or the payroll schedule.",
     "d": "Supporting documentation is required whenever a transaction changes an employee's pay or payroll schedule.",
     "sub": ["Compensation: an increase or decrease in salary or hourly rate.",
             "Additional pay: one-time or recurring additional compensation.",
             "Payroll frequency: weekly, biweekly, semi-monthly, monthly, or other changes.",
             "Payroll basis: VU Hourly Salary Basis, VU Annual Salary Basis, VU Semimonthly Salary Basis (effective "
                    "1/1/27), or other basis changes.",
             "Other pay impacts: retroactive changes or updates affecting amount or timing."]},
    {"t": "It must support the approved amount, effective date, and details. Approvals first.",
     "d": "The document must support the approved amount, the effective date, and the transaction details you enter "
          "in Oracle. Get the required approvals before you submit. Use the final, signed copy; a draft is not the record."},
    {"t": "New and easier: add it in the transaction, in Document Records and in Comments and Attachments.",
     "d": "Every payroll transaction now has its own Document Records section. Add the document there, and attach it in "
          "Comments and Attachments, all inside the transaction. You no longer go back to the employee's Document "
          "Records afterward to upload it again: adding it within the transaction replaces that step."},
    {"t": "Any payroll-impacting transaction. See the guide in this module for when it is required.",
     "d": "This applies to any payroll-impacting transaction, not just one. Whatever you submit, if it changes pay or the "
          "payroll schedule, these are the requirements. To see when a document is required, use the "
          "Payroll-Impacting Documentation Requirements guide in this module."},
    {"t": "One example: Change Salary. Many transactions need a document. Start it, find the person, make your changes.",
     "d": "This example uses Change Salary, just one of the many transactions that need a supporting document. Start "
          "the transaction, find the person, and make your changes as you normally would. The document steps that "
          "follow are the same in any payroll-impacting transaction."},
    {"t": "New: the transaction has a Document Records section. Select Add, choose the type, and drag and drop the file.",
     "d": "In the transaction's Document Records section, select Add and choose your document type, just as you would "
          "when adding a document to the employee's Document Records. For a pay letter, that's Compensation Letters. "
          "Then drag and drop the document.",
     "sub": ["See Add a document record for the naming convention for each document type.",
             "Leave and accommodation records are stored outside Oracle Document Records."]},
    {"t": "Name it, enter the From Date and Issued On, add comments if needed, and select Add. It is now part of the transaction.",
     "d": "Name the document using the naming convention, for example Salary Increase Letter. Enter the From Date and "
          "the Issued On date, and add comments if you need them in Document Records afterward. Select Add. The "
          "document is now part of the transaction itself."},
    {"t": "Comments and Attachments: your comments, and the same document, so approvers see it in both places.",
     "d": "Continue to Comments and Attachments. Enter your regular comments and attach the same document, so the team "
          "reviewing the approval can see it in both places."},
    {"t": "Select Submit. Only once approved does it flow into Document Records. If rejected, it does not.",
     "d": "Select Submit. Once the transaction is approved, and only if it's approved, the document flows into the "
          "employee's Document Records. If the transaction is rejected, it won't appear there."},
    {"t": "After approval, find it: Our Workforce > Show More > Document Records. Nothing to upload.",
     "d": "After approval, find the document under Our Workforce > Show More > Document Records: search for the "
          "person. There's nothing to upload."},
    {"t": "Every other transaction: use the table. To confirm? Ask your FUM or PCB consultant first.",
     "d": "The table lists the document each course names, by category, and its status today. When it says To confirm, "
          "ask your FUM (financial unit manager) or your PCB consultant before you submit, and tell the course owner "
          "what you learn."},
]

NOTICE = ("New: add it in the transaction",
          "Every payroll transaction now has a Document Records section. Add the document there and in Comments and "
          "Attachments. Once approved, Oracle files it in the employee's Document Records; there's no separate upload.")

INTRO0 = ("Supporting documentation is required whenever a transaction changes an employee's pay or payroll schedule. "
          "The document must support the approved amount, effective date, and transaction details entered in Oracle. "
          "Required approvals must be obtained before submission. It goes in two places, loaded at the same time inside "
          "the transaction: the transaction's Document Records section and Comments and Attachments.")

WATCH0 = ("A change to pay or the payroll schedule needs a supporting document, in any payroll-impacting transaction. "
          "Add it in the transaction: Document Records and Comments and Attachments.")

QUIZ_PAY = {
    "q": "You submit a payroll-impacting transaction with a signed letter. Where does the letter go?",
    "o": ["In Comments and Attachments, then a separate upload to the employee's Document Records",
          "In the transaction's Document Records section and in Comments and Attachments; Oracle files it in Document "
          "Records once approved",
          "Only in the employee's Document Records"],
    "a": 1,
    "why": "Both places are inside the transaction: its Document Records section and Comments and Attachments. Once the "
           "transaction is approved, and only then, the document flows into the employee's Document Records. Adding it "
           "in the transaction replaces the separate upload.",
}

# pay rows of the table: both places are inside the transaction
REWORD = [(", attached to the transaction and loaded to Document Records", ", added in the transaction (Document Records and Comments and Attachments)")]

WATCH_ADD = ("The document reaches the employee's Document Records only if the transaction is approved. If it's "
             "rejected, it won't appear there.")

NOTES = {SLUG: ("Follows the Dec 17 recording and the course owner's notes. New and easier: every payroll transaction "
                "has a Document Records section; add the document there and in Comments and Attachments, both inside "
                "the transaction, with no separate upload afterward. Once approved, and only if approved, it flows into "
                "the employee's Document Records. Applies to any payroll-impacting transaction, not only Change Salary. "
                "New video, job aid images, and check.")}


def apply(COURSES, VERIFY):
    c = next(x for x in COURSES if x["slug"] == SLUG)
    assert len(c["steps"]) == 14, len(c["steps"])
    c["steps"] = [dict(s) for s in STEPS]
    c["notice"] = NOTICE
    c["intro"] = [INTRO0] + list(c["intro"][1:])
    c["files"] = [PDF]
    c["watch"] = [WATCH0] + [w for w in c["watch"][1:] if "only when the transaction is approved" not in w] + [WATCH_ADD]
    qi = next(i for i, q in enumerate(c["quiz"]) if "VU Annual Salary Basis employee" in q["q"])
    c["quiz"][qi] = QUIZ_PAY
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=s["t"], d=s["d"], img=f"step-{i:02d}.jpg", **({"sub": list(s["sub"])} if s.get("sub") else {}))
                      for i, s in enumerate(c["steps"], 1)]
    VERIFY[SLUG] = [v for v in VERIFY.get(SLUG, []) if "26D" not in v and "flows into Document Records" not in v]


def reword_table(COURSES):
    """After the table is regrouped: pay rows say the document is attached once and Oracle files it."""
    c = next(x for x in COURSES if x["slug"] == SLUG)
    for r in c["table"]["rows"]:
        if len(r) == 3:
            for a, b in REWORD:
                r[1] = r[1].replace(a, b)
