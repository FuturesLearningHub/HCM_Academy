"""UKG time cards: payroll edits (Dec 18, 2026).

Source: the course owner's edits from payroll, with two UKG Ready (Kronos) quick guides from payroll:
"Correcting Timesheets" and "Exceptions". The line manager approves time cards first; if the manager is unavailable
for any reason, the HCM fixes and approves the time card before the Monday noon deadline. Holiday pay: Holiday on the
holiday itself, Holiday Alternative for a supplemental day. Exceptions and correcting timesheets are new steps, and
the course links payroll's timesheet FAQs. From the Dec 16 section audit answers: the manager approve-all steps,
PTO increments, the Control Center and schedule screens, and manager delegation are removed, and the open items they
raised are closed.

The video was re-voiced and re-rendered first (video first, then steps); the step titles are its captions.
"""

CHANGED_ON = "Dec 18, 2026"
SLUG = "ukg-time-cards"

FAQ = "https://hr.vanderbilt.edu/payroll-information/timesheet-faqs/"

FILES = [("UKG quick guide: Correcting Timesheets (PDF)", "QuickGuide-Correcting-Timesheets.pdf"),
         ("UKG quick guide: Exceptions (PDF)", "QuickGuide-Exceptions-in-UKG.pdf")]
FILES_BOX = ("Quick guides", "Payroll's UKG quick guides, with screenshots, for the steps on exceptions and on correcting "
             "a time card.")
LINKS = [("Payroll timesheet FAQs and more payroll and UKG resources (HR website)", FAQ)]

INTRO = [
    "Non-exempt (weekly and biweekly) pay depends on UKG time cards. The employee submits, the line manager approves, "
    "and payroll locks the time cards before payroll runs. Run the weekly check so no one is paid late or wrong.",
    "Your part as the HCM is to check, follow up, and step in when an employee can't enter their own time. The line "
    "manager is first in line to approve. If the manager is unavailable for any reason, you fix the time card and "
    "approve it, before the Monday noon deadline.",
]

USE_WHEN = ("Every week for your non-exempt employees; when a time card is missing, late, or wrong; when you need to "
            "enter hours, PTO, or holiday pay for an employee who can't; or when a submitted, approved, or paid time "
            "card needs correcting.")

# t is the video's caption for the step (steps_follow_videos_dec16 checks it)
STEPS = [
    {"t": "On the Oracle home page, on the Me tab, under Apps, select UKG (Kronos) Timesheets.",
     "d": "Sign in to Oracle Cloud with your VUnetID. On the Home page, on the Me tab, under Apps, select UKG (Kronos) "
          "Timesheets. UKG opens on its Home page. If you don't see employees you support, your access isn't set up "
          "yet: contact payroll.",
     "sub": ["Don't see UKG on the Me tab? Select + under Apps; it may be one of the apps not shown."]},
    {"t": "On the UKG home page, scroll down to Links and, under Time, select By Pay Period.",
     "d": "On the UKG Home page, scroll down to Links and, under Time, select By Pay Period. Timesheets (By Pay Period) "
          "opens on the most recently completed pay period, one row per employee."},
    {"t": "Filter to your employees: type the business unit under Business Unit, then select Refresh.",
     "d": "In the row under the column headings, type your business unit under Business Unit (or your work unit under "
          "Work Unit), then select Refresh (the circular arrow).",
     "sub": ["Tip: filter by Approval State to find time cards that should be submitted and aren't."]},
    {"t": "Use the arrows beside Pay Period to move between periods. Check the current, open period.",
     "d": "Use the arrows on either side of Pay Period to move between periods. In the current, open period you're "
          "looking for problems to fix before it closes."},
    {"t": "Check the Approval State, then open the time card. Look for missing punches and unusual days.",
     "d": "The Approval State column shows Open, Submitted, or Approved (PayPrep Ready). Open each time card to review "
          "the punches: each row is a day with In and Out punches and the hours they total.",
     "sub": ["Look for a missing In or Out, a scheduled workday with no punches, and unusually long or short days."]},
    {"t": "Exceptions: yellow for early or late punches, orange for union attendance. Clear one with a comment.",
     "d": "When punches don't match the employee's schedule, UKG flags an exception. Exceptions only show for "
          "employees who have a schedule in UKG. Standard punch exceptions are highlighted yellow: Early In (EI), Early "
          "Out (EO), Late In (LI), and Late Out (LO). Exceptions for union employees' attendance point system are "
          "highlighted orange: AB1 (absent, out all day), CO1 (call out), SS.5 and SS1 (short shift), and LI1 (tardy).",
     "sub": ["The schedule changed at the last minute? Update the schedule instead of deleting the exception.",
             "To delete or add an exception, use the trash can next to it on the time card, or the Exceptions tab. "
             "Always add a comment saying why.",
             "To list exceptions by employee for a date range: menu > My Info > My Reports > Time Reports > Time "
             "Allocation > Exceptions Summary By Week."]},
    {"t": "Missing or late? Contact the line manager first. If they are unavailable, you fix and approve it by Monday noon.",
     "d": "Email or call the line manager with the employee's name, the pay period, and what's missing (for example, "
          "\"no punches Tuesday\"). The line manager is first in line. If the manager is unavailable for any reason, "
          "you fix the time card and approve it yourself. Either way, it must be approved before the Monday noon "
          "deadline. Check the HR/Payroll Calendar: holiday weeks move it.",
     "sub": ["Follow up every week for weekly employees and every pay period for biweekly employees, until every time "
             "card shows Approved."]},
    {"t": "An error you can't resolve? Contact payroll. Payroll decides: a correction or an off-cycle payment.",
     "d": "Give payroll the employee's name and ID, the pay period, what the time card shows, and what you expected. "
          "Payroll decides whether a correction or an off-cycle payment is needed."},
    {"t": "The employee submits. The line manager approves, or the HCM if the manager is unavailable. Payroll locks the time cards.",
     "d": "The employee submits their time card and the line manager approves it. If the manager is unavailable, the "
          "HCM approves it instead. Payroll then locks the time cards so it can pull the time from UKG into Oracle. "
          "After that, an approval can't be removed unless payroll unlocks it first.",
     "sub": ["Employee submits", "Line manager approves (the HCM if the manager is unavailable)",
             "Payroll locks the time cards to process pay"]},
    {"t": "Employee couldn't submit? Check the box, then Submit. The line manager approves it, or you do if they're unavailable.",
     "d": "Check the box next to the employee and choose Submit. Then the line manager approves it, or you do if the "
          "manager is unavailable. Reject sends a time card back so it can be corrected. Entering time is the "
          "employee's job; you step in for a system glitch or a secondary time type, such as PTO."},
    {"t": "To enter PTO, select View. Find the day and click + to add a row.",
     "d": "Check the box next to the employee and select View: the time card opens in Timesheet Edit. Find the day and "
          "select + to add a new row. A pay code can't go on a row that already has punches."},
    {"t": "Enter From and To. Then Time Off, Browse, PTO-Vacation.",
     "d": "Enter From and To for the hours. In the Time Off column, select Browse and pick the pay code, such as "
          "PTO-Vacation or PTO-Sick."},
    {"t": "Holiday pay: use Holiday on the holiday itself, Holiday Alternative for a supplemental day.",
     "d": "Holiday pay goes on a time card the same way, with a holiday pay code from Browse. If the day is the holiday "
          "itself, use Holiday. If it's a supplemental day taken for the holiday, use Holiday Alternative."},
    {"t": "Scroll up and click Save. In an open pay period, leave it saved. Don't Submit.",
     "d": "Scroll up and select Save at the top right. In an open period, Save only; don't Submit."},
    {"t": "Close the time card and open it again. The row should show the pay code and the hours.",
     "d": "Close the time card and open it again. The row should show the pay code and hours. If it's missing, the save "
          "didn't go through: enter it again."},
    {"t": "To correct a paid time card, click Correct, add a comment, then update the time, Submit, and Approve.",
     "d": "Who can correct a time card, and how, depends on where it is in the workflow. Paid: only the line manager or "
          "the HCM can change it. Open the pay period, select Correct at the top right, enter a comment (optional), "
          "and select Correct. Update the time entries, then Submit and Approve the new time card. Any change in "
          "wages flows through to the employee's next scheduled paycheck.",
     "sub": ["Submitted, not yet approved: the employee can select Reopen, make the change, Save, and submit again. The "
             "line manager or the HCM can also open it, make the change, and Save; unless the employee is a student, "
             "they can approve or reject it from the same screen.",
             "Approved, not yet paid: only the line manager or the HCM can change it. Make the change and Save; it "
             "stays Approved and ready for payment."]},
]

TABLE = {"title": "Correcting a time card", "head": ["Where it is", "Who can change it", "How"],
         "rows": [["Submitted", "The employee, the line manager, or the HCM",
                   "Employee: Reopen, change, Save, submit again. Manager or HCM: change and Save; approve or reject "
                   "from the same screen (not for students)."],
                  ["Approved, not paid", "The line manager or the HCM", "Change and Save. It stays Approved."],
                  ["Paid", "The line manager or the HCM",
                   "Correct, comment, Correct. Update, then Submit and Approve. The change pays on the next paycheck."]]}

WATCH = [
    "Empty time cards early in an open period are normal.",
    "The line manager approves first. If the manager is unavailable for any reason, you fix and approve the time card "
    "before the Monday noon deadline.",
    "In an open period, Save. Don't Submit. Submitting means you must edit, update, and resubmit later.",
    "Holiday is for the holiday itself; Holiday Alternative is for a supplemental day taken for the holiday.",
    "A last-minute schedule change? Update the schedule instead of deleting the exception, and comment on any exception "
    "you clear or add.",
    "Exempt employees' time off is managed in Oracle, not UKG.",
    "More payroll and UKG resources: the Payroll timesheet FAQs on the HR website (" + FAQ + ").",
    "Open item: add the UKG report that lists time cards not yet submitted, and how to schedule it.",
    "Open item: add how to add a schedule in UKG, and how to save a view that lists your student workers first.",
    "Open item: confirm that UKG uses the same Areas of Responsibility as Oracle for HCMs.",
]

Q_UNAVAILABLE = {"q": "It's Monday morning. A time card has a missing punch and the line manager is out. What do you do?",
                 "o": ["Wait for the manager to return", "Fix the time card and approve it before noon",
                       "Ask payroll to approve it"], "a": 1,
                 "why": "The line manager approves first, but if they're unavailable for any reason, the HCM fixes and "
                        "approves the time card before the Monday noon deadline."}
Q_HOLIDAY = {"q": "An employee works the holiday and takes a supplemental day off later. Which pay code goes on that later day?",
             "o": ["Holiday", "Holiday Alternative", "PTO-Vacation"], "a": 1,
             "why": "Holiday is for the holiday itself; Holiday Alternative is for a supplemental day taken for the holiday."}
Q_CORRECT = {"q": "A time card was already paid and needs a change. What do you do?",
             "o": ["Edit the time and Save", "Select Correct, add a comment, update the time, then Submit and Approve",
                   "Ask the employee to Reopen it"], "a": 1,
             "why": "A paid time card is changed with Correct; the adjustment flows to the employee's next paycheck."}


def apply(COURSES, VERIFY):
    c = next(x for x in COURSES if x["slug"] == SLUG)
    assert len(c["steps"]) == 14, len(c["steps"])
    c["steps"] = [dict(s) for s in STEPS]
    c["intro"] = list(INTRO)
    c["use_when"] = USE_WHEN
    c["files"] = list(FILES)
    c["files_box"] = FILES_BOX
    c["links"] = list(LINKS)
    c["watch"] = list(WATCH)
    c["extra_tables"] = [TABLE]
    q = c["quiz"]
    i = next(i for i, x in enumerate(q) if x["q"].startswith("You submitted a time card for an employee"))
    q[i] = Q_UNAVAILABLE
    i = next(i for i, x in enumerate(q) if x["q"].startswith("What is the approval chain"))
    q[i] = dict(q[i], o=["Employee approves, manager approves, payroll signs off",
                         "Employee submits, line manager (or the HCM if the manager is unavailable) approves, payroll locks the time cards",
                         "Payroll approves, then the manager signs off"],
                why="The employee submits, the line manager approves (the HCM steps in if the manager is unavailable), and "
                    "payroll locks the time cards to process pay.")
    q += [Q_HOLIDAY, Q_CORRECT]
    c["sources"] = list(c.get("sources", [])) + ['UKG (Kronos) Quick Guide: "Correcting Timesheets"',
                                                 'UKG (Kronos) Quick Guide: "Exceptions"',
                                                 "Payroll timesheet FAQs, " + FAQ]
    d = c.get("detailed")
    if d:
        d["steps"] = [dict(t=s["t"], d=s["d"], img=f"step-{i:02d}.jpg", **({"sub": list(s["sub"])} if s.get("sub") else {}))
                      for i, s in enumerate(c["steps"], 1)]
    VERIFY[SLUG] = [v for v in VERIFY.get(SLUG, []) if not any(k in v for k in (
        "Refuse or Reject", "Control Center", "increment", "delegat", "submits a time card does not approve"))] + [
        "the exact name of the Holiday Alternative pay code in the Time Off list"]

    c["docs"] = []   # the UKG links were Workforce Dimensions help on time off requests; Vanderbilt uses UKG Ready
    # the Who owns what table (What is an HCM, Who owns what) is rebuilt from governance after this runs
    import governance as G
    for b in G.BEFORE.values():
        if b.get("approves") in ("The manager approves it. Payroll locks the time cards to process them.",
                                 "The manager approves the time card. Payroll signs off."):
            b["approves"] = ("The line manager approves it, or you do if the manager is unavailable. Payroll locks the "
                             "time cards to process them.")
    G.WHO_EXTRA[:] = [(r[0], r[1], "Employees submit. The line manager approves, or you do if the manager is unavailable.",
                       "Payroll locks the time cards, then runs payroll.") if r[0] == "Weekly time card check" else r
                      for r in G.WHO_EXTRA]
    # other courses that state the time card approval chain
    for x in COURSES:
        if x["slug"] == "hcm-role-in-payroll":
            _swap_all(x, "Review time cards weekly and contact the manager before the deadline.",
                      "Review time cards weekly and contact the line manager before the Monday noon deadline. If the "
                      "manager is unavailable, fix and approve it yourself.")


def _swap_all(c, old, new):
    """Replace old with new in every string in the course (steps, tables, quiz), skipping module back-references."""
    hits = [0]
    def walk(o, seen):
        if id(o) in seen: return o
        if isinstance(o, str):
            if old in o: hits[0] += 1; return o.replace(old, new)
            return o
        if isinstance(o, dict):
            seen = seen | {id(o)}
            for k, v in o.items():
                if k != "module": o[k] = walk(v, seen)
        elif isinstance(o, list):
            seen = seen | {id(o)}
            for n, v in enumerate(o): o[n] = walk(v, seen)
        return o
    walk(c, frozenset())
    assert hits[0], (c["slug"], old[:50])


NOTES = {
    SLUG: ("Payroll edits: the line manager approves first, and if they are unavailable for any reason the HCM fixes "
           "and approves the time card before the Monday noon deadline. New steps for UKG exceptions, holiday pay "
           "(Holiday or Holiday Alternative), and correcting submitted, approved, and paid time cards, from payroll's "
           "UKG quick guides, which are attached. Links payroll's timesheet FAQs. Removed: PTO increments, the Control "
           "Center time off step, and the rule that the person who submits a time card can't approve it. Video "
           "re-voiced and re-rendered."),
    "what-is-an-hcm": "Time card approval: the HCM approves when the line manager is unavailable.",
    "hcm-role-in-payroll": "Time cards: contact the line manager before the Monday noon deadline; the HCM approves if the manager is unavailable.",
}
