"""Section audit answers from the Process grossed-up individual compensation row (Dec 18, 2026).

Source: the reviewers' answers in HCM_Academy_Topics_and_Courses_Dec16.xlsx ("Updates"), sheet 04 Payroll and Comp.
The grossed-up course is now part of Add additional compensation, so its answers land there and, for the first one,
on every course that asked the same check.

- "That a regular HCM (not a super-user) sees Our Workforce and this quick action": "Yes they all see our workforce."
  The check is closed on every course that carried it.
- "The Option list under Plan Add One-Time or Recurring Payment": "this is covered in a different part of the
  training, One time payments." The Option lists item is closed on Add additional compensation.
- "Which of these are required and which optional: Supporting documentation that shows the amount, the effective
  dates, and the reason": "All required." The course already marks that document Required; no change on the page.

Applied after section_audit_dec18. Rules: no em or en dashes; no individual names.
"""

CHANGED_ON = "Dec 18, 2026"

OUR_WORKFORCE = "sees Our Workforce and this quick action"
OPTION_LISTS = "the Option lists under each plan"

NOTES = {
    "additional-compensation": (
        "Section audit answers: every HCM sees Our Workforce, so that check is closed; the Option lists are covered in "
        "the one-time payments part of the training; and the supporting documentation (amount, dates, and reason) is "
        "all required, as the course already says."),
}


def apply(COURSES, VERIFY):
    closed = 0
    for slug, items in VERIFY.items():
        keep = [v for v in items if OUR_WORKFORCE not in v]
        closed += len(items) - len(keep)
        VERIFY[slug] = keep
    assert closed, "workbook_answers_dec18: no Our Workforce check found to close"
    ac = VERIFY.get("additional-compensation", [])
    assert any(v.startswith(OPTION_LISTS) for v in ac), "workbook_answers_dec18: Option lists item not found"
    VERIFY["additional-compensation"] = [v for v in ac if not v.startswith(OPTION_LISTS)]
