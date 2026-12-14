# Navigation fixes from the Dec 14, 2026 audit of the explainer videos against Vanderbilt's real Oracle screens (the HCM
# recordings "Adding Staff Supplements in Oracle" and "Submitting Off Cycle And Watch List Payroll Requests"). Costing for
# Persons and Create Work Relationship are direct Our Workforce quick actions, not Show More items; Show More has no Absences or
# Payroll group, so the absence actions are reached from the Our Workforce Absences app (its contents are not confirmed yet).
# Employment Info pages use the dark-band search and assignment grid; homes show the Our Workforce tab when a caption names an
# Our Workforce action; older title and watch-out cards use the house style. apply(COURSES, VERIFY) edits the course dicts in
# place. Rules: no em or en dashes; no individual names.

CHANGED_ON = "Dec 14, 2026"

NOTES = {
    "costing-fundamentals": ("Costing for Persons opens directly from Our Workforce > Quick Actions, not Show More > Payroll; "
                             "the video, its narration, and step 2 now show that path."),
    "exempt-time-off": ("The absence actions are reached from Our Workforce > Apps > Absences, not an Absences group under "
                        "Show More; the video, its narration, and step 1 now show that path."),
    "fmla-tmla-transactions": ("The video now opens Add Absence from Our Workforce > Apps > Absences instead of an Absences "
                               "group under Show More."),
    "quick-actions-person-info": ("The video's Employment Info search and record now match Vanderbilt's screens (dark-band "
                                  "search with filters and results, then the assignment grid), with the house title cards."),
    "rehire-eligibility": ("The video's Employment Info search and record now match Vanderbilt's screens, with the house "
                           "title and watch-out cards."),
    "student-workers": ("Create Work Relationship is a direct Our Workforce quick action, not a Show More item; the video, "
                        "its narration, and step 2 now say so, and the home shows the Our Workforce tab."),
    "change-salary": "The video's home page now shows the Our Workforce tab, where Employment Info and Change Salary are.",
    "background-checks": ("The video's home page now shows the Our Workforce tab before Hiring, with the house title and "
                          "watch-out cards."),
    "student-faculty-changes": "The video's home page now shows the Our Workforce tab, where Employment Info is.",
    "ukg-time-cards": ("The video's Oracle home page now uses the standard Vanderbilt home and greeting on the Me tab, with "
                       "the house title and watch-out cards."),
    "create-position": ("The video's home page now shows the Our Workforce tab before Show More, with the house title and "
                        "watch-out cards."),
}

# slug: [(old, new)] applied to every string in steps, detailed, watch, and quiz
EDITS = {
    "costing-fundamentals": [
        ("Our Workforce > Quick Actions (click Show More) > Costing for Persons; it's listed under Payroll.",
         "Our Workforce > Quick Actions > Costing for Persons."),
    ],
    "exempt-time-off": [
        ("Go to Our Workforce > Quick Actions (Show More) and find the absence quick actions.",
         "Go to Our Workforce > Apps > Absences and find the absence actions."),
    ],
    "student-workers": [
        ("From Our Workforce > Quick Actions (click Show More), choose the matching action.",
         "From Our Workforce > Quick Actions, choose the matching action (Create Work Relationship or Add Assignment)."),
    ],
}

ABS_VERIFY = ("What the Our Workforce Absences app shows, and that Add Absence, Existing Absences, and Absence Balance "
              "are reached from it")
ADD_VERIFY = {
    "exempt-time-off": [ABS_VERIFY],
    "fmla-tmla-transactions": [ABS_VERIFY],
    "rehire-eligibility": ["Where the Recommended for Rehire value shows on Vanderbilt's Employment Info record"],
}


def _sub(x, old, new, hits):
    if isinstance(x, str):
        if old in x:
            hits.append(1)
            return x.replace(old, new)
        return x
    if isinstance(x, list):
        return [_sub(v, old, new, hits) for v in x]
    if isinstance(x, dict):
        return {k: _sub(v, old, new, hits) for k, v in x.items()}
    return x


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    for slug, pairs in EDITS.items():
        c = by[slug]
        for old, new in pairs:
            hits = []
            for key in ("steps", "detailed", "watch", "quiz"):
                if key in c:
                    c[key] = _sub(c[key], old, new, hits)
            assert hits, f"{slug}: text to fix not found: {old}"
    for slug, items in ADD_VERIFY.items():
        cur = list(verify.get(slug, []))
        verify[slug] = cur + [v for v in items if v not in cur]
    return courses
