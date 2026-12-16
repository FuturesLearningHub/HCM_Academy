"""Payroll-impacting documentation: one approved document, two required places (Dec 15, 2026).

Source: HCM Process Update, "Payroll-Impacting Documentation Requirements" (docs/Payroll_Impacting_Documentation_Requirements.pdf).
Supporting documentation is required whenever a transaction changes an employee's pay or payroll schedule. The same
approved document is attached to the transaction (Comments and attachments) AND loaded to the employee's Document
Records. Attaching to the transaction does not replace Document Records.

Runs after videos_dec14 and audit_dec15_g2 (it edits the final step text), then re-syncs each touched course's job aid
rows, which mirror the steps. Step counts never change, so the job aid stills still match the videos.
"""
import governance as G

CHANGED_ON = "Dec 15, 2026"

PATH = "Our Workforce > Show More > Document Records > Document Records, then Add"
STANDARD = ("Any change to pay or the payroll schedule needs one approved document in two places: attached in Comments and "
            "attachments before you submit, and loaded to the employee's Document Records. Attaching it to the transaction "
            "does not replace Document Records.")
WHAT_COUNTS = ("A change is payroll-impacting when it changes salary or hourly rate, adds one-time or recurring pay, changes "
               "the payroll frequency or the salary basis (VU Hourly or VU Annual Salary Basis), or changes the amount or "
               "timing of pay after the fact (retro).")
SUB = ("Pay change: also load the same approved document to the employee's Document Records: in the transaction's Document "
       f"Records section if it has one, otherwise {PATH}. The attachment alone is not enough.")

NOTES = {
    "change-salary": "Matched to an HCM recording of a real Change Salary: step 7 files the approved document in two places, the transaction's Document Records section (type Salary Increase) and Comments and Attachments, then you check it in the employee's Document Records. The reason table now uses Oracle's reason names, and the steps name the real fields and sections.",
    "sign-on-bonus": "The supporting document is now attached to the transaction and loaded to the employee's Document Records; filing it is required, not optional. Step 1 also shows the Employment Info route (three dots > Individual Compensation).",
    "staff-supplement": "Added the payroll documentation rule: the supporting document is also loaded to the employee's Document Records. Step 1 also shows the Employment Info route (three dots > Individual Compensation).",
    "net-one-time-stipend": "Added the payroll documentation rule: the supporting document is also loaded to the employee's Document Records. Step 1 also shows the Employment Info route (three dots > Individual Compensation).",
    "change-working-hours": "Added the payroll documentation rule for an hours and salary change: the approval is also loaded to the employee's Document Records.",
    "change-assignment": "Added the payroll documentation rule for changes to pay, payroll frequency, or salary basis.",
    "promote": "Added the payroll documentation rule: a promotion that changes pay needs the document in Document Records too.",
    "transfer-without-requisition": "Added the payroll documentation rule: a transfer that changes pay needs the document in Document Records too.",
    "hcm-role-in-payroll": "Added the payroll documentation rule: one approved document, attached and loaded to Document Records.",
    "what-to-attach": "Pay changes now need the approved document in two places, attached and in Document Records; the table and step 4 say so.",
    "add-document-record": "Now says when a document record is required: every change to pay or the payroll schedule.",
}

# slug: [(step number, field, old, new)]; field "sub+" appends a sub bullet (old is None)
STEPS = {
    "change-salary": [
        (7, "t", "File the supporting document on the personnel record.",
         "File the approved document in two places."),
        (7, "d", "Add the signed letter (for example, a retention letter) in the Document Records section of this transaction. "
                 "It uploads to the employee's document records once the transaction is approved, so you don't need a second transaction.",
         "A salary change affects pay, so the approved document (for example, a signed retention letter or the approval email) "
         "goes in two places. First, in this transaction's Document Records section, select Add: choose the document type (for "
         "example, Salary Increase), attach the document, and enter a name and the Issued On date. That files it on the "
         "employee's Document Records. Then attach the same document in Comments and Attachments (step 8). One does not replace the other."),
        (7, "sub+", None, "Document Records section: Add > Document Type (for example, Salary Increase) > attach > Name and Issued On."),
        (8, "sub+", None, "Attach the same approved document here too."),
        (9, "sub+", None, "Then check the record: Our Workforce > Show More > Document Records. The Salary Increase record shows on the employee's list."),
    ],
    "sign-on-bonus": [
        (7, "d", "Attach supporting documentation; it is required. An offer letter isn't required. You can file a signed letter as a Compensation Letters document record.",
         "Attach supporting documentation; it is required. An offer letter isn't required. Then load the same approved "
         "document to the employee's Document Records, as a Compensation Letters record. Both places are required."),
    ],
    "staff-supplement": [(12, "sub+", None, SUB)],
    "net-one-time-stipend": [(8, "sub+", None, SUB)],
    "change-working-hours": [(7, "sub+", None, SUB)],
    "change-assignment": [(11, "sub+", None, "If the change affects pay, the payroll frequency, or the salary basis: attach the approved document, "
                                             f"and load the same document to the employee's Document Records ({PATH}).")],
    "promote": [(7, "sub+", None, SUB)],
    "transfer-without-requisition": [(9, "sub+", None, SUB)],
    "what-to-attach": [
        (4, "t", "Attach it to the transaction, and file it when the course says so.",
         "Attach it to the transaction. If the change affects pay, load it to Document Records too."),
        (4, "d", "Letters about pay go on the employee's file as a Compensation Letters document record. Leave and accommodation "
                 "records are stored outside Oracle Document Records. See Add a document record for the steps and the naming convention.",
         STANDARD + " Letters about pay are filed as Compensation Letters. Leave and accommodation records are stored outside "
         "Oracle Document Records. See Add a document record for the steps and the naming convention."),
        (4, "sub+", None, WHAT_COUNTS),
        (4, "sub+", None, "Where to load it: in the transaction's own Document Records section when it has one (Change Salary does), "
                          f"otherwise {PATH}. Then check that the record shows on the employee's Document Records list."),
    ],
}

WATCH_ADD = {   # watch-outs added at the top of the list
    "change-salary": STANDARD,
    "sign-on-bonus": STANDARD,
    "staff-supplement": STANDARD,
    "net-one-time-stipend": STANDARD,
    "change-working-hours": STANDARD,
    "change-assignment": STANDARD + " " + WHAT_COUNTS,
    "promote": STANDARD,
    "transfer-without-requisition": STANDARD,
    "hcm-role-in-payroll": STANDARD + " The document must support the approved amount, effective date, and transaction details, and the required approvals come before you submit.",
    "add-document-record": "Every change to pay or the payroll schedule needs its approved document here, as well as attached to the transaction. " + WHAT_COUNTS,
}
WATCH_DROP = {  # answered by the payroll documentation update
    "change-salary": "Open item: explain when to use the supporting documents section and when to use attachments.",
}

QUIZ = {  # slug: (question text to find, new question)
    "change-salary": ("Where does the retention letter go?", {
        "q": "A signed retention letter supports a salary increase. Where does it go in the Change Salary transaction?",
        "o": ["Only in Comments and Attachments",
              "In the Document Records section (type Salary Increase) and in Comments and Attachments",
              "An email to payroll"],
        "a": 1,
        "why": "A pay change needs the approved document in both places. One does not replace the other."}),
    "what-to-attach": ("Where does a signed retention letter go?", {
        "q": "You change an employee from VU Hourly Salary Basis to VU Annual Salary Basis. Where does the approved document go?",
        "o": ["Attached to the transaction only",
              "Attached to the transaction, and loaded to the employee's Document Records",
              "Loaded to Document Records only"],
        "a": 1,
        "why": "A change to the salary basis affects pay, so the same approved document goes in both places."}),
}

INTRO_ADD = {
    "add-document-record": "Any change to pay or the payroll schedule needs its approved document here too, as well as attached to the transaction.",
}

# The "Before you submit" boxes and the What to attach table (governance.BEFORE)
BEFORE_DOCS = {
    "change-assignment": "Supporting documentation for any change to pay, payroll frequency, or salary basis, attached and loaded to Document Records",
    "change-working-hours": "The approval or agreement for the change; if pay changes, attached and loaded to Document Records",
    "promote": "Supporting documentation, if the change affects pay, attached and loaded to Document Records",
    "transfer-without-requisition": "Supporting documentation, if the change affects pay, attached and loaded to Document Records",
    "change-salary": "Supporting documentation for the new rate, such as the approval email, spreadsheet, or signed letter, attached and loaded to Document Records",
    "staff-supplement": "Supporting documentation, such as an interim pay letter, attached and loaded to Document Records",
    "sign-on-bonus": "Supporting documentation, attached and loaded to Document Records. An offer letter isn't required",
    "net-one-time-stipend": "Supporting documentation that shows the amount, the effective dates, and the reason, attached and loaded to Document Records",
}
BEFORE_CHECK = "The same approved document is attached to the transaction and loaded to the employee's Document Records."


# From the HCM recording of a real Change Salary transaction (Dec 15, 2026): Oracle's own labels and reason names.
IC_ROUTE = "Or from Employment Info: select the assignment, then the three dots (More Actions) > Individual Compensation."
RECORDING_SUBS = {   # (slug, step): sub bullets added
    ("change-salary", 1): ["From Employment Info: select the assignment, then the three dots (More Actions) > Change Salary. "
                           "The same menu has Individual Compensation, Change Working Hours, and Change Location."],
    ("change-salary", 2): ["Field: When does the salary change start?"],
    ("change-salary", 3): ["Fields: What's the action name? (Change Salary) and Why are you changing the salary? (the action reason, "
                           "shown with its code, for example Central HR Update, CENTRAL_HR_UPDATE)."],
    ("change-salary", 4): ["Change Salary has four sections, listed on the right: When and Why, Salary Details, Document Records, "
                           "and Comments and Attachments."],
    ("change-salary", 5): ["Salary Details shows the Salary Basis (for example, VU Hourly Salary Basis). Enter the Salary Amount, the "
                           "Adjustment Amount, or the Adjustment Percentage; Oracle fills in the rest, with the annual salary and the "
                           "current and proposed salary.",
                           "Hourly staff: the Salary Amount is the hourly rate (for example, 19.10 to 20.00 USD Hourly)."],
    ("sign-on-bonus", 1): [IC_ROUTE],
    ("staff-supplement", 1): [IC_ROUTE],
    ("net-one-time-stipend", 1): [IC_ROUTE],
}
REASON_ROWS = [   # change-salary reason table, with Oracle's reason names
    ["Retention", "Keeping a flight risk. The most common outside annual increases."],
    ["Reclass (Pay Decrease - Reclass for a decrease)", "Role reclassification. Also common."],
    ["Market", "Pay adjusted to market. Less common."],
    ["Counteroffer, Equity", "As named."],
    ["Central HR Update", "Catch-all that needs documentation. Used for an FTE drop, such as 1.0 to 0.75 for an accommodation."],
    ["Change to FLSA Exempt Salaried, or Change to FLSA Non-Exempt Hourly", "Status change in either direction."],
    ["Change in Work Hours", "Salary only. Change the hours too: use Change Assignment with Salary selected."],
    ["Pay Increase - Annual Increase", "Only in the annual increase process, not for off-cycle changes."],
    ["Pay Increase - Collective Bargaining", "Union increases only."],
    ["Also in the list", "Career Progression, Change in Appointment Basis (9/12), Pay Increase - Competencies, Assignment during PYS Leave. "
                         "Use one only when it fits; ask your PCB consultant if you're not sure."],
]
WATCH_SWAP = {
    "change-salary": ("Direct-hire reasons (no requisition) appear in the list. Ignore them here.",
                      "New Hire and End Assignment appear in the reason list. Don't use them for a salary change."),
}


def apply_recording(by):
    for (slug, n), subs in RECORDING_SUBS.items():
        s = by[slug]["steps"][n - 1]
        s["sub"] = (s.get("sub") or []) + subs
    t = by["change-salary"]["table"]
    assert t["rows"][0][0] == "Retention", "change-salary reason table changed"
    t["rows"] = REASON_ROWS
    for slug, (old, new) in WATCH_SWAP.items():
        w = by[slug]["watch"]; assert old in w, slug
        w[w.index(old)] = new


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    for slug in NOTES: assert slug in by, slug
    for slug, edits in STEPS.items():
        st = by[slug]["steps"]
        for n, field, old, new in edits:
            s = st[n - 1]
            if field == "sub+":
                s["sub"] = (s.get("sub") or []) + [new]
            else:
                assert s.get(field) == old, f"{slug} step {n}: {field} text not found"
                s[field] = new
    for slug, w in WATCH_ADD.items():
        by[slug]["watch"].insert(0, w)
    for slug, w in WATCH_DROP.items():
        assert w in by[slug]["watch"], f"{slug}: watch-out not found"
        by[slug]["watch"].remove(w)
    for slug, (find, new) in QUIZ.items():
        qs = by[slug]["quiz"]
        i = [k for k, q in enumerate(qs) if q["q"] == find]
        assert i, f"{slug}: quiz question not found"
        qs[i[0]] = new
    for slug, line in INTRO_ADD.items():
        by[slug]["intro"].append(line)
    # Before you submit, and the What to attach table built from it
    for slug, doc in BEFORE_DOCS.items():
        b = G.BEFORE[slug]
        assert len(b["docs"]) == 1, slug
        b["docs"] = [(doc, "Required")]
        if BEFORE_CHECK not in b["checks"]:
            b["checks"].append(BEFORE_CHECK)
    G.BEFORE["change-salary"].pop("docs_gap", None)   # which document: answered by the update
    for t in [by["what-to-attach"]["table"]]:
        t["rows"] = G.docs_rows()
    verify.setdefault("what-to-attach", []).append(
        "whether off-cycle requests and new hires also need the approved document loaded to Document Records")
    apply_recording(by)
    # job aid rows mirror the steps
    for slug in STEPS:
        c = by[slug]
        d = c.get("detailed")
        if not d: continue
        assert len(d["steps"]) == len(c["steps"]), slug
        for row, s in zip(d["steps"], c["steps"]):
            row["t"], row["d"] = s["t"], s["d"]
            if s.get("sub"): row["sub"] = list(s["sub"])
