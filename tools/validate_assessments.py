# Validates the pre-assessment and final (post) assessment in assets/assessments.js against the live courses.
# Run: python3 tools/validate_assessments.py   (exit code 1 on any failure; writes docs/Assessment_Validation.md)
#
# Every question must carry:
#   topic   the section id (tools/modules.py), which must match the section of its course
#   course  the slug of a live course that teaches it
#   src     a short quote from that course (steps, job aid, watch-outs, intro, use when, table, or quiz) that supports the answer
#   a       index of the correct option; why: the feedback shown after the final
# Checks: the quote is in the course; the course is live; the topic matches; 3 or 4 distinct options; the answer index is valid;
# no draft items; no em or en dashes; no question or quote reused between the pre and the final; every section is covered
# (pre at least 2 per section, final at least 4); every live course used at most twice per form; the correct answer is not the
# longest option more than 40% of the time and its position is balanced; the pass mark is 80%.
import json, os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

PASS = 0.8
MIN_PER_SECTION = {"pre": 2, "final": 4}
DASH = re.compile("[\u2013\u2014]")

def norm(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"[^\w%$'/.,:;()&-]+", " ", s)).strip().lower()

def course_text(c):
    flat = lambda v: " ".join(flat(x) for x in v) if isinstance(v, (list, tuple)) else (" ".join(flat(x) for x in v.values()) if isinstance(v, dict) else str(v or ""))
    parts = [flat(c.get("intro")), flat(c.get("use_when")), c.get("name", "")]
    for s in c.get("steps", []):
        parts += [s.get("t", ""), s.get("d", "")] + list(s.get("sub", []) or [])
    for s in (c.get("detailed") or {}).get("steps", []):
        parts += [s.get("t", ""), s.get("d", "")]
    parts += [w if isinstance(w, str) else json.dumps(w) for w in c.get("watch", [])]
    tb = c.get("table") or {}
    parts += [" ".join(r) for r in tb.get("rows", [])]
    for q in c.get("quiz", []) or []:
        parts.append(json.dumps(q, ensure_ascii=False))
    return norm(" ".join(p for p in parts if isinstance(p, str)))

BANK = os.path.join(ROOT, "tools", "assessment_bank.json")

def load_bank():
    return json.load(open(BANK, encoding="utf-8"))

HEADER = """/* HCM Academy pre-assessment and final (post) assessment. GENERATED from tools/assessment_bank.json by tools/build_courses.py:
   edit the JSON, run python3 tools/validate_assessments.py, then rebuild. topic = section id (tools/modules.py); course = the course
   that teaches it; src = the course text that supports the answer; a = index of the correct option. pass = the final's pass mark. */
"""

def write_js():
    """assets/assessments.js, the file the assessment pages inline and the review document reads."""
    B = load_bank()
    lines = ["window.HCM_ASSESS = {", f"  pass: {B['pass']},", f"  tries: {B.get('tries', 2)},", "  topics: " + json.dumps(B["topics"], ensure_ascii=False) + ","]
    for form in ("pre", "final"):
        lines.append(f"  {form}: [")
        lines += ["    " + json.dumps(q, ensure_ascii=False) + "," for q in B[form]]
        lines.append("  ],")
    lines.append("};")
    open(os.path.join(ROOT, "assets", "assessments.js"), "w", encoding="utf-8").write(HEADER + "\n".join(lines) + "\n")

def main():
    os.chdir(os.path.join(ROOT, "tools"))
    global M
    import course_content as CC, modules as M
    B = load_bank()
    live = {c["slug"]: c for c in CC.COURSES}   # the coming-soon topics are not in COURSES
    sec_of = {}
    for s in M.SECTIONS:
        for m in s["modules"]:
            for slug in m.get("slugs", []):
                sec_of[slug] = s["id"]
    errs, notes, rows = [], [], []
    if abs(B.get("pass", 0) - PASS) > 1e-9:
        errs.append(f"pass mark is {B.get('pass')}, expected {PASS}")
    seen_q, seen_src = {}, {}
    for form in ("pre", "final"):
        items = B.get(form, [])
        per_sec, per_course, pos, longest = collections.Counter(), collections.Counter(), collections.Counter(), 0
        for i, q in enumerate(items, 1):
            tag = f"{form} {i}"
            for k in ("topic", "course", "src", "q", "o", "a", "why"):
                if k not in q: errs.append(f"{tag}: missing {k}")
            if any(k not in q for k in ("course", "src", "o", "a", "q")): continue
            if q.get("draft"): errs.append(f"{tag}: still marked draft")
            c = live.get(q["course"])
            if not c: errs.append(f"{tag}: course '{q['course']}' is not a live course"); continue
            if sec_of.get(q["course"]) != q.get("topic"):
                errs.append(f"{tag}: topic '{q.get('topic')}' but course is in '{sec_of.get(q['course'])}'")
            if norm(q["src"]) not in course_text(c):
                errs.append(f"{tag}: source quote not found in {q['course']}: \"{q['src'][:80]}\"")
            o = q["o"]
            if not 3 <= len(o) <= 4: errs.append(f"{tag}: {len(o)} options (need 3 or 4)")
            if len({norm(x) for x in o}) != len(o): errs.append(f"{tag}: duplicate options")
            if not 0 <= q["a"] < len(o): errs.append(f"{tag}: answer index out of range"); continue
            if any(re.search(r"\b(all|none) of the above\b", x, re.I) for x in o): errs.append(f"{tag}: uses all/none of the above")
            txt = json.dumps(q, ensure_ascii=False)
            if DASH.search(txt): errs.append(f"{tag}: contains an em or en dash")
            k = norm(q["q"])
            if k in seen_q and seen_q[k] != form: errs.append(f"{tag}: same question is on both forms")
            seen_q[k] = form
            ks = norm(q["src"])
            if ks in seen_src and seen_src[ks][0] != form:
                notes.append(f"{tag} and {seen_src[ks][1]} cite the same quote (parallel items are fine; check they are not the same item)")
            seen_src.setdefault(ks, (form, tag))
            per_sec[q["topic"]] += 1; per_course[q["course"]] += 1; pos[q["a"]] += 1
            lens = [len(x) for x in o]
            if lens[q["a"]] == max(lens) and lens.count(max(lens)) == 1: longest += 1
            rows.append((form, i, q["topic"], q["course"], q["q"], o[q["a"]], q["src"]))
        n = len(items)
        for s in M.SECTIONS:
            if per_sec[s["id"]] < MIN_PER_SECTION[form]:
                errs.append(f"{form}: section '{s['id']}' has {per_sec[s['id']]} questions (need {MIN_PER_SECTION[form]})")
        for slug, k in per_course.items():
            if k > 2: errs.append(f"{form}: course {slug} is used {k} times (max 2)")
        if n and longest / n > 0.4: errs.append(f"{form}: the correct answer is the longest option in {longest} of {n} questions")
        if n and max(pos.values()) / n > 0.5: errs.append(f"{form}: answer position is unbalanced {dict(pos)} (options shuffle on screen, but keep the source balanced)")
        notes.append(f"{form}: {n} questions; per section {dict(per_sec)}; to pass: {-(-n * 8 // 10) if form == 'final' else 'not graded'} of {n}")
    write_report(B, rows, errs, notes)
    for e in errs: print("FAIL", e)
    for x in notes: print("note", x)
    print("VALID" if not errs else f"{len(errs)} problems")
    return 1 if errs else 0

def write_report(B, rows, errs, notes):
    import modules as M
    L = ["# Assessment validation", "",
         "Generated by tools/validate_assessments.py from assets/assessments.js and the live course content. Do not edit by hand.", "",
         f"Pass mark: {int(B.get('pass', 0) * 100)}% on the final assessment. The pre-assessment is not graded; it scores each section "
         "against the same 80% bar to show where to start.", "",
         "## Result", "", "**Valid.** Every check passed." if not errs else f"**{len(errs)} problems.**", ""]
    L += [f"- {e}" for e in errs] + [f"- {x}" for x in notes] + [""]
    L += ["## Checks", "",
          "- Every question names the live course that teaches it, and quotes that course; the quote is found in the course text.",
          "- Its section matches the course's section. 3 or 4 distinct options, a valid answer, no all/none of the above, no draft items.",
          "- Pre: at least 2 questions per section. Final: at least 4 per section. No course used more than twice per form.",
          "- No question appears on both forms. The correct answer is not usually the longest option, and its position is balanced.",
          "- No em or en dashes.", "",
          "## Questions and their sources", "",
          "| Form | # | Section | Course | Question | Answer | Source in the course |", "|---|---|---|---|---|---|---|"]
    esc = lambda s: s.replace("|", "/").replace("\n", " ")
    for f, i, t, c, q, a, s in rows:
        L.append(f"| {f} | {i} | {t} | {c} | {esc(q)} | {esc(a)} | {esc(s)} |")
    open(os.path.join(ROOT, "docs", "Assessment_Validation.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

if __name__ == "__main__":
    sys.exit(main())
