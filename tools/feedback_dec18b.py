"""Course owner's notes, Dec 18, 2026 (second round, pasted in chat). Text-only changes here; the video changes
(leave status updates, absence workflows, exempt time off, FMLA, job architecture part 2, student hiring, What is an
HCM, create a requisition) are applied from each reworked video by apply_video_steps below. Runs after qa_fixes_dec18
and before videos_truth_dec18."""
import json, os, copy

CHANGED_ON = "Dec 18, 2026"
NOTES = {}
RETIRED = {"rehire-eligibility": "Rehires and eligibility for rehire"}
OUT = "/private/tmp/claude-502/s/170601478185/scratchpad/agent_out"
HERE = os.path.dirname(os.path.abspath(__file__))
STEPS_FILE = os.path.join(HERE, "feedback_dec18b_steps.json")   # the reworked courses' steps, kept in the repo

REHIRE = ("You receive rehire eligibility information with the termination request. Mark the person not eligible for "
          "rehire only if you receive that documentation during the termination transaction.")


def apply(COURSES, VERIFY):
    import governance as G
    by = {c["slug"]: c for c in COURSES}

    # What is an HCM: who creates requisitions (reviewer answer on the What is an HCM row)
    t = by["what-is-an-hcm"]["table"]["rows"]
    row = next(r for r in t if r[0] == "Create a requisition")
    row[1] = "Compensation and the People Advisors create it, then pass it to you to create the position and the transactions that follow."
    NOTES["what-is-an-hcm"] = "Who owns what: Compensation and the People Advisors create requisitions, then pass them to the HCM."

    # Worker types: semi-monthly pay comment
    c = by["i9-background-by-worker-type"]
    c["watch"].append("Exempt employees move to semi-monthly pay only if they live outside Tennessee and their state's rules "
                      "require it. It's a small population: fewer than 100 people across the university.")
    NOTES[c["slug"]] = "Semi-monthly pay for exempt employees outside Tennessee."

    # Rehires: the topic is removed; the termination courses say how rehire eligibility is decided
    for slug, n in (("voluntary-termination", 8), ("involuntary-termination", 10)):
        c = by[slug]; x = c["steps"][n - 1]
        assert "Rehire" in x["t"], (slug, x["t"])
        x["sub"] = (x.get("sub") or []) + [REHIRE]
        NOTES[slug] = "Rehire eligibility: mark not eligible only with documentation received during the termination."
    COURSES[:] = [c for c in COURSES if c["slug"] not in RETIRED]
    import modules
    for m in modules.MODULES:
        m["slugs"][:] = [x for x in m["slugs"] if x not in RETIRED]
        if "lessons" in m: m["lessons"][:] = [x for x in m["lessons"] if not (isinstance(x, str) and x in RETIRED)]
    for s in RETIRED:
        G.BEFORE.pop(s, None); VERIFY.pop(s, None)

    # PTO eligibility by employee type code (course owner's list, confirmed Dec 18, 2026)
    c = by["leave-workflows"]
    yes = ["ADMIN_AD2", "EXEC_OFR", "PROF", "STAFF_NONEXEMPT", "UNION_STAFF"]
    no = ["ADMIN_AC", "ADMIN_AD1", "AFFILIATE", "EMERITUS", "FACULTY", "FERDC", "GRAD_STUDENT_ASSISTANT",
          "GRAD_STUDENT_TRAINEES", "POST_DOC_SCHOLAR", "STUDENT", "VTS"]
    c.setdefault("extra_tables", []).append({
        "title": "PTO eligibility by employee type code",
        "head": ["Employee type code", "PTO eligible"],
        "rows": [[x, "Yes"] for x in yes] + [[x, "No"] for x in no]})
    c["watch"].append("Check the employee type code before you expect PTO: only ADMIN_AD2, EXEC_OFR, PROF, "
                      "STAFF_NONEXEMPT, and UNION_STAFF are PTO eligible.")
    NOTES["leave-workflows"] = "PTO eligibility by employee type code table added."

    apply_video_steps(COURSES, VERIFY)


def apply_video_steps(COURSES, VERIFY, skip=()):
    """Steps, watch, quiz, intro and titles for the courses whose videos were reworked from the notes."""
    if not os.path.exists(STEPS_FILE):
        return
    by = {c["slug"]: c for c in COURSES}
    data = json.load(open(STEPS_FILE))
    for slug, d in data.items():
        if slug not in by or slug in skip: continue   # created later in the pipeline; the final pass covers it
        c = by[slug]
        prefixes = d.get("img_prefixes")   # per step: '' or '<scene>-'
        steps = [{k: v for k, v in s.items() if k in ("t", "d", "sub") and v} for s in d["steps"]]
        c["steps"] = steps
        n = {}
        rows = []
        for i, s in enumerate(steps):
            pre = prefixes[i] if prefixes else ""
            n[pre] = n.get(pre, 0) + 1
            rows.append(dict(copy.deepcopy(s), img=f"{pre}step-{n[pre]:02d}.jpg"))
        c["detailed"]["steps"] = rows
        for w in d.get("watch_drop") or []:
            c["watch"] = [x for x in c["watch"] if w not in x]   # runs twice (early and final), so no count check
        c["watch"] += [w for w in d.get("watch_add") or [] if w not in c["watch"]]
        for k in ("quiz", "intro", "title_pre", "title_em", "links", "name", "use_when", "extra_tables"):
            if d.get(k):
                c[k] = d[k]
        NOTES[slug] = d.get("change_note", "Reworked from the course owner's Dec 18 notes; steps follow the new video.")
