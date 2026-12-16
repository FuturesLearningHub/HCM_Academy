"""New course: Create a position for a faculty member (Dec 16, 2026).

Source: the HCM recording "Creating Position Numbers for Faculty Appointments" (HCM Academy Support: Faculty Hiring
Processes, recorded Dec 15, 2026, with its guidde step guide). The video is the source of truth: step titles are its
captions and the text is its narration (tools/video/create-position-faculty.html and narration json).
Placed first in Faculty & Academic Appointments, before Hire a faculty member, whose step 1 sends you here.
Runs after create_position_dec16 and before video_edits_dec16. Rules: no em or en dashes; fictional names only.
"""
import copy
from faculty_dec16 import s, REC

CHANGED_ON = "Dec 16, 2026"
SLUG = "create-position-faculty"
SRC = ("HCM recording, Dec 15, 2026: Creating Position Numbers for Faculty Appointments")
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, matched to an HCM recording of a faculty "
       "position (Dec 2026). Names and numbers are fictional.")
NOTES = {"create-position": "A watch-out points faculty positions to Create a position for a faculty member.",
         "hire-faculty": "Step 1 now points to the new course Create a position for a faculty member.",
         SLUG: ("New course from the HCM recording Creating Position Numbers for Faculty Appointments: the New Position form "
                "field by field for a faculty position. New narrated video and a picture for every step.")}

STEPS = [
    s("Before you start: the signed appointment letter.",
      "It comes from your faculty affairs team, and in most schools from the dean's office. Every faculty position is unique "
      "to one faculty member: single incumbent, never pooled or shared. Create it about a month ahead, so it is approved by "
      "the hire date."),
    s("Open Positions: Our Workforce, Show More, then Positions under Workforce Structures.",
      "On the Home page, go to Our Workforce and select Show More. Under Workforce Structures, select Positions.",
      ["Our Workforce > Show More > Workforce Structures > Positions"]),
    s("Click Add Position. The New Position page opens, starting with Basic details.",
      "Cancel and Submit stay at the top of the form."),
    s("Effective date: about a month before the start date. A January 1 start uses December 1.",
      "Set the effective start date about a month before the faculty member's start date, or earlier. Then the position is "
      "ready on the hire date, even if that falls on a weekend."),
    s("Action Reason: New Position. Leave Status at Active.",
      "Set the action reason to New Position. Status defaults to Active; leave it."),
    s("Business unit: type it slowly, then select it.",
      "Start typing, slowly, and select it from the list, for example College of Arts and Science. If you type too fast, the "
      "list can miss it."),
    s("Name: paste the title from the appointment letter. Code fills in: that's the position number.",
      "Paste the title from the appointment letter, so the spelling matches. Oracle fills in Code: that is the position "
      "number you use when you hire the faculty member."),
    s("Work unit: the department.",
      "Select the department, for example 12740 - Economics."),
    s("Job: type the title or the job code, and select it.",
      "Start typing the title, such as Assistant, or type the job code, such as 2035 for Assistant Professor, and select it. "
      "Job Code fills in."),
    s("Location: the building and floor. New York or a satellite office: select the state.",
      "Use the building and floor where the faculty member will work, for example Calhoun Hall 4th Floor. For New York or one "
      "of the satellite offices, select the state."),
    s("Leave Manager blank. Assignment category: always Faculty.",
      "Leave Manager blank: it changes with the chair. Assignment category is always Faculty."),
    s("30 to 40 hours is Full time, Regular. Standard working hours: always 40.",
      "Thirty to forty hours is full time: leave Full time and Regular. Always leave Standard Working Hours at 40."),
    s("Part time: change only Working hours. 20 hours is FTE 0.5. Full time stays 40, FTE 1.",
      "For a part-time position, change only Working Hours: 20 hours makes FTE 0.5. For a full-time position, Working Hours "
      "stay at 40 and FTE is 1."),
    s("Frequency: Weekly. Hiring Status: Approved. Type: always Single incumbent. Head Count: 1.",
      "Leave both frequencies at Weekly and Hiring Status at Approved. Type is always Single incumbent: faculty positions are "
      "never pooled. Head Count stays at 1."),
    s("Leave Start Time and End Time blank. Overlap Allowed: Yes. Term/Flex: NA.",
      "Entering a start or end time has stopped hires from processing, so leave both blank. Leave Overlap Allowed at Yes. "
      "Term/Flex is required: for a faculty position, select NA."),
    s("Comments: the name, department, and hire date. Attach the signed appointment letter. Submit.",
      "Put the name, the department, and the hire date in the comment, for example: Jordan Ellis, Econ. New hire as of "
      "1/1/2027. The comment shows in the approval email. Attach the signed appointment letter, then click Submit."),
    s("Track it in Created by Me. After approval, use the position number on the hire.",
      "Open Created by Me on the Oracle home screen to see where the position is in approval. After approval the position is "
      "active, and its number is ready for the hire (see Hire a faculty member)."),
]
COURSE = dict(
    title_pre="Create a position for a", title_em="faculty member", name="Create a position for a faculty member",
    time="10 min",
    intro=["Part 1 of hiring a faculty member: create the position before you can hire them. Its number, the Code, is what "
           "you use in Part 2, Hire a faculty member. Faculty positions are unique to one person: single incumbent, never "
           "pooled or shared.",
           "It is different from Create a position for staff: there is no pre-search memo, and the signed appointment letter "
           "drives every field.",
           "Have the signed appointment letter before you start. It sets the title, the department, and the start date, and "
           "it is the attachment the approver looks for."],
    use_when="Part 1 of a faculty hire: you need a position number for a new faculty appointment, before you hire the faculty member.",
    watch=["Every faculty position is unique: single incumbent, never pooled.",
           "Attach the signed appointment letter, and make sure it is signed.",
           "Leave Manager, Start Time, and End Time blank. Start and end times have stopped hires from processing.",
           "Standard Working Hours is always 40. For part time, change only Working Hours."],
    quiz=[dict(q="A new faculty member starts January 1. What effective start date do you give the position?",
               o=["January 1", "About a month earlier, such as December 1", "The day you get the appointment letter"], a=1,
               why="Set it about a month before the start date, so the position is approved and ready by the hire date."),
          dict(q="Which Type does a faculty position use?",
               o=["Pooled", "Single incumbent", "Either, depending on the department"], a=1,
               why="Every faculty position is unique to one faculty member: always Single incumbent."),
          dict(q="A faculty position is 20 hours a week. What do you change?",
               o=["Standard Working Hours to 20", "Working Hours to 20. FTE becomes 0.5", "Nothing; FTE is always 1"], a=1,
               why="Standard Working Hours stays at 40. Change only Working Hours, and FTE follows."),
          dict(q="What do you leave blank on a faculty position?",
               o=["Manager, Start Time, and End Time", "Business Unit and Job", "Term/Flex"], a=0,
               why="Manager changes with the chair, and start and end times have stopped hires from processing. Term/Flex is "
                   "required: NA."),
          dict(q="What do you attach before you submit?",
               o=["The pre-search memo", "The signed appointment letter", "Nothing"], a=1,
               why="Faculty positions are documented with the signed appointment letter. Put the name, department, and hire "
                   "date in the comment.")],
    video={"src": "video/create-position-faculty.mp4", "poster": "video/create-position-faculty.jpg",
           "title": "Create a position for a faculty member in Oracle HCM", "narrated": True, "kind": "sim"},
    aid="Create a position for a faculty member, step by step",
    verify=["the Budget details and Grades sections, which the recording scrolls past without changing",
            "whether the effective date rule (about a month before the start) holds for every school"],
    before=dict(tx="Create a position for a faculty member", docs=[("Signed appointment letter", "Required")],
                cutoff="monthly", submits="You",
                checks=["The signed appointment letter, from faculty affairs or the dean's office.",
                        "The title, department, building and floor, and hours from the letter.",
                        "About a month before the start date."],
                approves="Your business unit approver, then central HR.",
                then="Track it in Created by Me. Use the position number on the hire."),
)


def apply(courses, verify):
    import governance as G
    by = {c["slug"]: c for c in courses}
    if SLUG not in by:
        h = copy.deepcopy(by["hire-faculty"])
        h["slug"] = SLUG
        for k in ("pending", "table", "videos"): h.pop(k, None)
        courses.append(h)
        by[SLUG] = h
    h = by[SLUG]
    h.update({k: copy.deepcopy(COURSE[k]) for k in ("title_pre", "title_em", "name", "time", "intro", "use_when", "watch",
                                                   "quiz", "video")})
    h["steps"] = copy.deepcopy(STEPS)
    h["sources"] = [SRC]
    h["docs"] = list(by["create-position"].get("docs") or [])
    h["detailed"] = {"title": COURSE["aid"], "source": SIM,
                     "steps": [dict(copy.deepcopy(x), img=f"step-{i:02d}.jpg") for i, x in enumerate(STEPS, 1)]}
    cp = by["create-position"]["watch"]
    cp.append("Faculty position? Use Create a position for a faculty member: it is Part 1 of a faculty hire, with no "
              "pre-search memo.")
    hf = by["hire-faculty"]["steps"][0]
    old = "(see Create a position)"
    assert old in hf["d"], hf["d"]
    hf["d"] = hf["d"].replace(old, "(see Create a position for a faculty member)")
    d = by["hire-faculty"].get("detailed")
    if d: d["steps"][0]["d"] = hf["d"]
    G.BEFORE[SLUG] = copy.deepcopy(COURSE["before"])
    verify[SLUG] = list(COURSE["verify"])
    return courses
