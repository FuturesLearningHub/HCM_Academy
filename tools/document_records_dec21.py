"""Document Records inside the transaction, Dec 21, 2026. Runs last, after what_to_attach_dec21.

The course owner corrected the process in the Dec 17 recording and their notes (What to attach was rebuilt to match in
what_to_attach_dec21). The courses that still taught the old way (attach in Comments and Attachments, then upload the
same document to the employee's Document Records separately) now teach the new one:
- Every payroll transaction has its own Document Records section. Add the document there, then attach the same
  document in Comments and Attachments. Both happen inside the transaction.
- Adding it in the transaction's Document Records section replaces the separate upload. That's easier.
- Only once the transaction is approved, and only if it's approved, does the document flow into the employee's
  Document Records. If the transaction is rejected, it doesn't.

The shared watch-out, the step sub bullets, the Before you submit rows and checks, and the Add additional compensation
video (step 16 and the closing card, re-voiced) change. Step titles come from the video captions (videos_truth_dec18);
step 16's text is its new narration, and the job aid rows repeat their steps. Rules: no em or en dashes.
"""
import governance as G

CHANGED_ON = "Dec 21, 2026"

OLD_STANDARD = ("Any change to pay or the payroll schedule needs one approved document in two places: attached in Comments and "
                "attachments before you submit, and loaded to the employee's Document Records. Attaching it to the transaction "
                "does not replace Document Records.")
NEW_STANDARD = ("Any change to pay or the payroll schedule needs its approved document added inside the transaction: in the "
                "transaction's Document Records section, and the same document in Comments and Attachments. That's easier "
                "than before: you no longer upload it to the employee's Document Records afterward. Only once the "
                "transaction is approved does it flow into the employee's Document Records; if it's rejected, it doesn't.")

NEW_SUB = ("Pay change: add the approved document in the transaction's Document Records section, and attach the same "
           "document in Comments and Attachments. There's nothing to upload afterward: once approved, it flows into the "
           "employee's Document Records.")
SUBS = {   # slug: (old sub bullet, new sub bullet)
    "change-working-hours": (
        "Pay change: also load the same approved document to the employee's Document Records: in the transaction's Document "
        "Records section if it has one, otherwise Our Workforce > Show More > Document Records > Document Records, then Add. "
        "The attachment alone is not enough.", NEW_SUB),
    "change-assignment": (
        "If the change affects pay, the payroll frequency, or the salary basis: attach the approved document, and load the "
        "same document to the employee's Document Records (Our Workforce > Show More > Document Records > Document Records, "
        "then Add).",
        "If the change affects pay, the payroll frequency, or the salary basis: add the approved document in the "
        "transaction's Document Records section, and attach the same document in Comments and Attachments. Once approved, "
        "it flows into the employee's Document Records; there's nothing to upload afterward."),
}

# Add additional compensation, step 16: the new narration (tools/video/narration/additional-compensation.json)
AC = "additional-compensation"
AC_OLD_D = ("Click Continue. Add a comment, attach the approved supporting document, and submit. Then load the same document "
            "to the employee's Document Records. Both places are required.")
AC_NEW_D = ("Click Continue. This transaction now has its own Document Records section. Select Add, choose the document type, "
            "for example Compensation Letters, and drag and drop the approved document. Name it, enter the Issued On date, and "
            "select Add. Then continue to Comments and Attachments: add a comment, attach the same document, and submit. "
            "That's easier than before: you don't upload it again afterward. Once the transaction is approved, and only if "
            "it's approved, the document flows into the employee's Document Records. If it's rejected, it doesn't.")
AC_NEW_SUB = ["Document Records section: Add > Document Type (for example, Compensation Letters) > drag and drop the file > "
              "Name and Issued On > Add.",
              "Comments and Attachments: your comment, and the same document, so approvers see it."]

# Change salary, step 7 mirrors its re-voiced narration (change-salary-dr-dec21.mp3); step 9's check waits for approval
CS = "change-salary"
CS_OLD_D = ("A salary change affects pay, so the approved document (for example, a signed retention letter or the approval "
            "email) goes in two places. First, in this transaction's Document Records section, select Add: choose the document "
            "type (for example, Salary Increase), attach the document, and enter a name and the Issued On date. That files it "
            "on the employee's Document Records. Then attach the same document in Comments and Attachments (step 8). One does "
            "not replace the other.")
CS_NEW_D = ("Add the approved document (for example, a signed retention letter or the approval email) inside the transaction. "
            "In this transaction's Document Records section, select Add: choose the document type (for example, Salary "
            "Increase), attach the approved document, and enter a name and the Issued On date. In the next section, you'll "
            "attach the same document in Comments and Attachments (step 8). That's easier than before: you don't upload it "
            "again afterward. Once the transaction is approved, and only if it's approved, the document flows into the "
            "employee's Document Records. If it's rejected, it doesn't.")
CS_OLD_SUB9 = "Then check the record: Our Workforce > Show More > Document Records. The Salary Increase record shows on the employee's list."
CS_NEW_SUB9 = ("Once it's approved, check the record: Our Workforce > Show More > Document Records. The Salary Increase record "
               "shows on the employee's list.")

# Before you submit (governance.BEFORE), and the What to attach table built from it
DOC_REWORD = [(", attached and loaded to Document Records", ", added in the transaction (Document Records and Comments and Attachments)")]
OLD_CHECK = "The same approved document is attached to the transaction and loaded to the employee's Document Records."
NEW_CHECK = ("The same approved document is in the transaction's Document Records section and in Comments and Attachments. "
             "It reaches the employee's Document Records only once the transaction is approved.")

QUIZ_WHY = {   # slug: (old why, new why)
    "change-salary": ("A pay change needs the approved document in both places. One does not replace the other.",
                      "Both are inside the transaction: its Document Records section and Comments and Attachments. Once the "
                      "transaction is approved, the document flows into the employee's Document Records."),
}

VERIFY_SWAP = {
    "promotions-transfers": ("whether a pay change from a promotion still needs a document loaded to Document Records",
                             "whether a pay change from a promotion needs its document added in the transaction's Document "
                             "Records section and in Comments and Attachments"),
}

NOTES = {
    AC: ("New Document Records process, from the Dec 17 recording with the course owner: step 16 and the video now add "
         "the document in the transaction's Document Records section and in Comments and Attachments, with no separate "
         "upload afterward. Once approved, and only if approved, it flows into the employee's Document Records. Step 16 "
         "and the closing card are re-voiced."),
    "change-assignment": ("New Document Records process: a pay change adds the document in the transaction's Document "
                          "Records section and in Comments and Attachments; once approved, it flows into the employee's "
                          "Document Records. No separate upload."),
    "change-working-hours": ("New Document Records process: a pay change adds the document in the transaction's Document "
                             "Records section and in Comments and Attachments; once approved, it flows into the employee's "
                             "Document Records. No separate upload."),
    "change-salary": ("The payroll documentation watch-out and Before you submit now match the new Document Records "
                      "process: both places are inside the transaction, and the document reaches the employee's Document "
                      "Records only once approved. Step 7 and its video narration are re-voiced to say so."),
    "hcm-role-in-payroll": ("The payroll documentation watch-out now matches the new Document Records process: add the "
                            "document inside the transaction, with no separate upload afterward."),
    "promotions-transfers": ("The open question on promotion pay changes now uses the new Document Records process: the "
                             "document is added in the transaction."),
}


def _swap(lst, old, new, where):
    i = [k for k, x in enumerate(lst) if x == old]
    assert i, f"{where}: text not found"
    lst[i[0]] = new


def apply(COURSES, VERIFY):
    by = {c["slug"]: c for c in COURSES}
    for slug in NOTES: assert slug in by, slug
    # the shared watch-out, wherever it starts a watch-out
    n = 0
    for c in COURSES:
        for k, w in enumerate(c.get("watch") or []):
            if OLD_STANDARD in w:
                c["watch"][k] = w.replace(OLD_STANDARD, NEW_STANDARD); n += 1
    assert n >= 5, n
    # step sub bullets (and the job aid rows that repeat them)
    for slug, (old, new) in SUBS.items():
        c = by[slug]; hit = 0
        for s in c["steps"] + ((c.get("detailed") or {}).get("steps") or []):
            if old in (s.get("sub") or []):
                s["sub"] = [new if x == old else x for x in s["sub"]]; hit += 1
        assert hit, f"{slug}: sub bullet not found"
    # Add additional compensation, step 16 mirrors the new narration
    c = by[AC]
    s = c["steps"][15]
    assert s["d"] == AC_OLD_D, "additional-compensation step 16 text changed"
    assert "Document Records" in s["t"], s["t"]   # the new caption, read from the video
    s["d"] = AC_NEW_D
    s["sub"] = list(AC_NEW_SUB)
    d = c.get("detailed")
    if d:
        assert len(d["steps"]) == len(c["steps"]), AC
        row = d["steps"][15]; row["t"], row["d"], row["sub"] = s["t"], s["d"], list(s["sub"])
    # Change salary, step 7 (and step 9's check), in steps and job aid rows
    c = by[CS]; hit = 0
    for s in c["steps"] + ((c.get("detailed") or {}).get("steps") or []):
        if s.get("d") == CS_OLD_D:
            s["d"] = CS_NEW_D; hit += 1
        if CS_OLD_SUB9 in (s.get("sub") or []):
            s["sub"] = [CS_NEW_SUB9 if x == CS_OLD_SUB9 else x for x in s["sub"]]
    assert hit, "change-salary step 7 text changed"
    # quizzes
    for slug, (old, new) in QUIZ_WHY.items():
        q = [x for x in by[slug]["quiz"] if x.get("why") == old]
        assert q, f"{slug}: quiz not found"
        q[0]["why"] = new
    # open questions
    for slug, (old, new) in VERIFY_SWAP.items():
        _swap(VERIFY[slug], old, new, slug)
    # Before you submit: what to attach and what to check
    for slug, b in G.BEFORE.items():
        b["docs"] = [(_reword(doc), st) for doc, st in b.get("docs") or []]
        if OLD_CHECK in (b.get("checks") or []):
            b["checks"] = [NEW_CHECK if x == OLD_CHECK else x for x in b["checks"]]
    for c in COURSES:   # courses that carry their own before box
        b = c.get("before")
        if isinstance(b, dict):
            b["docs"] = [(_reword(doc), st) for doc, st in b.get("docs") or []]
            if OLD_CHECK in (b.get("checks") or []):
                b["checks"] = [NEW_CHECK if x == OLD_CHECK else x for x in b["checks"]]


def _reword(doc):
    for a, b in DOC_REWORD:
        doc = doc.replace(a, b)
    return doc
