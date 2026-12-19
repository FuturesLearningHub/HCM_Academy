"""No TMLA anywhere in the academy (Dec 17, 2026).

The Leave team asked that the academy not talk about TMLA (the Tennessee Maternity, now Parental, Leave Act): it is
rarely used here. This last pass takes every TMLA mention out of the course text, tables, quizzes and open items.
The course's slug, fmla-tmla-transactions, stays: it is the page address, the Vimeo file name and the SCORM id.
"""
import re

# Most specific first. Each must match somewhere, so a stale entry fails the build.
REPLACE = [
    (" TMLA, the Tennessee Maternity Leave Act (now the Tennessee Parental Leave Act), gives eligible employees up to "
     "four months for adoption, pregnancy, childbirth, and nursing an infant.", ""),
    ("which Oracle absence types Vanderbilt uses for FMLA, TMLA (TPLA), and FMLA running at the same time as state leave",
     "which Oracle absence types Vanderbilt uses for FMLA, including FMLA running at the same time as other leave"),
    ("Oracle absence types Vanderbilt uses for FMLA, TMLA/TPLA, and concurrent FMLA and state leave",
     "Oracle absence types Vanderbilt uses for FMLA, including FMLA concurrent with other leave"),
    ("How protected leave (FMLA, TMLA) is recorded", "How protected leave (FMLA) is recorded"),
    (" You don't track TMLA in the absence record.", ""),
    (" TMLA isn't tracked in the absence record.", ""),
    ("Once approved, enter the related FMLA transactions: 480 hours. TMLA isn't tracked here.",
     "Once approved, enter the related FMLA transactions: 480 hours."),
    ("Time Off pay codes: TMLA and FMLA for the leave.", "Time Off pay code: FMLA for the leave."),
    ("a line with the Time Off pay code TMLA, a line with FMLA, and a line for paid parental leave",
     "a line with the Time Off pay code FMLA, and a line for paid parental leave"),
    ("whether the TMLA, FMLA, and paid parental leave lines stack on the same day (8 hours each), or whether FMLA "
     "and TMLA only mark the paid hours",
     "whether the FMLA and paid parental leave lines stack on the same day (8 hours each), or whether FMLA only marks "
     "the paid hours"),
    ("the employee is out on FMLA and TMLA, covered by", "the employee is out on FMLA, covered by"),
    ("For FMLA or TMLA for a birth or adoption", "For FMLA for a birth or adoption"),
    ("Leave: FMLA and TMLA transactions, and exempt time off", "Leave: FMLA transactions, and exempt time off"),
    ("Enter FMLA and TMLA leave", "Enter FMLA leave"),
    ("FMLA/TMLA", "FMLA"),
    ("FMLA or TMLA absence", "FMLA absence"),
    ("FMLA or TMLA leave", "FMLA leave"),
]
KEEP = {"slug", "src", "poster", "lessons", "slugs", "href", "img"}   # addresses and file names
BAD = re.compile(r"TMLA|TPLA|Tennessee (Maternity|Parental)")
used = set()


def fix(s):
    for a, b in REPLACE:
        if a in s:
            s = s.replace(a, b); used.add(a)
    return s


def walk(o, seen):
    if id(o) in seen: return o
    seen.add(id(o))
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k in KEEP: continue
            o[k] = fix(v) if isinstance(v, str) else walk(v, seen)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            o[i] = fix(v) if isinstance(v, str) else walk(v, seen)
    elif isinstance(o, tuple):
        return tuple(fix(v) if isinstance(v, str) else walk(v, seen) for v in o)
    return o


def check(o, path, seen, out):
    if isinstance(o, str):
        if BAD.search(o): out.append(f"{path}: {o[:120]}")
        return
    if id(o) in seen: return
    seen.add(id(o))
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in KEEP: check(v, f"{path}.{k}", seen, out)
    elif isinstance(o, (list, tuple)):
        for i, v in enumerate(o): check(v, f"{path}[{i}]", seen, out)


def apply(COURSES, VERIFY):
    # open items about TMLA itself go: the academy no longer covers it
    for k, v in VERIFY.items():
        if isinstance(v, list): VERIFY[k] = [x for x in v if not (isinstance(x, str) and "TPLA eligibility" in x)]
    seen = set()
    for c in COURSES: walk(c, seen)
    walk(VERIFY, seen)
    left = []
    for c in COURSES: check(c, c["slug"], set(), left)
    check(VERIFY, "VERIFY", set(), left)
    assert not left, "TMLA still in the academy:\n" + "\n".join(left)
    unused = [a for a, _ in REPLACE if a not in used]
    assert not unused, f"no_tmla_dec17: replacements that matched nothing: {unused}"
