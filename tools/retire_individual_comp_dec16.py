"""Retire three Individual Compensation courses, replaced by Add additional compensation (Dec 16, 2026, course owner):
"They are all similar processes that can be condensed into one."

Retired: Add a one-time payment (such as a sign-on bonus), Add a staff supplement, Process grossed-up individual
compensation. Runs at the end of the pipeline (after steps_follow_videos_dec16, before modules.apply), so every earlier
layer still finds the courses it edits. Any other course that names or links one of them now points to Add additional
compensation. Their old pages become redirects (build_courses writes them from RETIRED).
"""
CHANGED_ON = "Dec 16, 2026"
NEW = "additional-compensation"
RETIRED = {"sign-on-bonus": "Add a one-time payment (such as a sign-on bonus)",
           "staff-supplement": "Add a staff supplement",
           "net-one-time-stipend": "Process grossed-up individual compensation"}
NOTES = {}


def _swap(x, names, newname):
    if isinstance(x, str):
        for slug in RETIRED:
            x = x.replace(f"../{slug}/", f"../{NEW}/").replace(f"/courses/{slug}/", f"/courses/{NEW}/")
        for n in names:
            x = x.replace(n, newname)
        x = x.replace(f"Courses: {newname}; {newname}", f"Course: {newname}").replace(f"courses {newname} and {newname}", f"course {newname}")
        return x
    if isinstance(x, list): return [_swap(v, names, newname) for v in x]
    if isinstance(x, tuple): return tuple(_swap(v, names, newname) for v in x)
    if isinstance(x, dict): return {k: (_swap(v, names, newname) if k not in ("slug", "src", "poster", "img") else v) for k, v in x.items()}
    return x


def apply(courses):
    by = {c["slug"]: c for c in courses}
    newname = by[NEW]["name"]
    names = sorted({n for s, n in RETIRED.items()} | {by[s]["name"] for s in RETIRED if s in by}, key=len, reverse=True)
    keep = [c for c in courses if c["slug"] not in RETIRED]
    for c in keep:
        if c["slug"] == NEW: continue
        new = _swap(c, names, newname)
        if new != c:
            c.clear(); c.update(new)
            NOTES[c["slug"]] = "References to the retired Individual Compensation courses now point to Add additional compensation."
    courses[:] = keep
    return courses
