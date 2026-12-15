# Group 1 audit fixes (Dec 15, 2026): the course, its job aid, and its narrated video now say the same thing.
# Course text is the source of truth; most fixes were made in the videos (tools/video/<scene>.html and narration). This layer
# holds the few course text changes: Create a position keeps its 16 steps (one per video still) and moves its eight best
# practices to the watch-outs, and both position courses show the Show More path and get a job aid row for every step.
# apply(COURSES, VERIFY) runs before term_laws_dec14 in tools/course_content.py. Rules: no em or en dashes; no individual names.

CHANGED_ON = "Dec 15, 2026"

NOTES = {
    "create-position": ("The job aid now has one picture per step from the rebuilt video (16 steps, including Created by Me), "
                        "the path shows Show More, and the eight best practices moved to the watch-outs."),
    "update-position": ("Added the Show More path and a job aid row for tracking the approval in Created by Me, each with its "
                        "own picture from the rebuilt video."),
    "what-is-an-hcm": ("The part two video (Who owns what) was rebuilt to match the course: requisition moves, hours changes, "
                       "payroll corrections, and Created by Me."),
    "shared-calendar": ("The video now shows semi-monthly pay, the time card due column in Central time, off-cycle requests, "
                        "and tracking in Created by Me."),
    "hcm-structure": ("The video now matches the course: only Employee and Nonworker, business units can't change, grades "
                      "aren't used in Oracle, and positions are never repurposed; part two covers the data integrity reports."),
    "quick-actions-person-info": ("The part two video now tracks transactions in Created by Me, shows the bell as where approval "
                                  "tasks and FYIs arrive, and answers a request for more information."),
    "ferpa-for-staff": "The video now covers student employee records and the directory information opt-out.",
    "i9-background-by-worker-type": ("The video now shows the Compliance Request Form and waits for the cleared background "
                                     "check before a pending worker is converted."),
    "compensation-memo": ("The video now says to keep your engagement consultant informed, that VTS positions need a memo, "
                          "and that memos are good for 12 months."),
    "create-requisition": ("The video now follows the course screens: Create Requisition Using Position, Requisition Structure, "
                           "Details, and the background check Add and Select steps, plus the external search firm rule."),
    "background-checks": ("The video now shows Fingerprint Required, the background check Add and Select steps with the "
                          "HireRight accounts, and the Compliance Request Form."),
    "executive-search": "The video now says the offer and hire go through the standard Oracle process in every search model.",
}

CP_PATH_OLD = "On the Home page, go to Our Workforce, scroll to Workforce Structures, and click Positions."
CP_PATH_NEW = "On the Home page, go to Our Workforce and select Show More. Under Workforce Structures, click Positions."
UP_PATH_OLD = "Our Workforce > Workforce Structures > Positions."
UP_PATH_NEW = "Our Workforce > Show More > Workforce Structures > Positions."

# Create a position: the eight best practices (old steps 17 to 24) become watch-outs. The "Standard working hours" line stays
# word for word (assessment bank source).
CP_WATCH = [
    ("Inactivate a position you are not recruiting for, and reactivate it when you need it again, so vacant-position rosters "
     "stay accurate. Before you reuse a position, bring it up to current guidelines."),
    ("Staff jobs mapped to the job architecture use six-digit codes. Faculty jobs are outside it, and not every job has one yet, "
     "for example some student, postdoc, intern, affiliate, and contractor positions."),
    ("Request new positions through VU Compensation, not your engagement consultant: send the position description with the "
     "Vacant Reclassification/New Position Request Form or the Filled Reclassification Request Form. Requisitions need a memo "
     "from the last 12 months whose job code matches the position."),
    "Standard working hours are always 40. Put actual hours in Working hours so FTE is calculated accurately.",
    ("Use the position's primary office location, where most of the work takes place, and one location per position. The "
     "requisition's Primary Location drives pay transparency, the posted pay range, and New York's background check process."),
    "A later update to the position does not sync to an existing requisition.",
]


def _rebuild(c, n):
    c["steps"] = c["steps"][:n]
    rows = []
    for i, s in enumerate(c["steps"], 1):
        r = {"t": s["t"], "d": s["d"]}
        if s.get("sub"):
            r["sub"] = list(s["sub"])
        r["img"] = f"step-{i:02d}.jpg"
        rows.append(r)
    c["detailed"]["steps"] = rows


def _watch_before_open(c, items):
    w = c.setdefault("watch", [])
    at = next((i for i, x in enumerate(w) if x.startswith("Open item")), len(w))
    for x in items:
        if x not in w:
            w.insert(at, x)
            at += 1


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}

    cp = by["create-position"]
    assert len(cp["steps"]) == 24 and cp["steps"][14]["t"] == "Track the approval in Created by Me.", "create-position steps moved"
    assert CP_PATH_OLD in cp["steps"][1]["d"], "create-position path text not found"
    cp["steps"][1]["d"] = cp["steps"][1]["d"].replace(CP_PATH_OLD, CP_PATH_NEW)
    _rebuild(cp, 16)
    _watch_before_open(cp, CP_WATCH)

    up = by["update-position"]
    assert len(up["steps"]) == 7 and up["steps"][5]["t"] == "Track the approval in Created by Me.", "update-position steps moved"
    assert UP_PATH_OLD in up["steps"][0]["d"], "update-position path text not found"
    up["steps"][0]["d"] = up["steps"][0]["d"].replace(UP_PATH_OLD, UP_PATH_NEW)
    _rebuild(up, 7)
    return courses
