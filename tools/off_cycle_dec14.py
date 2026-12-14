# Off-cycle payment and watch list requests, rebuilt from the HCM guide "Submitting Off Cycle And Watch List Payroll Requests"
# and its screen recording (Dec 14, 2026). The request is now the "Off Cycle Payroll & Watchlist Request Form", linked from the
# Payroll Information page on the People Experience site (Tax and Forms > Off Cycle Check Request/Watchlist Item Form). The same
# form adds an employee to Payroll's watch list, so the course now covers watch list items too. The person number and assignment
# number come from Person Management: Search in Oracle. Final pay timing on an involuntary termination depends on the employee's
# state: the course table is the HCM team's term laws sheet (tools/term_laws.py). apply(COURSES, VERIFY) updates the course in
# place; another layer sets the video and job aid from the steps. Rules: no em or en dashes; no individual names.
import term_laws

SLUG = "off-cycle-payment"
CHANGED_ON = "Dec 14, 2026"
SOURCE = "HCM guide and recording, Dec 2026: Submitting Off Cycle And Watch List Payroll Requests"
NOTES = {
    SLUG: ("Rebuilt from the HCM guide and recording on submitting off-cycle and watch list requests: the form is now the Off "
           "Cycle Payroll & Watchlist Request Form on the Payroll Information page, it also adds watch list items, and every "
           "field is a step, including the off-cycle policy, the person and assignment numbers from Person Management, and the "
           "employee's state on an involuntary termination, with final pay rules by state in the table."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Enter and approve the Oracle transaction first.",
      "Payroll can only pay what is on the record. All the payment information (the time card, a salary change, and so on) must "
      "be entered and approved through every workflow step, with the right effective dates, before the published off-cycle "
      "deadline. Before you submit or resubmit, check that the transaction isn't already showing for the employee.",
      ["Check its status: select the bell, then See more. On the notifications page, the Created by me tab shows what you "
       "submitted. Open it; the bottom of the window shows where it is in approval.",
       "If approval is still outstanding after the deadline, the payment goes on the next regular paycheck or the next "
       "off-cycle check run, whichever comes first."]),
    s("Open the form from the Payroll Information page.",
      "On vanderbilt.edu, search for payroll and select Payroll Information, People Experience. Scroll down to Tax and Forms and "
      "select Off Cycle Check Request/Watchlist Item Form. It opens the Off Cycle Payroll & Watchlist Request Form.",
      ["vanderbilt.edu > search: payroll > Payroll Information > Tax and Forms > Off Cycle Check Request/Watchlist Item Form"]),
    s("New request, or an edit to a previous request.",
      "The top of the form explains it: these are requests, and they do not guarantee an off-cycle payment. During holiday weeks, "
      "off-cycle processing is subject to change. The first question asks if this is a new request or an edit to a previous "
      "one."),
    s("What is this request for? Watchlist or Off Cycle Pay.",
      "Choose Watchlist when you have done something in the system and Payroll needs to know it happened, to prevent issues with "
      "processing payroll. Choose Off Cycle Pay to request a payment outside the person's regular pay cycle.",
      ["Watchlist: tell Payroll about something you did in the system", "Off Cycle Pay: request a payment outside the regular pay cycle"]),
    s("Off Cycle Pay: read the policy and check Policy Acknowledgement.",
      "When you choose Off Cycle Pay, the form shows the Off Cycle Policy. Make sure the request meets it. You must check Policy "
      "Acknowledgement before you can complete the form.",
      ["Typically approved: a time card the employee submitted but the line manager did not approve, with gross pay over "
       "$200.00; more than 25% of salary missing (not a recurring issue, and not because the time card was late); late new "
       "hires; returns from unpaid leave.",
       "Typically paid on the next regular payroll: time cards the employee did not submit on time; less than 25% of gross pay "
       "missing; award compensation, differentials, supplements, and additional pays.",
       "Late new hires and returns from leave: the transaction is entered and approved in Oracle, and the form is in, by noon "
       "on the Wednesday before the off-cycle payday."]),
    s("Employee name, and whether it is an involuntary termination.",
      "Enter the employee's name. Then answer Yes or No: is this related to an involuntary termination? If Yes, the form asks "
      "which state the employee resides in. Final pay timing depends on that state (see the table below).",
      ["Is this related to an involuntary termination? Yes or No", "If Yes: Which state does the employee reside in?"]),
    s("Person number: copy it from Person Management in Oracle.",
      "In Oracle, go to Our Workforce, then Person Management. Search the employee's name, and copy the Person Number from the "
      "search results. Go back to the form and enter it. It must be 7 characters.",
      ["Our Workforce > Person Management > Person Management: Search > Name > Search"]),
    s("Issue/Action Details: describe the issue and the action needed.",
      "Include as much information as you can for the Payroll team, such as the hours owed and the specific payroll dates "
      "involved."),
    s("Action Requested: choose the reason from the list.",
      "Pick the reason that matches what happened.",
      ["Hire action not through workflow by the deadline; Hire date after payroll deadline",
       "Employee had not completed I-9 by payroll deadline (Not in Oracle)",
       "Salary, Stipend, Bonus, Relo not entered by payroll deadline",
       "System time reporting issues (incorrectly defaulted to weekly; FMLA concurrent reporting; PTO changes generate error); "
       "System technical issue, other (explain in comments)",
       "Time Card: employee entered incorrect time or assignment number; not submitted by the employee before the deadline; "
       "submitted by the employee but not approved by the manager",
       "Payroll Use Only; Other"]),
    s("Assignment Number: copy the one the issue relates to.",
      "Find it in the same Person Management search, in the Assignment Number column. If the employee has more than one "
      "assignment, copy the assignment this issue is related to."),
    s("Payroll Relationship and Assignment Category.",
      "Payroll Relationship is the type of pay the employee gets: pick their pay cadence. Assignment Category is how the "
      "employee is set up in the system: pick the matching option.",
      ["Payroll Relationship: Biweekly, Weekly, Regular Monthly, Academic Monthly, IC20 Monthly",
       "Assignment Category: for example Staff (Non-Exempt), Professional (Exempt), Faculty, Student Worker"]),
    s("Pay Period End Date Impacted, and the expected gross amount or N/A.",
      "Enter the end date of the pay period that's impacted. If you know the expected off-cycle gross pay amount, enter it. If "
      "more than one payment is expected, list them all. If you don't know, enter N/A."),
    s("Entity, then the HCM Specialist and who is submitting.",
      "For Entity, select the work unit the employee is associated with. Enter the name and email of the employee's assigned HCM "
      "Specialist. If you are not that HCM Specialist, enter your name in Person Submitting Request.",
      ["Optional Other Email Address: someone else to notify"]),
    s("Submit the form to the Payroll team.",
      "Select Submit to send the request to the Payroll team. Save as draft keeps it without sending. You receive an email copy "
      "of the request; keep it so you can follow up."),
    s("Let Payroll review it, then confirm the payment.",
      "Payroll reviews the request and approves it, or tells you by email when it will be paid. An approved off-cycle payment "
      "goes to direct deposit in the next off-cycle run. Tell the employee when to expect it, then check their payslip to "
      "confirm the payment came through.",
      ["Contact Payroll only if you haven't heard back in a while or the deadline is close."]),
]

COURSE = dict(
    title_pre="Request an off-cycle payment or a", title_em="watch list item",
    name="Request an off-cycle payment or a watch list item",
    system="Off Cycle Payroll & Watchlist Request Form + Oracle HCM", time="9 min",
    intro=["When a transaction fails to pay through no fault of the employee, such as an Oracle glitch or a missed handoff, an "
           "off-cycle payment gets the employee paid before the next regular payroll. Payroll pays these with Oracle's QuickPay "
           "process. Your part is the transaction and the request.",
           "The same form adds a watch list item: when you have done something in the system and Payroll needs to know, so it "
           "doesn't cause a problem when payroll runs. For an involuntary termination, the form also asks the employee's state, "
           "because final pay timing differs by state."],
    use_when=("A transaction failed to pay and it was not the employee's fault, or you did something in the system that Payroll "
              "needs to know about before payroll runs."),
    steps=STEPS,
    watch=["The form and the Oracle transaction go together. One without the other won't pay.",
           "These are requests, not guarantees. Late time cards, less than 25% of gross pay missing, and supplements or "
           "additional pays usually go on the next regular payroll.",
           ("Involuntary termination: final pay timing depends on the state the employee lives in. For example, California is "
            "immediately, Texas is within 6 calendar days, and Tennessee is 21 days or the next payday, whichever is later. Check "
            "the table below."),
           "The HR/Payroll Calendar lists the off-cycle paycheck dates and the cutoff for each one. During holiday weeks, "
           "off-cycle processing is subject to change."],
    quiz=[dict(q="What two things are needed for an off-cycle payment?",
               o=["The Oracle transaction and the off-cycle request form", "An email to payroll and a manager's approval",
                  "The form only"], a=0,
               why="The form and the transaction go together. One without the other won't pay."),
          dict(q="When do you choose Watchlist on the form?",
               o=["When an employee asks to be paid early",
                  "When you have done something in the system and Payroll needs to know, to prevent payroll issues",
                  "Only for involuntary terminations"], a=1,
               why="A watch list item tells Payroll about something you did in the system, so it doesn't cause a problem in payroll."),
          dict(q="Where do you find the person number and assignment number for the form?",
               o=["On the employee's payslip", "In Oracle, Our Workforce > Person Management search results",
                  "On the HR/Payroll Calendar"], a=1,
               why="Search the employee's name in Person Management and copy the Person Number and the Assignment Number."),
          dict(q="The request is related to an involuntary termination. What else does the form ask?",
               o=["The employee's state of residence", "The termination letter", "The manager's approval"], a=0,
               why="Final pay timing depends on the state, so the form asks which state the employee resides in."),
          dict(q="You don't know the expected off-cycle gross pay amount. What do you enter?",
               o=["0", "N/A", "Leave it blank"], a=1,
               why="If the amount is unknown, enter N/A. If more than one payment is expected, list them all.")],
    docs=[("Vanderbilt: Payroll Information (Tax and Forms > Off Cycle Check Request/Watchlist Item Form)",
           "https://hr.vanderbilt.edu/payroll-information/"),
          ("Vanderbilt: Pay Calendar (People Experience)", "https://hr.vanderbilt.edu/compensation/payroll-calendar/")],
    verify=["the full Assignment Category and Entity lists on the form (the recording shows only part of each)",
            "whether you still receive an email copy of the request after you submit",
            "what to fill in for a watch list item when there is no pay amount or pay period",
            "who to contact about a submitted request, and how Payroll tells you it is approved",
            "how an edit to a previous request is matched to the original"],
    before=dict(tx="Request an off-cycle payment or a watch list item",
                docs=[("The Off Cycle Payroll & Watchlist Request Form", "Required")],
                checks=["The Oracle transaction is entered and fully approved first.",
                        "Off Cycle Pay: the request meets the Off Cycle Policy, and you checked Policy Acknowledgement.",
                        "Involuntary termination: you entered the employee's state.",
                        "The person number (7 characters) and the assignment number this issue relates to, from Person Management.",
                        "Issue/Action Details give the hours owed and the payroll dates."],
                submits="You: the Oracle transaction and the form",
                approves="Payroll decides whether the request qualifies.",
                then="Payroll runs the payment, or tells you when it will be paid. You tell the employee when to expect it."),
)

def apply(courses, verify):
    import governance as G
    c = courses[[x["slug"] for x in courses].index(SLUG)]
    c.update({k: COURSE[k] for k in ("title_pre", "title_em", "name", "system", "time", "intro", "use_when", "steps", "watch",
                                     "quiz", "docs")})
    c["table"] = term_laws.TABLE
    c["sources"] = [SOURCE, term_laws.SOURCE] + [x for x in c.get("sources", []) if x not in (SOURCE, term_laws.SOURCE)]
    G.BEFORE.setdefault(SLUG, {}).update(COURSE["before"])
    verify[SLUG] = COURSE["verify"]
    return courses
