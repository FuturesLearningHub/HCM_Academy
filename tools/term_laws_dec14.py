# State final pay rules on the termination courses (Dec 14, 2026), from the HCM team's "TERM LAWS BY STATE" sheet (tools/term_laws.py).
# The off-cycle and watch list form asks for the employee's state on an involuntary termination, because final pay deadlines differ
# by state. Involuntary termination, voluntary termination, and reduction in force get the state table and a watch-out; offboarding
# gets the watch-out. apply(COURSES) runs before modules.apply in tools/course_content.py. No em or en dashes.
import term_laws as T

CHANGED_ON = "Dec 14, 2026"
TABLE_ON = ["involuntary-termination", "voluntary-termination", "reduction-in-force"]
WATCH_ON = TABLE_ON + ["offboarding-requirements"]
WATCH = ("Final pay timing and accrued vacation payout depend on the state the employee lives in. Check the state table, and if pay "
         "is due before the next regular payroll, submit an off-cycle request with the state. The table is a summary, not legal advice: confirm the current rule with Payroll.")
NOTES = {s: "Added final pay timing and accrued vacation payout by state, from the HCM term laws sheet." for s in WATCH_ON}

def apply(courses):
    by = {c["slug"]: c for c in courses}
    for s in WATCH_ON:
        c = by[s]
        if WATCH not in c.get("watch", []):
            c.setdefault("watch", []).append(WATCH)
        if T.SOURCE not in c.get("sources", []):
            c.setdefault("sources", []).append(T.SOURCE)
        if s in TABLE_ON and not c.get("table"):
            c["table"] = T.TABLE
    return courses
