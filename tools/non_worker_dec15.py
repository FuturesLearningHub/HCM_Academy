# Non-workers, rebuilt from the HCM step guide and screen recording "Adding Non-Workers in Oracle" (Dec 15, 2026).
# The guide walks the real Add a Nonworker flow: Our Workforce > Quick Actions > Show More > New Person > Add a Nonworker, then
# Info to include, When and why (start date, legal employer, reason, business unit, position, nonworker type), Personal details
# (name, gender, date of birth, national identifiers), Communication info, Addresses, Position override, Assignment (Active - No
# Payroll, person type, reporting establishment, working hours), and Comments and attachments, then Submit. The recording is in a
# test environment; the explainer rebuilds its screens in the production look with fictional people. apply(COURSES, VERIFY) runs
# after feedback_dec03 in tools/course_content.py, and sets the course's video and job aid from the new steps.
# Rules: no em or en dashes; no individual names.
SLUG = "hire-non-worker"
CHANGED_ON = "Dec 15, 2026"
SOURCE = "Adding Non-Workers in Oracle, HCM guide and recording, Dec 2026"
NOTES = {
    SLUG: ("Rebuilt from the Adding Non-Workers in Oracle guide and recording: every page of the Add a Nonworker flow is a step, "
           "from Info to include to Submit. The reason is Add Contractor/Visitor or Add Student Non-Worker, most nonworkers are "
           "Not Managed by HR and Active - No Payroll, the national ID can be a placeholder number for a contractor, and the "
           "position override is where you keep or change the location, working hours, and manager."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Open Add a Nonworker from Show More.",
      "On the Oracle home page, go to Our Workforce. Under Quick Actions, select Show More. Under New Person, select Add a "
      "Nonworker. A nonworker is never a pending worker: a pending worker is someone about to become an employee.",
      ["Our Workforce > Quick Actions > Show More > New Person > Add a Nonworker",
       "Exception: RPO recruiters are added as a direct hire through Hire an Employee, because they need employee access to "
       "create offers."]),
    s("Info to include: turn on what you need.",
      "Always turn on Comments and attachments. Turn on Communication info to add an email or phone number, and Addresses to "
      "add an address. Turn on Work relationship info or Additional assignment info only when the situation needs it, for "
      "example when the person has another assignment. Then click Continue.",
      ["Comments and attachments: always", "Communication info: email and phone", "Addresses: home or tax address",
       "Work relationship info, Additional assignment info: only if needed"]),
    s("When and why: the start date and the legal employer.",
      "Enter the date the nonworker is supposed to start. For Legal Employer, the only option is The Vanderbilt University. The "
      "way to add a nonworker is Add nonworker."),
    s("Why are you adding a nonworker? Pick the reason that fits.",
      "It depends on the situation. Select the most applicable reason.",
      ["Add Contractor/Visitor (CONT_VIST)", "Add Student Non-Worker (CREATE_NW_STUDENT)"]),
    s("Business unit and position.",
      "Select the business unit the nonworker will be under. Then select the position the nonworker is associated with, such as "
      "a Non-Employee Affiliate position."),
    s("Nonworker Type: usually Not Managed by HR.",
      "Most nonworkers are not managed by HR, but it depends on the reason for the nonworker. Once everything is entered, click "
      "Continue.",
      ["Nonworker", "Not Managed by HR", "Retiree"]),
    s("Personal details: name, gender, and date of birth.",
      "The person number is generated automatically. Enter the last name and first name. If they have a preferred first name or "
      "a previous last name, enter it too. Select the gender and enter the date of birth."),
    s("Add the national identifier, then Save.",
      "Click National identifiers. Select the country and the National ID Type, then enter the number and click Save. Use the "
      "eye icon to view the number you entered, and the pencil icon to edit it. If everything looks correct, click Continue.",
      ["Social Security number, or individual taxpayer identification number (ITIN)",
       "Contractor: sometimes a placeholder number, which usually starts with a 9 (Place Holder Number)"]),
    s("Communication info: phone and email.",
      "If they gave you a phone number, add it in Phone details. For an email, click Email details, select the type, such as "
      "Home Email, enter the email, and click Save. Use the pencil icon to make changes. Then click Continue."),
    s("Addresses: search the address, then Save.",
      "Click Address. Select the country and the type of address, such as Home Address. Start typing the address in Address "
      "Search and select the match. Check the preview, click Save, then click Continue."),
    s("Position override: keep or change what comes from the position.",
      "Each attribute shows the value on the position. Leave the switch on to keep it from the position, or turn it off to set "
      "the assignment value yourself. Check Location and Working Hours.",
      ["Location: leave it on if the position's location is where they will work. Turn it off if it is not.",
       "Working Hours: if they don't reflect the person, you can adjust them later on the Assignment page."]),
    s("Manager Name: turn it off if you are not their manager.",
      "The manager defaults to you, the HCM entering the person. If you are not going to be their manager, turn Manager Name off "
      "and make that change later in the process. Then click Continue."),
    s("Assignment status: Active - No Payroll. Person type: Affiliate.",
      "The status defaults to Active - Payroll Eligible. For most nonworkers it should be Active - No Payroll, but it depends on "
      "the scenario. For Person Type, select the one that matches, such as Affiliate - Not Managed by HR.",
      ["Assignment Status: Active - No Payroll", "Person Type: Affiliate - Not Managed by HR"]),
    s("Reporting establishment, location, and working hours.",
      "For Reporting Establishment, select The Vanderbilt University. Update the location if needed. The other fields come from "
      "the position and can't be changed. Enter the working hours, such as 20, and the Working Hours Frequency, such as Weekly. "
      "Leave Overtime Period blank.",
      ["Reporting Establishment: The Vanderbilt University", "Working Hours: 20, Frequency: Weekly",
       "Overtime Period: nothing to enter"]),
    s("Add comments and attachments, then Submit.",
      "In Comments and attachments, enter a comment, such as why you are adding the person, and drag and drop any documentation. "
      "Then click Submit."),
]

COURSE = dict(
    time="8 min",
    intro=["Some people need Oracle access but aren't paid, such as visitors, contractors, and some students. Not every nonworker "
           "needs Oracle access; add one only if they need it.",
           "You add them with Add a Nonworker, a guided flow from Info to include to Comments and attachments. Most nonworkers are "
           "Not Managed by HR and Active - No Payroll, so they stay out of payroll."],
    watch=["Never use Active - No Payroll for someone who should be paid. They won't be.",
           "Most nonworkers are Not Managed by HR and Active - No Payroll, but it depends on why you are adding them.",
           "The manager defaults to you. Turn Manager Name off in Position override if you are not their manager.",
           "Affiliates on campus need a background check but not an I-9.",
           "Open item: confirm that Vanderbilt no longer uses Add a Contingent Worker.",
           "Open item: confirm whether affiliates who won't be on campus need an I-9."],
    quiz=[dict(q="Where do you add an unpaid affiliate who needs Oracle access?",
               o=["Convert them as a pending worker", "Our Workforce > Show More > New Person > Add a Nonworker",
                  "Hire an Employee"], a=1,
               why="Nonworkers are added with Add a Nonworker. They are never pending workers."),
          dict(q="You are adding a visiting contractor. Which reason do you pick?",
               o=["Add Student Non-Worker", "Add Contractor/Visitor", "Hire employment"], a=1,
               why="Pick the most applicable reason. Contractors and visitors are Add Contractor/Visitor."),
          dict(q="Which assignment status for an unpaid affiliate?",
               o=["Active - Payroll Eligible", "Active - No Payroll", "Inactive"], a=1,
               why="The status defaults to Active - Payroll Eligible. Change it to Active - No Payroll to keep them out of payroll."),
          dict(q="A contractor gives you a number that starts with a 9 instead of a Social Security number. What is it?",
               o=["A placeholder number", "An ITIN to reject", "A person number"], a=0,
               why="Some contractors give a placeholder number. Select Place Holder Number as the National ID Type."),
          dict(q="You are entering the nonworker, but you won't be their manager. What do you do in Position override?",
               o=["Leave Manager Name on", "Turn Manager Name off and change it later", "Cancel the transaction"], a=1,
               why="The manager defaults to the HCM entering the person. Turn it off and make the change later in the process.")],
    verify=["who approves an Add a Nonworker transaction after you submit, and whether you track it in Created by Me",
            "when to choose Nonworker or Retiree as the Nonworker Type, and which person type goes with each",
            "whether the New Hire Report setting (exclude) still applies: the recording leaves Work relationship info off",
            "how and when to set the real manager after you turn Manager Name off",
            "which documents to attach for a nonworker, such as the request or agreement",
            "when to choose Foreign Nationals 1042 (Tax exempt, No W-2) as the reporting establishment",
            "whether the Phone details, Addresses, and national identifier are required for every nonworker"],
)

SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, rebuilt from the HCM training recordings "
       "and standard Oracle. Names are fictional; check labels against your screen.")

def apply(courses, verify):
    c = courses[[x["slug"] for x in courses].index(SLUG)]
    c["steps"] = STEPS
    c.update({k: COURSE[k] for k in ("time", "intro", "watch", "quiz")})
    c["sources"] = [SOURCE] + [x for x in c.get("sources", []) if x != SOURCE]
    name = f"{c['title_pre']} {c['title_em']}".strip()
    c["video"] = {"src": f"video/{SLUG}.mp4", "poster": f"video/{SLUG}.jpg", "title": name, "narrated": True, "kind": "sim"}
    c["detailed"] = {"title": f"{name}, step by step", "source": SIM,
                     "steps": [{"t": x["t"], "d": x.get("d", ""), "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]}
    verify[SLUG] = COURSE["verify"] + [x for x in verify.get(SLUG, []) if "non-employment" not in x and x not in COURSE["verify"]]
    return courses
