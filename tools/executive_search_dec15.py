# Executive and external search, a new course from the Executive Search Program Update recording (transcript, Dec 14, 2026) and
# the process owner's required emphasis (Dec 15, 2026). It replaces the short executive-search explainer that played as Part 2
# inside Create a requisition. The recording shows no Oracle screens, so the explainer is a process board
# (tools/video/executive-search.html). COURSE is a complete course dict with the same keys as an entry in
# tools/course_content.py COURSES; the lead wires it in (module section, nav, and removing the old Part 2 from create-requisition).
# Rules: no em or en dashes; no individual names.
SLUG = "executive-search"
CHANGED_ON = "Dec 15, 2026"
SOURCE = "Executive Search Program Update, recording transcript, Dec 14, 2026, with the process owner's required emphasis, Dec 15, 2026"
NOTES = {
    SLUG: ("New course from the Executive Search Program Update: engage internal TA before creating a PO or an Oracle "
           "requisition, agree one of three sourcing models (search firm only, split sourcing, dual full search) by asking what "
           "sourcing needs to happen within Oracle, assign the requisition by model (internal TA or the RPO recruiter), and run "
           "the offer and hire through the standard Oracle process with three gates (launch, offer, hire). Staff hires only; the "
           "regular Staff hiring process is not changing. Replaces the old executive search part of Create a requisition, which "
           "said an outside firm needs a PO requisition instead of a recruiting requisition."),
}

def s(t, d, sub=None):
    x = {"t": t, "d": d}
    if sub: x["sub"] = sub
    return x

STEPS = [
    s("Check that this process applies: a Staff hire with an external search firm.",
      "This process is for Staff hires facilitated through an external search firm. Student workers, affiliates, and faculty are "
      "not included. If you are hiring only through Oracle, with no outside firm, it is business as usual: the regular Staff "
      "hiring process through a requisition is not changing.",
      ["In scope: Staff hires that use an external search firm",
       "Not included: student workers, affiliates, and faculty",
       "Hiring only through Oracle: business as usual (see Create a requisition)"]),
    s("Do the business unit pre-work.",
      "Get the search ready before you call internal TA: finalize the position description, request the pre-search memo, secure "
      "any required approvals, and confirm the funding and the intended scope of the search.",
      ["Position description, final", "Pre-search memo, requested", "Required approvals, secured",
       "Funding and the intended scope of the search, confirmed"]),
    s("Contact internal TA before you create a PO or a requisition.",
      "At the first sign of an external search vacancy, contact the internal Talent Acquisition (TA) team. Do it before you "
      "create a purchase order (PO), before you create an Oracle requisition, and before anyone assigns a recruiter. Internal TA "
      "reviews the hiring need with you and helps you choose the sourcing approach.",
      ["The order: the hiring need, then the sourcing model, then the PO and the Oracle requisition."]),
    s("Ask one question: what sourcing needs to happen within Oracle?",
      "Rather than memorizing the models, start with this question. The answer points to the sourcing model.",
      ["None, because the firm owns the entire search: Search firm only",
       "Oracle manages internal candidate interest: Split sourcing",
       "Oracle supports internal and external sourcing: Dual full search"]),
    s("Agree the sourcing model with internal TA: the launch gate.",
      "The launch gate confirms the sourcing model, who owns recruiting, the handoffs, and who will own the offer stage. Internal "
      "TA is engaged in all three models; its role differs.",
      ["Search firm only: the firm handles sourcing, screening, scheduling, and candidate communication. Internal candidates are "
       "not sourced through Oracle. Internal TA is the Oracle recruiter in a transactional role: the selected candidate's Oracle "
       "application, the offer letter, and background check initiation.",
       "Split sourcing: the RPO manages internal candidate interest and does the recruiting work in Oracle, so the RPO is the "
       "Oracle recruiter. The firm sources external candidates on its own. Internal TA stays engaged to support collaboration.",
       "Dual full search: the RPO and the firm both run full recruiting and sourcing. The RPO owns the Oracle requisition and is "
       "the Oracle recruiter. Internal TA helps coordinate the two."]),
    s("Create the PO and the requisition, set up for the model.",
      "Once the model is agreed, vendor contracting and the rest of the setup move forward. The PO is created once the contract "
      "is in place. Set up the Oracle requisition for the agreed model, and document the sourcing roles and handoffs so everyone "
      "involved knows their part.",
      ["Search firm only: assign the requisition to internal TA",
       "Split sourcing or dual full search: assign it to the RPO recruiter"]),
    s("Sourcing runs, with internal TA embedded.",
      "Sourcing follows the agreed model, and internal TA stays embedded throughout as a consistent partner for the business "
      "unit. Internal talent is considered when appropriate.",
      ["Search firm only: TA facilitates the Oracle transactions",
       "Split sourcing: TA collaborates with the RPO, the business unit, and the firm",
       "Dual full search: TA helps coordinate and reconcile the pipelines"]),
    s("Offer and hire through the standard Oracle process.",
      "The offer and hire process is the same in all three models. The offer gate comes once the finalist is selected and the "
      "required approvals are complete. The hire gate makes sure the required checks are cleared before the conversion, with the "
      "Pre-Employment Background Check (PEBC) team supporting the background check. Because the hire runs in Oracle, background "
      "check initiation and the pending worker record are automated, and the new Staff member gets the same hiring and "
      "onboarding as every other Staff member.",
      ["Offer gate: finalist selected and required approvals complete",
       "Hire gate: required checks cleared before the conversion (see Background checks)"]),
]

AID_SOURCE = "Diagrams from the HCM Academy explainer video. The steps are the course's own."

COURSE = dict(
    slug=SLUG,
    topic="hiring",
    topic_label="Hiring & Position Management",
    topic_orig="recruiting",
    title_pre="Executive and external",
    title_em="search",
    name="Executive and external search",
    system="Process",
    time="8 min",
    sources=[SOURCE],
    intro=["When a Staff hire uses an external search firm, engage internal Talent Acquisition (TA) first, before you create a "
           "purchase order (PO) or an Oracle requisition. Together you choose the sourcing model, and that model decides how the "
           "search is set up in Oracle.",
           "Scope: this process applies to Staff hires only. Student workers, affiliates, and faculty are not included. The "
           "regular Staff hiring process through a requisition is not changing.",
           "What is changing: Staff hires facilitated through external search firms now go through the same Oracle hiring and "
           "onboarding processes that other Staff members experience. Business units have historically been on their own with "
           "these hires. Now the internal TA team partners with you to support hiring and onboarding, using existing Oracle "
           "automations and protocols."],
    use_when=("You plan to fill a Staff role with help from an external search firm. Not for student workers, affiliates, or "
              "faculty, and not for Staff hiring done only through Oracle, which is unchanged."),
    steps_title="From vacancy to hire",
    steps=STEPS,
    watch=["Contact internal TA before you create a PO, before you create a requisition, and before anyone assigns a recruiter.",
           "Staff hires only. Student workers, affiliates, and faculty are not included.",
           "The regular Staff hiring process through a requisition is not changing. Hiring only through Oracle is business as usual.",
           "Don't run the hire outside Oracle. The offer and hire go through the standard Oracle process in every model, so the "
           "background check and the pending worker record are automated."],
    docs=[],
    quiz=[dict(q="You plan to use an external search firm for a Staff role. What do you do first?",
               o=["Create the PO so the firm can start", "Create the Oracle requisition", "Contact internal TA"], a=2,
               why="Engage internal TA before the PO, the requisition, or a recruiter. The sourcing model drives the setup."),
          dict(q="Which one question points to the sourcing model?",
               o=["What sourcing needs to happen within Oracle?", "How senior is the role?", "Which search firm costs least?"], a=0,
               why="No sourcing in Oracle is search firm only; internal interest is split sourcing; internal and external is dual full search."),
          dict(q="The search firm owns the entire search. Who is the Oracle recruiter?",
               o=["The search firm", "Internal TA, in a transactional role", "The RPO recruiter"], a=1,
               why="With no sourcing in Oracle, internal TA handles the Oracle application, offer letter, and background check initiation."),
          dict(q="Split sourcing: the RPO manages internal interest in Oracle. Who gets the requisition?",
               o=["Internal TA", "The hiring manager", "The RPO recruiter"], a=2,
               why="For split sourcing or dual full search, assign the requisition to the RPO recruiter."),
          dict(q="Which hire does this process cover?",
               o=["A faculty hire through a search firm", "A Staff hire through an external search firm",
                  "A Staff hire done only through Oracle"], a=1,
               why="Staff hires only. Faculty, student workers, and affiliates are not included, and hiring only through Oracle is unchanged.")],
    video={"src": "video/executive-search.mp4", "poster": "video/executive-search.jpg",
           "title": "Executive and external search", "narrated": True, "kind": "board"},
    detailed={"title": "Executive and external search, step by step", "source": AID_SOURCE,
              "steps": [dict(st, img="step-%02d.jpg" % (i + 1)) for i, st in enumerate(STEPS)]},
    # The lead attaches the section and sibling modules (tools/modules.py), as for every course.
    module={"slug": "external-executive-search", "title": "External & Executive Search",
            "covers": ["When the external search process applies", "Engaging internal TA first", "The three sourcing models",
                       "Requisition assignment and the three gates"],
            "lessons": [SLUG]},
)

VERIFY = [
    "What RPO stands for here (recruitment process outsourcing?) and who the RPO is at Vanderbilt (earlier course text named "
    "Cielo; current courses say our RPO vendor).",
    "How to contact internal TA: an email, a form, or a named team, and whether pcb@vanderbilt.edu is the right fallback.",
    "Who creates the PO and puts the search firm contract in place (the business unit with procurement?).",
    "Which Recruiting Type the requisition uses in each model (is Executive search still a type, and is it still for the RPO's "
    "executive search team?), and whether a search firm only requisition is posted.",
    "Who issues the pre-search memo on request.",
    "Who owns the offer stage in each model (the recording says it is settled at the launch gate, not who).",
    "What the additional PCB operations team support named in the recording includes.",
    "Whether internal candidates are ever considered in a search firm only model (the recording says internals are not sourced "
    "through Oracle there).",
]


def apply(courses, verify):
    """Add the Executive and external search course, and move the external search content out of Create a requisition,
    whose old executive search steps (a PO requisition for outside firms, central recruiting first) the program update replaces."""
    import copy
    c = copy.deepcopy(COURSE)
    c.pop("module", None)   # modules.apply sets the section and module
    slugs = [x["slug"] for x in courses]
    if SLUG in slugs: courses[slugs.index(SLUG)] = c
    else: courses.append(c)
    verify[SLUG] = VERIFY
    r = next(x for x in courses if x["slug"] == "create-requisition")
    r["intro"] = [r["intro"][0], "Hiring through an external search firm? Contact internal TA before you create a PO or a requisition: the "
                  "Executive and external search course covers it."]
    r["use_when"] = ("An approved position needs to be filled. For a Staff hire through an external search firm, start with the "
                     "Executive and external search course.")
    r["steps"] = [x for x in r["steps"] if not x["t"].startswith(("Our RPO vendor's executive search team", "Any other search firm",
                                                                  "Everything else: Standard or Abbreviated"))]
    for x in r["steps"]:
        if x["t"].startswith("Requisition Structure"):
            x["sub"] = ["External search firm: the sourcing model agreed with internal TA sets how the requisition is set up and who "
                        "the Oracle recruiter is. See Executive and external search."] + [y for y in x.get("sub", []) if "executive search" not in y.lower()]
    r["watch"] = [w for w in r["watch"] if "executive search" not in w.lower()] + [
        "Using an external search firm? Contact internal TA before you create the PO or the requisition."]
    r["quiz"] = [q for q in r["quiz"] if not any(k in q["q"] for k in ("outside search firm", "pick Executive search"))]
    for q in r["quiz"]:
        if q["q"].startswith("Who decides how an executive search"):
            q.update(q="Who decides how a search with an external firm is set up in Oracle?",
                     o=["You, on your own", "You and internal TA, before the PO or requisition", "The search firm"], a=1,
                     why="Internal TA and the business unit agree the sourcing model first; it sets up the requisition.")
    if r.get("videos"):
        r["video"] = dict(r["videos"][0]); r["video"].pop("part", None); r.pop("videos")
    if r.get("detailed"):
        r["detailed"]["steps"] = [x for x in r["detailed"]["steps"] if "executive-search" not in str(x.get("img", ""))]
    return courses
