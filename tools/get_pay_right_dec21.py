"""Get pay right (hcm-role-in-payroll), reviewer notes of Dec 21, 2026.

- Pay rules regrouped into four concise steps (overtime; holidays and shift differentials;
  on-call and unapproved time; the weekly review).
- "Ask payroll" leaves the pay rules; a closing Questions step says to email payroll@vanderbilt.edu.
- A transition step before Common errors.
- "Vanderbilt HR" becomes "Vanderbilt's department of People, Culture, and Belonging"; the calendar is the VU Payroll Calendar.
The video (tools/video/hcm-role-in-payroll.html) was changed first; these steps mirror it, 28 in all.
"""

SLUG = "hcm-role-in-payroll"
CHANGED_ON = "Dec 21, 2026"

OVERTIME = dict(
    t="Overtime: more than 40 hours worked in one workweek.",
    d="Federal law requires at least one and one-half times the regular rate for hours worked over 40 in a workweek. "
      "Where state or local rules give greater protections, such as daily overtime, we follow them.",
    sub=["Count each workweek on its own. Hours are never averaged across two weeks: 30 hours one week and 50 the next is 10 overtime hours.",
         "Count hours worked, not hours paid. PTO, a holiday, or sick time does not count toward the 40 under federal law.",
         "Weekend or holiday work by itself is not overtime under federal law."])
POLICY = dict(
    t="Holidays and shift differentials: set by policy.",
    d="Federal law does not require holiday pay, or extra pay for working a holiday. Both come from the employer's policy, so the pay code on the time card matters.",
    sub=["A shift differential is not required by federal law either. When one is paid, it is part of the regular rate, so overtime is figured on pay that includes it."])
ONCALL = dict(
    t="On-call and unapproved time: both can count as hours worked.",
    d="How free the employee is decides on-call time. Work an employee was allowed to do counts as hours worked, even if no one asked for it.",
    sub=["On call at the work site: hours worked.",
         "At home and free to use the time: generally not hours worked.",
         "Called in to work: the time spent working counts.",
         "Unapproved overtime is paid. The manager handles it through scheduling and coaching, never by leaving hours off the time card."])
REVIEW = dict(
    t="In your weekly review, check three things.",
    d="Look at totals over 40 hours, holiday weeks, and unusual pay codes.")
NEXT = dict(
    t="Next: the common errors.",
    d="You've seen how a change becomes a paycheck. These are the mistakes that most often make one late or wrong, each with the course that covers it.")
QUESTIONS = dict(
    t="Questions? Email payroll@vanderbilt.edu.",
    d="If you have questions about Vanderbilt's pay policies, or how to process a specific transaction, email payroll@vanderbilt.edu.")

SWAP = [("Vanderbilt HR/Payroll Calendar", "VU Payroll Calendar"), ("HR/Payroll Calendar", "VU Payroll Calendar"),
        ("H R and Payroll Calendar", "V U Payroll Calendar"),
        ("Vanderbilt HR", "Vanderbilt's department of People, Culture, and Belonging")]

NOTES = {SLUG: "Reviewer notes: the pay rules are grouped into four steps (overtime; holidays and shift differentials; on-call and "
               "unapproved time; the weekly review). \"Ask payroll\" moved to a closing step: email payroll@vanderbilt.edu with questions "
               "on pay policy or a specific transaction. A transition now leads into Common errors. The calendar is the VU Payroll "
               "Calendar. Video re-voiced to match. Second round: the \"hours and salary changed\" error is dropped, and the closing Questions step is text only; 28 steps."}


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
    i = next(i for i, x in enumerate(COURSES) if x["slug"] == SLUG)
    c = COURSES[i]
    s = c["steps"]
    assert len(s) == 31 and s[12]["t"].startswith("Check the time card, then ask payroll"), (len(s), s[12]["t"])
    new = s[0:5] + [OVERTIME, POLICY, ONCALL, REVIEW] + s[13:20] + [NEXT] + s[20:31] + [QUESTIONS]
    # Second round of notes (Dec 21): "Hours and salary changed" is not one of the errors to cover; drop it.
    assert new[23]["t"].startswith("Error: hours and salary changed"), new[23]["t"]
    del new[23]
    c["steps"] = [dict(x) for x in new]
    assert len(c["steps"]) == 28
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=x["t"], d=x["d"], img=f"step-{k:02d}.jpg", **({"sub": list(x["sub"])} if x.get("sub") else {}))
                      for k, x in enumerate(c["steps"], 1)]
    for k in ("intro", "use_when", "steps", "watch", "quiz", "sources", "docs", "table", "pending"):
        if k in c:
            c[k] = _swap(c[k])
    if d:
        for k in ("steps", "title"):
            d[k] = _swap(d[k])
    c["steps_title"] = "Your role, the rules, how a change pays, the errors to catch, and who to ask"

    import governance as G
    b = G.before(SLUG)
    if b and b.get("cutoff") and not b["cutoff"].endswith("_vu"):
        b = G.BEFORE[SLUG] = dict(b)   # this course's own copy; courses sharing the block keep their wording
        k = b["cutoff"]
        for D in (G.CUTOFF, G.CUTOFF_SHORT):
            D[k + "_vu"] = _swap(D[k])
        b["cutoff"] = k + "_vu"
