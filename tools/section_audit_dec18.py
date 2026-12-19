"""Section audit answers, foundations and leave (Dec 18, 2026).

Source: the reviewers' answers in HCM_Academy_Topics_and_Courses_Dec16.xlsx ("Updates"). Each answered open item or
check is applied and closed; checks the reviewers removed without an answer are closed too.

- Oracle HCM structure: HCM access is scoped to the business unit; work unit is the on-screen label for a department;
  the legal employer is always The Vanderbilt University; staff typically hold one assignment, while students,
  faculty, and other worker types can hold more; grades are not used (growth stream and level identify positions in
  the job architecture); the VUIT business unit org chart does not exist and is removed.
- Working in Oracle HCM: HCMs cannot withdraw transactions; to cancel one, contact the approver. The Areas of
  Responsibility request item is removed.
- FERPA: staff are enrolled in "FERPA Tutorial for Staff" in Oracle.
- Worker types and checks: PCB Operations completes I-9 Section 2, not the HCM; every affiliate on campus needs an
  Oracle record; the HCM does not decide how a student is paid.
- Leave workflows: the Leave team approves every absence beyond regular PTO; managers approve regular PTO; HCMs do
  not act on leave requests in the bell.
- FMLA: the Leave team approves and sends the details; the HCM enters intermittent occurrences from them; FMLA is
  tracked in hours; every absence also needs a leave status change; the supporting document is the Leave team's
  formal document.
- Exempt time off: only managers approve it; full (8 hours) or half (4 hours) days only; the eligible leave types.
- What is an HCM, Payroll essentials, Off-cycle: answered checks closed; the DOL links were each opened and work.

The five videos that teach these points (structure, worker types, FMLA, leave workflows, exempt time off) were
re-voiced and re-rendered first (video first, then steps); step titles are their captions.
"""

CHANGED_ON = "Dec 18, 2026"


def _c(COURSES, slug):
    return next(x for x in COURSES if x["slug"] == slug)


def _step(c, i, **kw):
    """Edit step i in steps and in the detailed (job aid) copy. sub=None removes the sub-bullets."""
    for steps in (c["steps"], (c.get("detailed") or {}).get("steps")):
        if not steps:
            continue
        s = steps[i]
        for k, v in kw.items():
            if v is None:
                s.pop(k, None)
            else:
                s[k] = list(v) if isinstance(v, list) else v


def _watch(c, drop=(), add=()):
    c["watch"] = [w for w in c["watch"] if not any(k in w for k in drop)] + list(add)


def _verify(VERIFY, slug, drop=(), add=()):
    VERIFY[slug] = [v for v in VERIFY.get(slug, []) if not any(k in v for k in drop)] + list(add)


def _swap(o, old, new):
    """Replace text everywhere in a course (skips the module back-reference)."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "module":
                continue
            if isinstance(v, str):
                o[k] = v.replace(old, new)
            else:
                _swap(v, old, new)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                o[i] = v.replace(old, new)
            else:
                _swap(v, old, new)


def _structure(COURSES, VERIFY):
    c = _c(COURSES, "hcm-structure")
    _step(c, 0, d="The enterprise is Vanderbilt as a whole in Oracle. The legal employer is the organization that is "
                  "legally the employer: it hires the person, pays them, and reports their taxes. At Vanderbilt, the "
                  "legal employer is always The Vanderbilt University.")
    _step(c, 1, d="A business unit (BU) is a large part of Vanderbilt that does its own HR and finance processing. Your "
                  "HCM access is scoped to your business unit. A work unit is a smaller group inside a business unit, "
                  "where people are organized and, by default, costed.",
          sub=["Work Unit is the label you see on screen for a department.",
               "Several teams can share a single work unit."])
    _step(c, 2, d="A work relationship is the link between a person and a legal employer, for example as an employee or "
                  "a nonworker. Each work relationship holds one or more assignments. Staff typically hold one "
                  "assignment. Students, faculty, and other worker types can hold more than one.")
    _step(c, 4, d="Vanderbilt does not use grades. Positions are identified by their growth stream and level in the "
                  "job architecture. A person's actual salary is recorded on the assignment.")
    q = c["quiz"]
    q[0] = dict(q[0], o=["On the person record", "On the assignment", "On the growth stream"])
    q[4] = dict(q[4], o=["Working hours", "Job code", "Growth stream"])
    _watch(c, drop=("scoped to the business unit or the work unit", "which position fields sync",
                    "whether grades will be used", "org chart of business units", "Departmental Playbook"),
           add=["The Departmental Playbook costing report is covered in the Costing and Records section."])
    _verify(VERIFY, "hcm-structure", drop=("work unit' is the on-screen label", "employment model",
                                          "position attributes", "org chart from VUIT", "Departmental Playbook"))


def _quick_actions(COURSES, VERIFY):
    c = _c(COURSES, "quick-actions-person-info")
    c["intro"] = [x.replace("what Withdraw and Request More Information do",
                            "what Request More Information does") for x in c["intro"]]
    _step(c, 10, t="Need to cancel or change a transaction in approval? You can't withdraw it. Contact the approver it's waiting on.",
          d="HCMs can't withdraw a transaction once it is submitted. It goes to the approvers. To cancel or change it, "
            "contact the approver it is waiting on (Created by Me shows who), and agree on the fix before the "
            "payroll cutoff.", sub=None)
    q = c["quiz"]
    i = next(i for i, x in enumerate(q) if x["q"].startswith("You spot an error in a transaction that is still pending"))
    q[i] = dict(q[i], o=["Wait for it to be approved, then fix it", "Contact the approver it is waiting on",
                         "Submit a second transaction"], a=1,
                why="HCMs can't withdraw a submitted transaction. Contact the approver to cancel or change it.")
    _watch(c, drop=("Areas of Responsibility", "approval chains by transaction type", "area of responsibility"),
           add=["You can't withdraw a submitted transaction. To cancel or change it, contact the approver it is waiting on."])
    _verify(VERIFY, "quick-actions-person-info", drop=("can withdraw their own", "approval chains by transaction type",
                                                       "past or future date"))
    _watch(c, drop=("as of a past or future date",))


def _ferpa(COURSES, VERIFY):
    c = _c(COURSES, "ferpa-for-staff")
    _watch(c, drop=("FERPA training HCMs must take",),
           add=['Staff are enrolled in "FERPA Tutorial for Staff" in Oracle. It covers how to work with student '
                "records, and related questions."])
    _verify(VERIFY, "ferpa-for-staff", drop=("Required FERPA training", "classifies student worker"))


def _i9(COURSES, VERIFY):
    c = _c(COURSES, "i9-background-by-worker-type")
    _step(c, 9, d="Paid employees need an I-9. Staff and faculty also need a background check. Affiliates need a "
                  "background check only. Every affiliate who will be on campus needs an Oracle record, so they can be "
                  "granted access to buildings and network systems.")
    _step(c, 11, d="The employer reviews the employee's documents in person and completes Section 2 within three "
                   "business days. At Vanderbilt, PCB Operations completes Section 2, not the HCM. If the job lasts "
                   "fewer than three business days, finish it on day one.")
    _watch(c, drop=("who completes Section 2", "every type of campus affiliate"),
           add=["You don't decide how a student is paid. The business unit, manager, or People Advisors decide, and "
                "give you the details to hire or add the student worker or affiliate."])
    _verify(VERIFY, "i9-background-by-worker-type", drop=("Who completes I-9 Section 2", "How remote hires",
                                                          "paying students for services"))


def _leave_workflows(COURSES, VERIFY):
    c = _c(COURSES, "leave-workflows")
    c["intro"] = ["At Vanderbilt, the Leave team approves every absence beyond regular PTO, and managers approve regular "
                  "PTO. Know the statuses and where to look, so you can answer: where is my leave?"] + list(c["intro"][1:])
    _step(c, 1, d="Regular PTO (sick and vacation) routes to the employee's line manager. Every other absence, such as "
                  "FMLA or parental leave, goes to the Leave team, which approves it.")
    _step(c, 2, d="The employee and manager submit the request to the Leave team. The Leave team completes the requests "
                  "and approvals, then sends the details to you, so you can record the leave and update the leave "
                  "status. You don't approve leave requests in the notifications bell.")
    _step(c, 3, d="It lists the requests you submitted and their current approver. Open the absence to see its status.")
    q = c["quiz"]
    q[1] = dict(q[1], q="Who approves an absence beyond regular PTO, such as FMLA?",
                o=["The employee's line manager", "The Leave team", "The HCM who entered it"], a=1,
                why="The Leave team approves every absence beyond regular PTO. Managers approve regular PTO.")
    _watch(c, drop=("approval routing for each absence type", "pending review by the Leave SME"),
           add=["You don't act on leave requests in the bell. The Leave team approves, then sends you the details to "
                "record the leave and update the leave status."])
    _verify(VERIFY, "leave-workflows", drop=("Approval routing", "expire or escalate", "see and act on requests",
                                             "withdrawals of approved absences", "Leave SME"))
    c["pending"] = "Built from Oracle documentation, with answers from the Leave team. Confirm the open items before release."


def _fmla(COURSES, VERIFY):
    c = _c(COURSES, "fmla-tmla-transactions")
    c["use_when"] = "The Leave team has approved an FMLA leave and sent you the details to record in Oracle."
    _step(c, 0, d="The employee and manager submit the leave request to the Leave team. The Leave team approves it, then "
                  "sends you the details for reporting and the leave status update. Read their document. Continuous "
                  "means one block of time off. Intermittent means separate blocks of time for one qualifying reason. "
                  "Reduced schedule means fewer hours per day or week.")
    _step(c, 3, d="You, the HCM, enter each occurrence on its date from the Leave team's documentation. FMLA is tracked "
                  "in hours, and only the time actually taken counts against the entitlement. Do not book the whole "
                  "approval period as one block.")
    _step(c, 4, d="Include the supporting document: the formal document from the Leave team that names the type of "
                  "leave and the timeframe the person will be out.")
    _step(c, 5, d="An absence you submit starts in a Submitted or Awaiting approval status. Track it in Created by Me "
                  "until it is approved. Every absence also needs a leave status change on the assignment (course: "
                  "Leave status updates).")
    q = c["quiz"]
    q[0] = dict(q[0], o=["One absence covering the full six months", "One absence per treatment day, with the actual hours taken",
                         "Nothing until the six months are over"],
                why="This is intermittent leave. You enter each occurrence in hours from the Leave team's documentation; "
                    "only the time actually taken counts against FMLA.")
    q.append({"q": "You entered an approved continuous FMLA absence. What else does it need?",
              "o": ["Nothing else", "A leave status change on the assignment", "A new position"], "a": 1,
              "why": "Every absence also needs a leave status change."})
    _watch(c, drop=("which Oracle absence types Vanderbilt uses", "pending review by the Leave SME",
                    "where leave and accommodation records are stored", "assignment statuses used during a leave"),
           add=["Every absence also needs a leave status change on the assignment."])
    _verify(VERIFY, "fmla-tmla-transactions", drop=("Who enters intermittent", "hours or days", "leave status change",
                                                    "Leave SME", "Our Workforce Absences app"))
    c["pending"] = "Built from Oracle documentation, with answers from the Leave team. Confirm the open items before release."


def _exempt(COURSES, VERIFY):
    c = _c(COURSES, "exempt-time-off")
    c["intro"] = ["Exempt (monthly) employees' time off is managed in Oracle, not UKG. Only managers approve it. You "
                  "review it, follow up on its approval, and enter it on someone's behalf when needed."] + list(c["intro"][1:])
    c["use_when"] = "You need to review, follow up on, enter, or correct time off for an exempt employee."
    _step(c, 1, d="Absence Balance shows what the person has available in each plan. Add Absence also shows the balance "
                  "once you pick an absence type.",
          sub=["Exempt employees are eligible for regular PTO (sick and vacation), FMLA, Parental Leave, and short and "
               "long term disability (STD and LTD)."])
    _step(c, 3, d="Managers approve exempt time off from their notifications. You don't approve it. If a request still "
                  "shows Awaiting approval in Existing Absences as the cutoff nears, follow up with the manager.")
    _step(c, 4, d="Pick the absence type, enter the start and end dates, and enter full days (8 hours) or half days "
                  "(4 hours) only. Add a reason or attachment if the type requires it, and submit.")
    q = c["quiz"]
    q[1] = dict(q[1], q="Where do you see what an exempt employee has available before entering time off?")
    q.append({"q": "An exempt employee needs two hours off for an appointment. How is it entered?",
              "o": ["As 2 hours", "As a half day (4 hours)", "In UKG"], "a": 1,
              "why": "Exempt time off is entered only in full days (8 hours) or half days (4 hours)."})
    q.append({"q": "Who approves exempt time off?", "o": ["The HCM", "Only the manager", "Payroll"], "a": 1,
              "why": "Only managers approve exempt time off. You follow up if it is still awaiting approval."})
    _watch(c, drop=("which quick actions HCMs see", "pending review by the Leave SME"),
           add=["Only managers approve exempt time off. Full days (8 hours) or half days (4 hours) only."])
    _verify(VERIFY, "exempt-time-off", drop=("Which absence quick actions", "HCMs approve exempt", "Absence types and plans",
                                             "partial days", "Leave SME", "Our Workforce Absences app"))
    c["pending"] = "Built from Oracle documentation, with answers from the Leave team. Confirm the open items before release."


def _what_is(COURSES, VERIFY):
    c = _c(COURSES, "what-is-an-hcm")
    _step(c, 6, t="Compensation and the People Advisors create requisitions, then pass them to you.",
          d="Compensation and the People Advisors work to create requisitions. Then they pass the requisition to you, "
            "the HCM, to create the position and the transactions that follow.", sub=None)
    q = c["quiz"]
    i = next(i for i, x in enumerate(q) if x["q"].startswith("A promotion came from a posted requisition"))
    q[i] = {"q": "Who creates requisitions?",
            "o": ["You, the HCM, on your own", "Compensation and the People Advisors", "The employee's new manager"],
            "a": 1, "why": "Compensation and the People Advisors create requisitions, then pass them to you to create "
                           "the position and the transactions that follow."}
    _verify(VERIFY, "what-is-an-hcm", drop=("approval chains by transaction type", "who enters costing",
                                            "processes moves from a requisition"))


def _payroll(COURSES, VERIFY):
    c = _c(COURSES, "hcm-role-in-payroll")
    _watch(c, drop=("Process separately", "keep up with late and missing time cards"))   # answered by the UKG edits
    c["watch"] = [w.replace(" Payroll is documenting these.", "")
                  .replace("Vanderbilt's rule on whether paid time off and holidays count toward overtime, and which "
                           "seven days make the overtime workweek.", "Which seven days make Vanderbilt's overtime workweek.")
                  for w in c["watch"]]
    _verify(VERIFY, "hcm-role-in-payroll", drop=("Process separately", "PTO and holiday hours count toward overtime",
                                                 "each DOL link opens", "who to contact for corrections",
                                                 "Bonus is an Option"))


def _off_cycle(COURSES, VERIFY):
    _verify(VERIFY, "off-cycle-payment", drop=("full Assignment Category and Entity lists",))


def apply(COURSES, VERIFY):
    for f in (_structure, _quick_actions, _ferpa, _i9, _leave_workflows, _fmla, _exempt, _what_is, _payroll, _off_cycle):
        f(COURSES, VERIFY)


NOTES = {
    "hcm-structure": "Section audit answers: access scoped to the business unit, work unit is the on-screen label, "
                     "legal employer The Vanderbilt University, assignments by worker type, no grades (growth stream "
                     "and level), VUIT org chart removed. Video re-voiced.",
    "quick-actions-person-info": "Section audit answers: HCMs can't withdraw; contact the approver. Areas of "
                                 "Responsibility request item removed.",
    "ferpa-for-staff": 'Section audit answers: staff take "FERPA Tutorial for Staff" in Oracle.',
    "i9-background-by-worker-type": "Section audit answers: PCB Operations completes I-9 Section 2; every on-campus "
                                    "affiliate needs an Oracle record; the HCM doesn't decide student pay. Video re-voiced.",
    "leave-workflows": "Section audit answers: the Leave team approves beyond regular PTO; managers approve PTO; HCMs "
                       "don't act in the bell. Video re-voiced.",
    "fmla-tmla-transactions": "Section audit answers: Leave team approval chain, HCM enters intermittent time in hours, "
                              "leave status change for every absence, Leave team's formal document. Video re-voiced.",
    "exempt-time-off": "Section audit answers: only managers approve; full or half days only; eligible leave types. "
                       "Video re-voiced.",
    "what-is-an-hcm": "Section audit answers: Compensation and the People Advisors create requisitions, then pass them to the HCM to create the position (replaces Recruiting and central HR).",
    "hcm-role-in-payroll": "Section audit answers: DOL links checked; answered checks closed.",
    "off-cycle-payment": "Section audit answers: answered check closed.",
}
