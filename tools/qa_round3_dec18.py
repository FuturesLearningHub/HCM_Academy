"""Final QA round, Dec 18, 2026. Runs after videos_truth_dec18.
- Oracle toggles are drawn charcoal, not blue, so the Position Override wording drops the colors ("On: ... Off: ...")
  in steps, job aids and the check (add-assignment, change-assignment and anywhere else it appears). The videos and
  narration were changed to match.
- Payroll essentials error steps start "Error:" as the video captions do (they read "Common error:").
- Create position and Create position for faculty step 1 repeat the wording of the video's opening card."""

CHANGED_ON = "Dec 18, 2026"
NOTES = {}
SWAPS = [("On (blue): ", "On: "), ("on (blue): ", "on: "), ("Off (gray): ", "Off: "), ("off (gray): ", "off: "),
         ("on (blue) ", "on "), ("On (blue) ", "On "), ("Off (gray) ", "Off "), ("off (gray) ", "off "),
         ("on (blue).", "on."), ("On, in blue, ", "When a toggle is on, "), ("Off, in gray, ", "When it's off, ")]
STEP1 = {"create-position": ("Decide: a new position or an update?", "Decide first: a new position, or an update?"),
         "create-position-faculty": ("Before you start: the signed appointment letter.",
                                     "Before you start: have the signed appointment letter.")}


def _fix(s, hits):
    y = s
    for a, b in SWAPS:
        y = y.replace(a, b)
    if y != s:
        hits.append(1)
    return y


def _walk(x, hits, seen):
    """Rewrite strings in place; the course data shares objects between courses, so each is visited once."""
    if id(x) in seen:
        return
    seen.add(id(x))
    items = enumerate(x) if isinstance(x, list) else x.items() if isinstance(x, dict) else ()
    for k, v in list(items):
        if isinstance(v, str):
            x[k] = _fix(v, hits)
        elif isinstance(v, (list, dict)):
            _walk(v, hits, seen)


def apply(COURSES, VERIFY):
    seen = set()
    for c in COURSES:
        hits = []
        _walk(c, hits, seen)
        if hits:
            NOTES[c["slug"]] = "Position Override wording no longer names toggle colors (Oracle toggles are charcoal)."
    c = next(x for x in COURSES if x["slug"] == "hcm-role-in-payroll")
    n = 0
    for lst in (c["steps"], c["detailed"]["steps"]):
        for s in lst:
            if s["t"].startswith("Common error: "):
                s["t"] = "Error: " + s["t"][len("Common error: "):]
                n += 1
    assert n >= 10, n
    NOTES["hcm-role-in-payroll"] = "Error steps start with Error:, as the video captions do."
    for slug, (old, new) in STEP1.items():
        c = next(x for x in COURSES if x["slug"] == slug)
        m = 0
        for lst in (c["steps"], c["detailed"]["steps"]):
            for s in lst:
                if s["t"] == old:
                    s["t"] = new
                    m += 1
        assert m >= 1, (slug, m)
        NOTES[slug] = "Step 1 repeats the wording of the video's opening card."
    c = next(x for x in COURSES if x["slug"] == "end-assignment-vs-terminate")
    q = next(q for q in c["quiz"] if q["q"].startswith("Your employee also works for another department"))
    q["o"] = ["Terminate the whole work relationship", "End only your assignment (choose Assignment in Terminate Employment)",
              "Nothing; the other HCM handles it"]
    q["a"] = 1
    q["why"] = ("Terminating the work relationship would also end the other department's job. Ending only your "
                "assignment stops just yours.")
    NOTES["end-assignment-vs-terminate"] = "Check question 4 names the choices as the steps do, so the right answer is clear."
