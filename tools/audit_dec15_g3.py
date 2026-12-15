# Audit fixes, group 3 (Dec 15, 2026): course text changes that go with the re-cut explainers for the payroll and job change
# courses. The course text is the source of truth; where a decision changed the text, the video was changed to match.
#   ukg-time-cards: the 17 steps (two passes over the same screens) merged into 14 that follow the video page by page, and the
#     job aid rebuilt from them with one still per step. The HCM's options no longer include Approve.
#   hcm-role-in-payroll: steps 21 to 30 now read as common errors; step 26 says changing hours alone is right when pay should
#     not change (decision D3); step 4 title; step 20 points to the Costing essentials course.
#   sign-on-bonus: the intro says when this page is used for a sign-on bonus (one left off the offer).
#   off-cycle-payment: track the transaction in Created by Me on the Oracle home screen (decision D6).
#   promote: a lateral move in the same business unit is Change Assignment with reason Position Change Within a Business Unit (D2).
#   transfer-without-requisition: step 7 title and wording; the intro points to Promote for a promotion without a requisition.
# apply(COURSES, VERIFY) runs after executive_search_dec15 and before term_laws_dec14 in tools/course_content.py. Every edit
# checks the old text first, so a later change to the source fails loudly instead of being overwritten.
# Rules: no em or en dashes; fictional names only; American English.

CHANGED_ON = "Dec 15, 2026"
NOTES = {
    "ukg-time-cards": ("Steps merged from 17 to 14 so the course, the job aid, and the video follow the same order: open UKG, "
                       "filter and check the current period, follow up, the approval chain, submit for an employee (the line "
                       "manager approves, not you), enter PTO, Save, confirm, and pending time off requests."),
    "hcm-role-in-payroll": ("Steps 21 to 30 are now labeled as common errors; the hours and salary error says changing hours alone "
                            "is right when pay should not change; step 20 points to the Costing essentials course."),
    "sign-on-bonus": "The introduction now says to use this page for a sign-on bonus that was left off the offer.",
    "off-cycle-payment": "Check a transaction's status in Created by Me on the Oracle home screen.",
    "promote": ("A move to a different position at the same level in your business unit is Change Assignment with the reason "
                "Position Change Within a Business Unit; Transfer is for another business unit."),
    "transfer-without-requisition": ("Step 7 is reworded (use the day after the biweekly pay period ends as the effective date), "
                                     "and the introduction points to Promote for a promotion without a requisition."),
}


def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x


UKG_STEPS = [
    s("Open UKG from Oracle.",
      "Sign in to Oracle Cloud with your VUnetID. On the Home page, on the Me tab, under Apps, select UKG (Kronos) Timesheets. "
      "UKG opens on its Home page. If you don't see employees you support, your access isn't set up yet: contact payroll.",
      ["Don't see UKG on the Me tab? Select + under Apps; it may be one of the apps not shown."]),
    s("Open Timesheets (By Pay Period).",
      "On the UKG Home page, scroll down to Links and, under Time, select By Pay Period. Timesheets (By Pay Period) opens on the "
      "most recently completed pay period, one row per employee."),
    s("Filter to your employees.",
      "In the row under the column headings, type your business unit under Business Unit (or your work unit under Work Unit), "
      "then select Refresh (the circular arrow).",
      ["Tip: filter by Approval State to find time cards that should be submitted and aren't."]),
    s("Move to the current pay period.",
      "Use the arrows on either side of Pay Period to move to the current one. You're checking an open period, so you're looking "
      "for problems to fix before it closes, not approving yet."),
    s("Check each employee's status, punches, and exceptions.",
      "The Approval State column shows Open, Submitted, or Approved (PayPrep Ready). Open each time card to review the punches: "
      "each row is a day with In and Out punches and the hours they total. Missing punches and other problems show as "
      "exceptions, in color. Ask the line manager to resolve exceptions before they approve.",
      ["Look for a missing In or Out, a scheduled workday with no punches, and unusually long or short days.",
       "Where the employee has a schedule, compare the punches with it. Not everyone has a schedule in UKG."]),
    s("Missing or late time card: contact the line manager.",
      "Email or call the line manager with the employee's name, the pay period, and what's missing (for example, \"no punches "
      "Tuesday\"). Ask them to correct and approve it before the deadline on the payroll calendar. Time cards are due by the "
      "Time Card Due deadline on the HR/Payroll Calendar; holiday weeks move it.",
      ["Follow up every week for weekly employees and every pay period for biweekly employees, until every time card shows "
       "Approved."]),
    s("An error you can't resolve: contact payroll.",
      "Give payroll the employee's name and ID, the pay period, what the time card shows, and what you expected. Payroll decides "
      "whether a correction or an off-cycle payment is needed."),
    s("Know the approval chain.",
      "The employee submits their time card and the line manager approves it: the manager's approval is the sign-off. Payroll "
      "then locks the time cards so it can pull the time from UKG into Oracle. After that, an approval can't be removed unless "
      "payroll unlocks it first.",
      ["Employee submits", "Line manager approves", "Payroll locks the time cards to process pay"]),
    s("Submit for an employee who couldn't.",
      "Check the box next to the employee and choose Submit. Then the line manager approves it, not you. Reject sends a time "
      "card back so it can be corrected. Entering time is the employee's job; you step in for a system glitch or a secondary "
      "time type, such as PTO."),
    s("Open the time card and add a row on the day.",
      "Check the box next to the employee and select View: the time card opens in Timesheet Edit. Find the day and select + to "
      "add a new row. A pay code can't go on a row that already has punches."),
    s("Enter the hours and pick the pay code.",
      "Enter From and To, in the increment the PTO policy allows. In the Time Off column, select Browse and pick the pay code, "
      "such as PTO-Vacation or PTO-Sick."),
    s("Save. Don't Submit.",
      "Scroll up and select Save at the top right. In an open period, Save only; don't Submit."),
    s("Confirm the entry saved.",
      "Close the time card and open it again. The row should show the pay code and hours. If it's missing, the save didn't go "
      "through: enter it again."),
    s("Time off requests: check what's pending.",
      "Employees request time off in UKG. The line manager approves or refuses each request in Control Center, under employee "
      "requests. Only approved time off appears on the time card, so look for requests still pending."),
]


def _swap(c, path, old, new):
    """Replace old with new in the string at c[path...]; fail if old isn't there."""
    obj = c
    for k in path[:-1]: obj = obj[k]
    cur = obj[path[-1]]
    assert old in cur, f'{c["slug"]} {path}: "{old[:60]}" not found'
    obj[path[-1]] = cur.replace(old, new)


def apply(courses, verify=None):
    by = {c["slug"]: c for c in courses}

    # ukg-time-cards: 14 steps in the video's order; the job aid is rebuilt here (videos_dec14 doesn't build this one)
    u = by["ukg-time-cards"]
    assert len(u["steps"]) == 17, len(u["steps"])
    u["steps"] = [dict(x) for x in UKG_STEPS]
    u["detailed"]["steps"] = [dict(x, img=f"step-{i:02d}.jpg") for i, x in enumerate(UKG_STEPS, 1)]

    # hcm-role-in-payroll
    h = by["hcm-role-in-payroll"]
    st = h["steps"]
    assert len(st) == 30, len(st)
    assert st[3]["t"].startswith("Errors: you fix them"), st[3]["t"]
    st[3]["t"] = "Errors: you fix the record, and work with payroll when you need more information."
    _swap(h, ["steps", 19, "d"], "Review it whenever pay changes (see Costing Management).",
          "Review it whenever pay changes. Course: Costing essentials.")
    assert st[25]["t"].startswith("Hours changed without the salary"), st[25]["t"]
    st[25]["t"] = "Hours and salary changed in separate transactions when both should change."
    st[25]["d"] = ("Changing hours alone is right when pay should not change (Change Working Hours). When both change, use "
                   "Change Assignment with Salary selected, so both change in one transaction. Course: Change Working Hours.")
    for x in st[20:30]:
        assert not x["t"].startswith("Common error"), x["t"]
        t = x["t"]
        if not t.startswith(("Amount", "Terminate")): t = t[0].lower() + t[1:]
        x["t"] = "Common error: " + t

    # sign-on-bonus: intro only (ui_comp_dec14 edits the steps later)
    _swap(by["sign-on-bonus"], ["intro", 0],
          "A sign-on bonus usually goes on the offer and the pending worker transaction, not here.",
          "A sign-on bonus usually goes on the offer and the pending worker transaction; use this page when one was left off "
          "the offer.")

    # off-cycle-payment (D6)
    o = by["off-cycle-payment"]
    assert o["steps"][0]["sub"][0].startswith("Check its status: select the bell"), o["steps"][0]["sub"][0]
    o["steps"][0]["sub"][0] = ("Check its status: open Created by Me on the Oracle home screen. It lists the transactions you "
                               "submitted and shows where each one is in approval.")

    # promote (D2); the open item stays as it is
    p = by["promote"]
    old = "Moving someone to a different position in your business unit at the same level is a transfer, not a promotion or Change Assignment."
    i = p["watch"].index(old)
    p["watch"][i] = ("Moving someone to a different position in your business unit at the same level is not a promotion: use "
                     "Change Assignment with the reason Position Change Within a Business Unit. Transfer is for a move to "
                     "another business unit.")

    # transfer-without-requisition
    t = by["transfer-without-requisition"]
    s7 = t["steps"][6]
    assert s7["t"] == "No requisition: effective date: line it up with payroll.", s7["t"]
    s7["t"] = "No requisition: line the effective date up with payroll."
    s7["d"] = ("Moving an hourly (biweekly) employee to monthly? Use the day after the biweekly pay period ends as the "
               "effective date.")
    _swap(t, ["intro", 2], "Both are submitted the same way.",
          "Both are submitted the same way. For a promotion without a requisition, use the Promote course.")
    return courses
