"""New course: Add additional compensation (Dec 16, 2026). It replaces three Individual Compensation courses: Add a
one-time payment (such as a sign-on bonus), Add a staff supplement, and Process grossed-up individual compensation.

Source: the HCM recording and guide "Managing Additional Compensation in Payroll Systems" (Dec 2026), plus everything
the three retired courses taught. The video is the source of truth: step titles are its captions and the text is its
narration (tools/video/additional-compensation.html and narration json). Items the recording's SME was unsure of are
verify items, not rules. Runs after create_position_faculty_dec16; retire_individual_comp_dec16 removes the three old
courses at the end of the pipeline. Rules: no em or en dashes; fictional names only.
"""
import copy
from faculty_dec16 import s

CHANGED_ON = "Dec 16, 2026"
SLUG = "additional-compensation"
OLD = ("sign-on-bonus", "staff-supplement", "net-one-time-stipend")
SRC = "HCM recording and guide, Dec 2026: Managing Additional Compensation in Payroll Systems"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, matched to an HCM recording of "
       "Individual Compensation (Dec 2026). Names and numbers are fictional.")
NOTES = {SLUG: ("New course from the HCM recording Managing Additional Compensation in Payroll Systems. It replaces Add a "
                "one-time payment, Add a staff supplement, and Process grossed-up individual compensation: one process, "
                "four plans. New narrated video and a picture for every step.")}

STEPS = [
    s("Four plans. Pick by what you are paying.",
      "Add One-Time or Recurring Payment, for a bonus or an allowance. Add Staff Supplement, for extra duties over a "
      "period. Annual Base Benefit Rate, the ABBR, for someone with no salary. Or Record Taxable Item, for something "
      "taxable that isn't cash."),
    s('Individual Compensation: set the as-of date, search the employee, pick the assignment.',
      'Open Individual Compensation: Our Workforce, then Quick Actions. Set the effective as-of date first, so you can pick an earlier start date. Then search the employee, and pick their assignment.'),
    s('Select Show prior compensation to see what is already on the record.',
      "Select Show prior compensation, to see what's already on the record."),
    s('Click Add. Plan: pick the one that matches what you are paying.',
      "Click Add. The Plan list has the four plans. Pick the one that matches what you're paying."),
    s('One-time payment: Add One-Time or Recurring Payment. Option: the payment type. Not sure? Ask your FUM.',
      'For a bonus or another one-time payment, pick Add One-Time or Recurring Payment. Then the option is the payment type. Not sure which option? Ask your FUM.'),
    s('Sign-on bonus: it goes on the offer. Add it here only if missed, or for a direct hire.',
      'A sign-on bonus usually goes on the offer, when the recruiter creates it. Add it here only if it was missed, or for a direct hire with no requisition.'),
    s('Relocation: the taxable allowance. Separation Pay: enter it before the termination.',
      "Relocation is the relocation allowance. It's taxable, and taxed like a bonus. The executive relocation vendor program isn't entered here: no money goes to the employee. Separation Pay is for a severance package. Enter it before you submit the termination."),
    s('Start date: first day of the payroll month. Show the end date and enter it.',
      'Here, a $500 holiday bonus. For a one-time payment, the start date is the first day of the payroll month. Show the end date field, and enter the end date.'),
    s('Amount is gross. Net is an exact take-home. Never both.',
      'Enter the gross amount in Amount. Use Net only when the employee should take home an exact amount: Oracle grosses it up to cover the taxes. Never fill in both. That causes a payroll error.'),
    s('Process Separately: Yes. Only a non-discretionary bonus is processed together.',
      'Leave Process Separately at Yes. The only exception is a non-discretionary bonus, which is processed together, so overtime uses the new rate.'),
    s('Click Save. Check the plan, option, dates, and amount in the list.',
      'Click Save. The payment shows in the list. Check the plan, the option, the dates, and the amount.'),
    s('Staff supplement: Add Staff Supplement. Option: Administrative, Interim Appointment, or Temporary.',
      'For extra duties over a period, add a staff supplement. Click Add, and pick Add Staff Supplement. The option says why: an administrative supplement, an interim appointment supplement, or a temporary supplement.'),
    s('Start date: today. No known end: leave Ongoing on. Known end: turn it off and enter it. Periodicity: Periodically.',
      'The start date is the date you enter it. No known end? Leave Ongoing on, and set a reminder to end it. Known end? Turn Ongoing off, and enter the end date. Periodicity is Periodically. Here, $250 a month. Save.'),
    s('ABBR: for someone active or on leave with no salary.',
      'Annual Base Benefit Rate is the ABBR. Use it for someone in an active or leave status with no salary.'),
    s('Record Taxable Item: a non-cash item they are taxed on, such as a gift card.',
      "Record Taxable Item is for something taxable the employee received that isn't cash, such as a $10 gift card. Pick the matching option, here Taxable Gift, and enter its value."),
    s('Continue, attach the approved document, and Submit. Then load it to Document Records.',
      "Click Continue. Add a comment, attach the approved supporting document, and submit. Then load the same document to the employee's Document Records. Both places are required."),
    s('Approval: Business Officer, then HRIS, then payroll. Track it in Created by Me.',
      'Approval goes to the Business Officer, then HRIS, then payroll. Track it in Created by Me.'),
    s('After approval, check each payment in Employment Info.',
      'After approval, open Employment Info, and check that each payment shows correctly on its effective date.'),
]
COURSE = dict(
    title_pre="Add additional", title_em="compensation", name="Add additional compensation",
    time="12 min",
    intro=["Anything you pay outside someone's regular salary or hourly rate goes in Individual Compensation: a bonus, a "
           "sign-on bonus, a relocation allowance, separation pay, a staff supplement, a grossed-up (net) payment, the "
           "Annual Base Benefit Rate, or a taxable item. The steps are the same every time. Only the plan and the option "
           "change.",
           "Four plans: Add One-Time or Recurring Payment, Add Staff Supplement, Annual Base Benefit Rate (ABBR), and "
           "Record Taxable Item. Not sure which option? Ask your FUM.",
           "A bonus isn't part of base pay, so never use Change Salary for it. A sign-on bonus usually goes on the offer and "
           "the pending worker transaction; add it here only when it was missed, or for a direct hire with no requisition."],
    use_when="You need to pay someone something on top of their salary or hourly rate: a one-time or recurring payment, a "
             "staff supplement, an exact take-home (net) amount, an ABBR, or a taxable item.",
    watch=["Any change to pay or the payroll schedule needs one approved document in two places: attached in Comments and "
           "attachments before you submit, and loaded to the employee's Document Records. Attaching it to the transaction "
           "does not replace Document Records.",
           "Set the effective as-of date in Individual Compensation before you search for the employee. Otherwise you "
           "can't pick an earlier start date.",
           "Amount = gross. Net = take-home. Entering a value in both Net and Amount causes an error during payroll "
           "processing.",
           "Process Separately is Yes. The only exception is a non-discretionary bonus, which is processed together. "
           "Otherwise change it only if payroll tells you to.",
           "Ongoing supplements keep paying until someone ends them. Set a reminder.",
           "A sign-on bonus belongs on the offer: it processes in one transaction and reduces Oracle failures.",
           "Executive relocation assistance is a vendor program with no money paid to the employee: it isn't entered here. "
           "The relocation allowance is.",
           "Enter separation pay before you submit the termination.",
           "Staff supplements are not for faculty, post-docs, students, or temps. Faculty have their own supplements.",
           "Pay goes to direct deposit, which is required.",
           "Open item: Payroll to confirm that retro processing picks up a payment entered after the cutoff.",
           "Open item: confirm with payroll that two payments for the same month can't be on the same assignment."],
    quiz=[dict(q="What is the preferred way to pay a sign-on bonus?",
               o=["Add it to the offer so it processes in one transaction", "An off-cycle request", "Change Salary"], a=0,
               why="The recruiter adds it to the offer. Add it in Individual Compensation only if it was missed, or for a "
                   "direct hire with no requisition."),
          dict(q="Which plan holds a staff supplement for acting in a vacant role?",
               o=["Add One-Time or Recurring Payment", "Add Staff Supplement", "Record Taxable Item"], a=1,
               why="Add Staff Supplement. The Option (Administrative, Interim Appointment, or Temporary) says why."),
          dict(q="Which field holds a $1,500 bonus the employee pays taxes on?", o=["Net", "Amount", "Either one"], a=1,
               why="Use Amount (gross). The employee pays the taxes."),
          dict(q="Which field do you use for a fixed take-home amount, such as a $500 at-home office payment?",
               o=["Amount", "Net", "Both"], a=1,
               why="Net is take-home: Oracle grosses it up to cover the taxes. Never fill in both."),
          dict(q="When do you set Process Separately to No?",
               o=["Never", "For a non-discretionary bonus", "When the supplement is Ongoing"], a=1,
               why="A non-discretionary bonus is processed together, so overtime in that period is calculated at the new "
                   "rate."),
          dict(q="You don't know when the extra duties end. What do you do with the end date?",
               o=["Guess a date", "Leave it Ongoing, and set a reminder", "Leave the whole supplement off"], a=1,
               why="Leave it Ongoing, and set yourself a reminder to end it."),
          dict(q="An employee received a $10 gift card. Where does it go?",
               o=["Add One-Time or Recurring Payment", "Record Taxable Item", "Nowhere"], a=1,
               why="It isn't cash, but it is taxable: Record Taxable Item, with its value."),
          dict(q="Who approves additional compensation after you submit it?",
               o=["Only payroll", "The Business Officer, then HRIS, then it goes to payroll", "The employee"], a=1,
               why="It goes to the Business Officer, then HRIS. Once approved, it is fed into payroll.")],
    video={"src": "video/additional-compensation.mp4", "poster": "video/additional-compensation.jpg",
           "title": "Add additional compensation in Oracle HCM", "narrated": True, "kind": "sim"},
    aid="Add additional compensation, step by step",
    verify=["the Option lists under each plan, as Vanderbilt shows them",
            "which one-time options are still in use: Camp Pay, Lump Sum Payment, Medical Supplement Allowance, Cellphone "
            "Allowance, and Referral Bonus (the recording's SME was unsure)",
            "whether the three staff supplement options (Administrative, Interim Appointment, Temporary) still all apply",
            "the start date of a staff supplement: the date you enter it, or the first day of the target payroll month",
            "the start date of a one-time payment: the first day of the payroll month, and whether an end date is needed",
            "whether a staff supplement amount is per payroll or the total for the period",
            "the approval route for each plan: Business Officer then HRIS, or the business unit (BU-E) approver then HRIS",
            "the Record Taxable Item options and which ones gross up",
            "how a relocation allowance is taxed (the guide says at the bonus rate)"],
    before=dict(tx="Add additional compensation",
                docs=[("Supporting documentation that shows the amount, the dates, and the reason, attached and loaded to "
                       "Document Records. An offer letter isn't required", "Required")],
                cutoff="monthly",
                submits="You. For a new hire, the recruiter on the offer, then you on the pending worker, so it carries to "
                        "the assignment",
                checks=["The plan and the option match what you are paying. Not sure? Ask your FUM.",
                        "A sign-on bonus is not already on the offer.",
                        "The amount is in Amount (gross) or Net (take-home), never both.",
                        "The start date: the first day of the payroll month for a one-time payment, the date you enter it "
                        "for a staff supplement.",
                        "Process Separately is Yes (No only for a non-discretionary bonus). Periodicity is Periodically.",
                        "A staff supplement has an end date, or Ongoing is on with a reminder to end it.",
                        "The same approved document is attached to the transaction and loaded to the employee's Document "
                        "Records."],
                approves="The Business Officer, then HRIS. A bonus on an offer is approved with the offer.",
                then="It is fed into payroll and pays with the regular paycheck. A recurring supplement pays each payroll "
                     "until it ends."),
)


def apply(courses, verify):
    import governance as G
    by = {c["slug"]: c for c in courses}
    if SLUG not in by:
        h = copy.deepcopy(by["staff-supplement"])
        h["slug"] = SLUG
        for k in ("pending", "table", "videos"): h.pop(k, None)
        courses.append(h)
        by[SLUG] = h
    h = by[SLUG]
    h.update({k: copy.deepcopy(COURSE[k]) for k in ("title_pre", "title_em", "name", "time", "intro", "use_when", "watch",
                                                   "quiz", "video")})
    h["steps"] = copy.deepcopy(STEPS)
    src = [SRC] + [x for o in OLD for x in by[o].get("sources", []) if "SME walkthrough" in x or "Resource Guide" in x]
    h["sources"] = list(dict.fromkeys(src))
    h["docs"] = [list(d) for d in dict.fromkeys(tuple(d) for o in OLD for d in (by[o].get("docs") or []))]
    h["detailed"] = {"title": COURSE["aid"], "source": SIM,
                     "steps": [dict(copy.deepcopy(x), img=f"step-{i:02d}.jpg") for i, x in enumerate(STEPS, 1)]}
    G.BEFORE[SLUG] = copy.deepcopy(COURSE["before"])
    verify[SLUG] = list(COURSE["verify"])
    return courses
