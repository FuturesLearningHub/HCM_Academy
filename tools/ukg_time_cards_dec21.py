"""UKG time cards, reviewer notes of Dec 21, 2026.

- The HR/Payroll Calendar is named the VU Payroll Calendar.
- "Need to correct a time card?" no longer plays inside the PTO steps (the holiday-pay clip was trimmed).
- Correcting a time card is shown on screen, in three steps, after the Correcting Timesheets quick guide:
  submitted (edit, Save, Approve or Reject), approved but not paid (edit, Save, stays Approved), paid (Correct).
The video (tools/video/ukg-time-cards.html) was changed first; step titles follow its captions.
"""

SLUG = "ukg-time-cards"
CHANGED_ON = "Dec 21, 2026"

CORRECT = [
    dict(t="Submitted, not approved: the employee can reopen it, or you or the line manager fix the time and Save. Approve or Reject from here.",
         d="Where a time card sits in the workflow decides how it's corrected. Before it is approved, the employee can click Reopen, "
           "make the change, Save, and submit it again. You or the line manager can also open the time card, fix the time, and click Save.",
         sub=["For an employee who isn't a student, you can Approve or Reject the time card from the same screen."]),
    dict(t="Approved, not paid: only the line manager or the HCM can change it. Fix the time and Save. It stays Approved.",
         d="Once a time card is approved, but not yet paid, only the line manager or the HCM can change it. Open the pay period, "
           "fix the time, and click Save. The time card stays Approved and is ready for payment."),
    dict(t="Already paid: click Correct, add a comment, select Correct. Fix the time, then Submit and Approve.",
         d="Only the line manager or the HCM can change a paid time card. Open the pay period and click Correct in the upper right. "
           "Add a comment (optional) and select Correct. Fix the time, then Submit and Approve the new time card. "
           "Any change in wages flows to the employee's next scheduled paycheck."),
]

SWAP = [("Vanderbilt HR/Payroll Calendar", "VU Payroll Calendar"), ("HR/Payroll Calendar", "VU Payroll Calendar"),
        ("HR and Payroll Calendar", "VU Payroll Calendar")]

NOTES = {SLUG: "Reviewer notes: the calendar is the VU Payroll Calendar. The stray \"Need to correct a time card?\" line no longer "
               "plays during the PTO steps. Correcting a time card is now shown on screen in three steps (submitted, approved, "
               "paid), following the Correcting Timesheets quick guide. 18 steps."}


def _swap(x):
    if isinstance(x, str):
        for a, b in SWAP:
            x = x.replace(a, b)
        return x
    if isinstance(x, list):
        return [_swap(v) for v in x]
    if isinstance(x, dict):
        return {k: _swap(v) for k, v in x.items()}
    return x


def apply(COURSES, VERIFY):
    c = next(x for x in COURSES if x["slug"] == SLUG)
    s = c["steps"]
    assert len(s) == 16 and "Correct" in s[15]["t"], (len(s), s[15]["t"])
    c["steps"] = [dict(x) for x in s[:15]] + [dict(x) for x in CORRECT]
    for k in ("intro", "use_when", "steps", "watch", "quiz", "sources", "docs", "table", "pending", "cutoff"):
        if k in c:
            c[k] = _swap(c[k])
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=x["t"], d=x["d"], img=f"step-{k:02d}.jpg", **({"sub": list(x["sub"])} if x.get("sub") else {}))
                      for k, x in enumerate(c["steps"], 1)]

    import governance as G
    b = G.before(SLUG)
    if b and b.get("cutoff") and not b["cutoff"].endswith("_vu"):
        b = G.BEFORE[SLUG] = dict(b)   # this course's own copy; courses sharing the block keep their wording
        k = b["cutoff"]
        for D in (G.CUTOFF, G.CUTOFF_SHORT):
            D[k + "_vu"] = _swap(D[k])
        b["cutoff"] = k + "_vu"
