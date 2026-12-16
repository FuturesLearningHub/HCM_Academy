"""Transfers and promotions: email PEBC for clearance (Dec 16, 2026, course owner after a talk with the PEBC team):
HCMs don't need training on the promotion or transfer process in Oracle. Tell them to email PEBC@vanderbilt.edu for
clearance instead.

One short course replaces Promote and Transfers and promotions: with or without a requisition. Runs at the end of the
pipeline with the other retirements, so earlier layers still find the courses they edit. Old pages redirect here.
"""
import copy

CHANGED_ON = "Dec 16, 2026"
SLUG = "promotions-transfers"
RETIRED = {"promote": "Promote",
           "transfer-without-requisition": "Transfers and promotions: with or without a requisition"}
EMAIL = "PEBC@vanderbilt.edu"
SRC = "PEBC team guidance to the course owner, Dec 16, 2026: email PEBC for clearance on a transfer or promotion"
BOARD = "Diagrams from the HCM Academy explainer video. The steps are the course's own."
NOTES = {SLUG: ("New course. The PEBC team asked that HCMs email PEBC@vanderbilt.edu for clearance on a transfer or "
                "promotion, so this replaces the Promote and Transfers and promotions: with or without a requisition "
                "walkthroughs.")}

STEPS = [
    {"t": "Moving to a new job? Email PEBC.",
     "d": "A promotion is a move up to a higher job, usually with a level increase and a pay change. A transfer is a move to "
          "another job or business unit: up, across, or down. For both, email PEBC, at PEBC@vanderbilt.edu, for clearance. "
          "You don't process the move in Oracle."},
    {"t": "Say who is moving, and to what.",
     "d": "In the email, say who is moving, and to what: the employee's name and employee ID, their current job and business "
          "unit, the new job and business unit, and the date the move should take effect."},
    {"t": "Wait for clearance.",
     "d": "PEBC replies when the move is cleared. Until then, don't start Promote or Transfer in Oracle, and don't tell the "
          "employee the move is final. Answer any questions PEBC sends."},
]

COURSE = dict(
    name="Transfers and promotions: email PEBC for clearance",
    title_pre="Transfers and promotions: email PEBC for", title_em="clearance",
    time="3 min", system="Process",
    use_when="An employee is moving to a new job: a promotion, or a transfer to another job or business unit.",
    intro=["You don't process a promotion or a transfer in Oracle. When an employee is moving to a new job, your part is one "
           "email: send it to PEBC@vanderbilt.edu for clearance.",
           "Promotion: a move up to a higher job, usually with a level increase and a pay change. Transfer: a move to another "
           "job or business unit, which can be a promotion, a lateral move, or a step down. Both start with the same email."],
    watch=["Don't start a Promote, Promote and Change Position, or Transfer transaction in Oracle yourself. Email "
           "PEBC@vanderbilt.edu for clearance first.",
           "Never create a direct hire for someone who is already moving through a transfer or promotion.",
           "Moving someone to a different position at the same level within your business unit isn't a promotion or a "
           "transfer: that's Change Assignment, with the reason Position Change Within a Business Unit.",
           "Open item: confirm with PEBC what the email must include, and who processes the move in Oracle after clearance."],
    quiz=[{"q": "A manager wants to promote someone on their team. What do you do first?",
           "o": ["Submit Promote in Oracle", "Email PEBC@vanderbilt.edu for clearance", "Create a direct hire"], "a": 1,
           "why": "Promotions and transfers start with an email to PEBC for clearance, not a transaction in Oracle."},
          {"q": "An employee is moving to a job in another business unit. Who do you contact?",
           "o": ["PEBC, at PEBC@vanderbilt.edu", "Payroll", "No one: submit a Transfer yourself"], "a": 0,
           "why": "A transfer is cleared by PEBC. You don't process it in Oracle."},
          {"q": "An employee moves to a different position at the same level in your business unit. What is it?",
           "o": ["A promotion: email PEBC", "Change Assignment, reason Position Change Within a Business Unit",
                 "A transfer: email PEBC"], "a": 1,
           "why": "Same level, same business unit is not a promotion or a transfer. Use Change Assignment."}],
    video={"src": f"video/{SLUG}.mp4", "poster": f"video/{SLUG}.jpg", "title": "Transfers and promotions: email PEBC",
           "narrated": True, "kind": "board"},
    verify=["what the email to PEBC must include (the course suggests name and employee ID, current and new job and "
            "business unit, and the effective date)",
            "who processes the move in Oracle after PEBC clears it, and whether the HCM does anything more",
            "whether a pay change from a promotion still needs a document loaded to Document Records",
            "whether a move to a different position at the same level in the business unit (Change Assignment) also "
            "needs PEBC clearance"],
    before=dict(tx="Transfer or promotion",
                docs=[], docs_none="None in Oracle. You email PEBC@vanderbilt.edu for clearance.",
                submits="You email PEBC@vanderbilt.edu for clearance. You don't process it in Oracle",
                checks=["It is a promotion or a transfer, not a same-level move within your business unit (that is "
                        "Change Assignment).",
                        "The email names the employee and employee ID, the current and new job and business unit, and "
                        "the effective date.",
                        "Nothing is started in Oracle and nothing is promised to the employee until PEBC replies."],
                approves="PEBC clears the move.",
                then="To confirm with PEBC: who processes the move in Oracle after clearance."),
)


def _swap(x, names, newname):
    if isinstance(x, str):
        for slug in RETIRED:
            x = x.replace(f"../{slug}/", f"../{SLUG}/").replace(f"/courses/{slug}/", f"/courses/{SLUG}/")
        for n in names:
            x = x.replace(n, newname)
        return x
    if isinstance(x, list): return [_swap(v, names, newname) for v in x]
    if isinstance(x, tuple): return tuple(_swap(v, names, newname) for v in x)
    if isinstance(x, dict): return {k: (_swap(v, names, newname) if k not in ("slug", "src", "poster", "img") else v) for k, v in x.items()}
    return x


def apply(courses, verify):
    import governance as G
    by = {c["slug"]: c for c in courses}
    h = copy.deepcopy(by["transfer-without-requisition"])
    h["slug"] = SLUG
    for k in ("pending", "steps_title", "table", "videos"): h.pop(k, None)
    h.update({k: copy.deepcopy(COURSE[k]) for k in ("name", "title_pre", "title_em", "time", "system", "use_when", "intro",
                                                   "watch", "quiz", "video")})
    h["steps"] = copy.deepcopy(STEPS)
    h["sources"] = [SRC]
    h["docs"] = []
    h["detailed"] = {"title": f"{COURSE['name']}, step by step", "source": BOARD,
                     "steps": [dict(copy.deepcopy(x), img=f"step-{i:02d}.jpg") for i, x in enumerate(STEPS, 1)]}
    i = courses.index(by["promote"])
    courses.insert(i, h)
    # Other courses: links and course names point to the new course. Only full course names are swapped, never the
    # Oracle action names (Promote, Transfer).
    names = ["Transfers and promotions: with or without a requisition", "the Promote course"]
    for c in courses:
        if c["slug"] in RETIRED or c["slug"] == SLUG: continue
        new = _swap(c, names, COURSE["name"])
        if new != c:
            c.clear(); c.update(new)
            NOTES[c["slug"]] = "References to the retired promotion and transfer courses now point to Transfers and promotions: email PEBC for clearance."
    courses[:] = [c for c in courses if c["slug"] not in RETIRED]
    for s in RETIRED:
        G.BEFORE.pop(s, None); verify.pop(s, None)
    G.BEFORE[SLUG] = copy.deepcopy(COURSE["before"])
    G.WHO_SKIP.discard("promote")
    G.WHO_EXTRA[:] = [r for r in G.WHO_EXTRA if not r[0].startswith("Transfer or promotion")]
    verify[SLUG] = list(COURSE["verify"])
    return courses
