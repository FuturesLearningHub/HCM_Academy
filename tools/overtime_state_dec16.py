"""Overtime: state and local rules (Dec 16, 2026).

Source: payroll SME review of the Payroll & Timekeeping Fundamentals videos. Vanderbilt will have employees in a state
(California) with daily overtime, so the overtime step says that greater state or local protections apply, and the
workweek questions say they test the federal rule.

Runs after payroll_docs_dec15 and before jobaid_images_dec14. Step counts never change, so the job aid stills still match
the video. Every edit checks the old text first.
"""

CHANGED_ON = "Dec 16, 2026"

STATE_RULE = ("Where state or local rules provide greater protections (such as daily overtime or double-time thresholds), "
              "we follow those requirements.")

NOTES = {
    "hcm-role-in-payroll": ("The overtime step now says that where state or local rules provide greater protections, such "
                            "as daily overtime or double-time thresholds, we follow those requirements. The workweek quiz "
                            "question now says it is based on federal guidelines."),
}

Q_OLD = "A biweekly employee works 30 hours in week one and 50 in week two. How many overtime hours?"
Q_NEW = ("Based on federal guidelines, a biweekly employee works 30 hours in week one and 50 in week two. How many overtime "
         "hours?")
WHY_NEW = ("Under federal guidelines, hours are not averaged across weeks. Week two has 10 hours over 40. A state with daily "
           "overtime, such as California, can require more.")


def apply(courses, verify=None):
    by = {c["slug"]: c for c in courses}
    c = by["hcm-role-in-payroll"]
    st = c["steps"]
    i = [k for k, s in enumerate(st) if s["t"] == "Overtime: more than 40 hours worked in a workweek."]
    assert len(i) == 1, "overtime step not found"
    s = st[i[0]]
    assert s["d"].endswith("a weekend, a holiday, or a day off."), s["d"]
    s["d"] = s["d"] + " " + STATE_RULE
    d = c.get("detailed")
    if d:
        row = d["steps"][i[0]]
        assert row["t"] == s["t"], row["t"]
        row["d"] = s["d"]
    qs = [q for q in c["quiz"] if q["q"] == Q_OLD]
    assert len(qs) == 1, "workweek quiz question not found"
    qs[0]["q"], qs[0]["why"] = Q_NEW, WHY_NEW
