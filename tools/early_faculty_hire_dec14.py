# Early faculty hire and pre-employment payments, published from the Benefits team guidance (Aug 2022) and the College of Arts &
# Science HCM reference guide built from it (Dec 14, 2026). It replaces the "Faculty" coming-soon lesson in Faculty & Academic
# Appointments. There is no recording of the hire flow, so the explainer screens are rebuilt from Vanderbilt's Oracle screens seen in
# other HCM recordings (home, Show More, the guided flows, Individual Compensation) and the standard Oracle Hire an Employee flow;
# the course page says so. Answers from the course owner on Dec 14, 2026: rebuild the screens as for FERDC; cover all three
# scenarios. apply(COURSES, VERIFY) runs before modules.apply in tools/course_content.py. Rules: no em or en dashes; no
# individual names.
import copy
from courses_researched import COURSES_R

SLUG = "early-faculty-hire"
CHANGED_ON = "Dec 14, 2026"
SOURCE = ("HCM reference guide: Early Faculty Hire & Pre-Employment Payments, College of Arts & Science, from Benefits team "
          "guidance, Aug 2022")
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM. Names are fictional. The Hire an Employee pages "
       "were rebuilt from the reference guide and standard Oracle, not recorded, so check labels against your screen.")
NOTES = {
    SLUG: ("New course from the Early Faculty Hire & Pre-Employment Payments reference guide: paying a relocation amount or signing "
           "bonus before the start date. Not benefits eligible: a 99032 Compensated, Pre-Employee affiliate hire. Benefits eligible "
           "(most new faculty): hire on the first paid period with no salary, then a separate salary change. Summer eligibility: add "
           "the ABBR plan. New narrated explainer and a picture for every step."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Pick the route: is the person benefits eligible before the start date?",
      "Use this when you pay something reportable on a W-2 before the official start date, such as a relocation amount or a signing "
      "bonus. If the person should not be benefits eligible before they start, use the affiliate route (steps 2 to 9). If they should "
      "be (most new faculty), hire them early (steps 10 to 13). Summer eligibility is step 14."),
    s("Not eligible: create a position with job code 99032.",
      "Create a position for your department with job code 99032, Compensated, Pre-Employee.",
      ["Job: 99032 Compensated, Pre-Employee"]),
    s("Open Hire an Employee and set the hire date.",
      "On the Home page, go to Our Workforce, select Show More, then Hire an Employee under New Person. Enter the hire date and the "
      "legal employer.",
      ["Our Workforce > Show More > New Person > Hire an Employee"]),
    s("Enter the Social Security number, address, and date of birth.",
      "These are required when you hire the person into Oracle, even though the affiliate position needs no I-9."),
    s("Hire into the 99032 position with the affiliate attributes.",
      "In the employment details, select the 99032 position and enter these values.",
      ["Standard Hours: 0", "FTE: 0", "Regular or Temporary: Temporary", "Full Time or Part Time: Part Time",
       "Assignment Category: Affiliated Individual with no employment relationship"]),
    s("Payroll Regular Monthly, and no salary.",
      "Set the payroll relationship to Regular Monthly. Do not enter a salary.",
      ["Payroll: Regular Monthly", "Salary: none"]),
    s("Add the payment in Compensation.",
      "Enter the supplemental payment through the compensation option. The choices are Lump Sum Payment, Sign on Bonus, and "
      "Relocation.",
      ["Lump Sum Payment", "Sign on Bonus", "Relocation"]),
    s("Background check only for more than five days of access.",
      "A background check is required only if the person needs access to people, buildings, or systems for more than five days. "
      "Otherwise the affiliate position needs no background check and no I-9."),
    s("After approval: costing, direct deposit, then rehire at the start.",
      "After the hire is fully approved, set up costing for the payment. If the person cannot get into Oracle to enter direct "
      "deposit, send a form to Payroll at payroll@vanderbilt.edu. When employment begins, terminate the affiliate record and rehire "
      "the person into their actual position.",
      ["Costing for the payment, after full approval", "Direct deposit form: payroll@vanderbilt.edu",
       "At the start: terminate the affiliate record, rehire into the real position"]),
    s("Eligible: the hire date on the appointment letter. Payroll details and Compensation on, Salary off. Payroll: Academic Monthly.",
      "Submit a Hire an Employee transaction. The hire date matches the date on the faculty member's appointment letter "
      "(also called the contract or offer letter). Use the "
      "payroll relationship for the academic year, such as Academic Monthly.",
      ["Hire date: the date on the appointment letter", "Payroll: the academic year relationship (for example, Academic Monthly)"]),
    s("No salary yet: add Individual Compensation and the appointment type.",
      "Leave the salary out of the hire. Add Individual Compensation with the right plan and option, such as Lump Sum Payment, and "
      "select the correct Faculty Appointment Type."),
    s("Fully eligible below 0.75 FTE: full-time, the real FTE, Partial Load.",
      "If the faculty member should be fully benefits eligible but works less than 0.75 FTE, enter them as full-time, enter the "
      "correct FTE, and select Faculty-Full Status Partial Load as the Faculty Appointment Type."),
    s("Then a separate salary change for the academic year.",
      "Submit a separate salary transaction (Manage Salary; Change Salary in Quick Actions) effective the first pay period of the "
      "academic year."),
    s("Summer eligibility: hire when eligibility starts, and add ABBR.",
      "If the faculty member becomes benefits eligible in the summer before the contract starts, use the hire date on the "
      "appointment letter, when eligibility begins. Add Individual Compensation for the Annual Base Benefit Rate (ABBR) plan and option, with their salary "
      "amount."),
    s("Track the approval in Created by Me.",
      "Open Created by Me on the Oracle home screen to see where each transaction is. Questions go to Employee Records at "
      "HRIS-VU@vanderbilt.edu."),
]

COURSE = dict(
    title_pre="Early faculty", title_em="hire", name="Early faculty hire", time="9 min",
    intro=["Sometimes you pay a new hire before their official start date: a relocation amount or a signing bonus that is reported "
           "on a W-2.",
           "How you do it depends on one question: should the person be benefits eligible before they start? If not, you hire them "
           "into a 99032 affiliate position. If so, which is most new faculty, you hire them early, with no salary until the "
           "academic year."],
    use_when="You need to pay a relocation amount, signing bonus, or other W-2 payment to a new faculty member (or other new hire) before their official start date.",
    steps=STEPS,
    watch=["Pick the route by benefits eligibility before the start date, not by the type of payment.",
           "Never put a salary on an early hire. Benefits eligible faculty get a separate salary change for the academic year.",
           "Affiliate route: terminate the affiliate record and rehire into the real position when employment begins.",
           "This guidance dates from August 2022. Confirm current procedures with Employee Records (HRIS-VU@vanderbilt.edu)."],
    quiz=[dict(q="A new hire should not be benefits eligible before the start date, but gets a signing bonus. Which job code?",
               o=["9960", "99032 Compensated, Pre-Employee", "The real faculty job"], a=1,
               why="The not-eligible route uses a 99032 Compensated, Pre-Employee position."),
          dict(q="For a benefits eligible new faculty member, what hire date do you use?",
               o=["The date on their appointment letter, contract, or offer letter", "The first period they get paid",
                  "The date they accepted the offer"], a=0,
               why="The hire date matches the date on the appointment letter. Contract, offer letter, and appointment letter "
                   "mean the same thing here."),
          dict(q="When does a benefits eligible early hire get a salary?",
               o=["On the hire", "Through a separate salary change effective the first pay period of the academic year", "Never"], a=1,
               why="Leave salary off the hire and submit a separate salary change for the academic year."),
          dict(q="A fully benefits eligible faculty member works 0.6 FTE. What appointment type?",
               o=["Faculty-Full Status Partial Load", "Part-time faculty", "Affiliated Individual"], a=0,
               why="Enter them full-time with the correct FTE, and select Faculty-Full Status Partial Load.")],
    video={"src": "video/early-faculty-hire.mp4", "poster": "video/early-faculty-hire.jpg",
           "title": "Early faculty hire and pre-employment payments in Oracle HCM", "narrated": True, "kind": "sim"},
    aid="Early faculty hire, step by step",
    verify=["the Hire an Employee pages, which were rebuilt from standard Oracle in the Vanderbilt look",
            "who approves the early hire and the 99032 position",
            "where Faculty Appointment Type sits on the hire",
            "that the August 2022 guidance is still current"],
    before=dict(tx="Hire before the start date", docs=[("Offer letter with the payment amount", "Attach")], cutoff="monthly",
                submits="You",
                checks=["Is the person benefits eligible before the start date?",
                        "The payment: relocation, signing bonus, or another lump sum."],
                approves="Your hire approval path. Confirm with Employee Records.",
                then="Affiliate route: costing after approval, and terminate and rehire at the start. Eligible route: a separate salary change."),
)

def apply(courses, verify):
    import governance as G
    if SLUG not in {c["slug"] for c in courses}:
        c = copy.deepcopy({x["slug"]: x for x in COURSES_R}["hire-faculty"])
        c["slug"] = SLUG
        c.pop("pending", None); c.pop("table", None)
        courses.append(c)
    c = courses[[x["slug"] for x in courses].index(SLUG)]
    c.update({k: COURSE[k] for k in ("title_pre", "title_em", "name", "time", "intro", "use_when", "steps", "watch", "quiz", "video")})
    c["sources"] = [SOURCE]
    c["docs"] = []
    c["detailed"] = {"title": COURSE["aid"], "source": SIM,
                     "steps": [{"t": x["t"], "d": x["d"], "img": f"step-{i:02d}.jpg"} for i, x in enumerate(STEPS, 1)]}
    G.BEFORE.setdefault(SLUG, {}).update(COURSE["before"])
    verify[SLUG] = COURSE["verify"]
    return courses
