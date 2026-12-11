# Direct Reports, rebuilt from the HCM recording "Managing Direct Reports Transfers in Oracle" (Dec 11, 2026).
# The recording walks the Redwood Direct Reports pages on Vanderbilt's Oracle. Answers from the course owner on the same
# day: approval goes to the BU-E approver, then HRIS; the three reasons are taught as below; the email or document that
# approves the move is required; the course keeps its earlier points (one person or a team, before a termination, 50 at a time).
# apply(COURSES, VERIFY) runs after resignation_dec11 in tools/course_content.py. Rules: no em or en dashes; no individual names.

CHANGED_ON = "Dec 11, 2026"
SLUG = "direct-reports"
SOURCE = "HCM recording: Managing Direct Reports Transfers in Oracle, Dec 2026"
NOTES = {SLUG: ("Rebuilt from the HCM recording of a Direct Reports move in Vanderbilt's Oracle: Info to include, When and why "
                "(Manager Change, with the three reasons and when to use each), Existing reports (Select All or individuals), the "
                "proposed manager, removing anyone who should stay, the Direct reports page, and Comments and attachments with the "
                "required email or document; approval goes to your BU-E approver, then HRIS. New narrated explainer video and a "
                "picture for every step in the job aid.")}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Decide: one employee or a team?",
      "To change the manager for one person, use Change Manager on that person. To move several people who report to the same "
      "manager, use Direct Reports on their current manager.",
      ["One person: Change Manager", "Several of a manager's reports: Direct Reports"]),
    s("Get the email or document that approves the move.",
      "Before you open Oracle, get the email or document that says which people move, from which manager to which manager, and "
      "why. It is required: you attach it for the approvers."),
    s("Open Direct Reports and select the current manager.",
      "On the Home page, go to Our Workforce. Under Quick Actions, select Show More, then Direct Reports under Employment. Search "
      "for the current manager, the person whose reports are moving, and select their name.",
      ["Our Workforce > Show More > Employment > Direct Reports", "Search: the current manager's name"]),
    s("Info to include: select Comments and attachments.",
      "The first page asks what to include. Select Comments and attachments, so you can add your comment and the approving "
      "email for the approvers. Then select Continue."),
    s("When and why: set when the changes start.",
      "Enter the date the new manager takes over, such as the Monday the move starts. If the current manager is leaving, use a "
      "date on or before their last day. What's the way to make these changes fills in as Manager Change, the only action here."),
    s("Choose why you are making the changes.",
      "Pick the reason that fits, then select Continue.",
      ["Change Line Manager: most moves", "End of Assignment for Manager: the manager is leaving or ending their assignment",
       "Correct Invalid Supervisor Assignments Process: only to fix a wrong manager on record"]),
    s("Existing reports: Select All, or select the people who move.",
      "The page lists everyone who reports to the manager on that date. Select All to move the whole team, or check only the "
      "people who move. Total Reports Selected shows how many you picked."),
    s("Search for the proposed manager and select them.",
      "Below the list, type the new manager's name in Search for proposed manager, then select them from the list. Check the "
      "job and work unit to pick the right person."),
    s("Check the Proposed Managers list. Remove anyone who stays.",
      "Proposed Managers shows the new manager with the people you selected. If someone shouldn't move, select the delete icon "
      "next to them: they stay with their current manager. When it's right, select Continue."),
    s("Direct reports: add people only if needed.",
      "This page adds people as reports to the current manager. When you are only moving people away from them, leave it empty "
      "and select Continue."),
    s("Add a comment, attach the approving email, and Submit.",
      "On Comments and attachments, add a comment such as: Manager change for employees, effective 12/14/2026. Drag and drop "
      "the email or document that approves the move. Then select Submit."),
    s("Approval: your BU-E approver, then HRIS.",
      "The change goes to your business unit entity (BU-E) approver, then HRIS. Once HRIS approves it, the moved employees "
      "report to the new manager from the start date."),
    s("Track the approval in Created by Me.",
      "Open Created by Me on the Oracle home screen: it lists the transactions you submitted and shows where each one is in approval."),
    s("After approval, check the moved employees in Employment Info.",
      "Open a few of the moved employees in Employment Info and confirm their manager on the start date."),
]

INTRO = ["The Direct Reports action moves some or all of a manager's reports to a different manager in one transaction. You "
         "work from the current manager's record, not each employee's.",
         "Do it before a manager leaves or changes jobs, so approvals and time card sign off keep going to someone who is still there."]

WATCH = ["Do this before you terminate the manager. Reports left on a terminated manager leave approvals with no one to act on them.",
         "The approving email or document is required. Attach it on Comments and attachments.",
         "Oracle moves at most 50 reports at a time on these pages. Split larger teams into batches.",
         "Open item: confirm whether a new manager needs a manager role or UKG approver setup at Vanderbilt; Oracle notes the Direct "
         "Reports task does not grant manager roles."]

QUIZ = [
    dict(q="A manager with eight reports is retiring. Which action moves the team?",
         o=["Change Manager on each report", "Direct Reports on the retiring manager", "Terminate Employment on the manager first"], a=1,
         why="Direct Reports moves a manager's reports in one transaction, from the manager's record."),
    dict(q="Five of a manager's twelve reports move to a new manager. What do you select on Existing reports?",
         o=["Select All", "Only the five who move", "Nobody; add them on the Direct reports page"], a=1,
         why="Check only the people who move. Anyone you don't select stays with their current manager."),
    dict(q="Which reason fits a manager who is leaving Vanderbilt?",
         o=["Change Line Manager", "End of Assignment for Manager", "Correct Invalid Supervisor Assignments Process"], a=1,
         why="End of Assignment for Manager is for a manager who is leaving or ending their assignment."),
    dict(q="What must you attach before you submit?",
         o=["Nothing", "The email or document that approves the move", "Each employee's offer letter"], a=1,
         why="The approving email or document is required, so the approvers can see the reason."),
]

VIDEO = {"src": f"video/{SLUG}.mp4", "poster": f"video/{SLUG}.jpg", "title": "Moving direct reports in Oracle HCM",
         "narrated": True, "kind": "sim"}
AID = "Moving direct reports, step by step"
SIM = "Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM. Names are fictional."

def apply(courses, verify):
    c = {x["slug"]: x for x in courses}[SLUG]
    c.update(intro=INTRO, steps=STEPS, watch=WATCH, quiz=QUIZ, time="7 min", video=VIDEO,
             use_when="Some or all of a manager's direct reports need a new manager.")
    c["sources"] = [SOURCE] + [x for x in c["sources"] if x != SOURCE]
    c["detailed"] = {"title": AID, "source": SIM,
                     "steps": [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]}
    verify[SLUG] = ["the sixth page of the Direct Reports flow (the recording shows five of six)",
                    "whether a new manager needs a manager role or UKG approver setup, and who requests it",
                    "that a regular HCM (not a super-user) sees Our Workforce and this quick action"]
    return courses
