"""What to attach follows the Payroll-Impacting Documentation Requirements one-pager (Dec 21, 2026). Runs last.

The one-pager: one document, two required locations. 1) Attach the approved documentation in the transaction's
Comments and attachments section before submitting. 2) Load the same approved documentation to the employee's
Document Records (Our Workforce > Show More > Document Records > Document Records; select Add, then upload) for
retention in the personnel file. Both locations are required; attaching to the transaction does not replace
Document Records.

The video was rebuilt in that order. The in-transaction Document Records steps, "flows into Document Records once
approved", "Not there yet?" and the Oracle 26D note (from the Dec 17 recording) are gone: the one-pager does not
mention them, and the course owner said to follow it.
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
    {"t": "Comments and Attachments: attach the approved document before you submit.",
     "d": "Continue to Comments and Attachments. Say what is changing and why, and attach the approved document. "
          "Attach it here, before you submit the transaction."},
    {"t": "Select Submit. That is the first location.",
     "d": "Select Submit. The document is attached to the transaction: that is the first of the two required locations."},
    {"t": "Second location: Our Workforce > Show More > Document Records > Document Records. Find the person.",
     "d": "Load the same approved document to the employee's Document Records, for retention in the personnel file. "
          "Under Our Workforce, select Show More. Under Document Records, select Document Records, and find the person."},
    {"t": "Select Add, then upload the same approved document.",
     "d": "Select Add and choose the document type. Letters about pay are Compensation Letters. Then upload the same "
          "approved document.",
     "sub": ["See Add a document record for the naming convention for each document type.",
             "Leave and accommodation records are stored outside Oracle Document Records."]},
    {"t": "Name it, enter the From Date and Issued On, and select Add. Both locations are required.",
     "d": "Name it with the naming convention, for example Annual Increase Letter. Enter the From Date and the Issued "
          "On date, and select Add. Both locations are required. Attaching to the transaction does not replace "
          "Document Records."},
    {"t": "Every other transaction: use the table. To confirm? Ask your FUM or PCB consultant first.",
     "d": "The table lists the document each course names, by category, and its status today. When it says To confirm, "
          "ask your FUM (financial unit manager) or your PCB consultant before you submit, and tell the course owner "
          "what you learn."},
]

WATCH_ADD = ("Attach it in Comments and Attachments before you submit, then load the same document to Document "
             "Records. Attaching to the transaction does not replace Document Records.")

NOTES = {SLUG: ("Follows the Payroll-Impacting Documentation Requirements one-pager, in its order: attach the approved "
                "document in Comments and Attachments before you submit, then load the same document to the "
                "employee's Document Records from Our Workforce > Show More > Document Records. New video and job aid "
                "images. Removed the Document Records steps inside the transaction, the 26D note, and \"flows into "
                "Document Records once approved\". The one-pager is the process document.")}


def apply(COURSES, VERIFY):
    c = next(x for x in COURSES if x["slug"] == SLUG)
    assert len(c["steps"]) == 14, len(c["steps"])
    c["steps"] = [dict(s) for s in STEPS]
    c.pop("notice", None)
    c["files"] = [PDF]
    c["watch"] = [w for w in c["watch"] if "only when the transaction is approved" not in w] + [WATCH_ADD]
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=s["t"], d=s["d"], img=f"step-{i:02d}.jpg", **({"sub": list(s["sub"])} if s.get("sub") else {}))
                      for i, s in enumerate(c["steps"], 1)]
    VERIFY[SLUG] = [v for v in VERIFY.get(SLUG, []) if "26D" not in v and "flows into Document Records" not in v]
