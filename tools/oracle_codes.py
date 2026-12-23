"""The one list of Oracle Learning course codes (Keywords), by course slug.

A code never changes once its course is in Oracle, even when the course moves to another place or section:
completions and the reports are tied to it. A new course takes the next free number in its section.
Used by build_scorm.py (file names carry the code) and build_oracle_setup.py (guide, workbook, dashboard list, visuals).
"""
PREFIX = "HCMA-ORA-"
CODES = {
    "what-is-an-hcm": "01-01", "shared-calendar": "01-02", "hcm-structure": "01-03", "quick-actions-person-info": "01-04",
    "ferpa-for-staff": "01-05", "i9-background-by-worker-type": "01-06",
    "job-architecture": "02-01", "job-architecture-oracle": "02-02", "compensation-memo": "02-03", "create-position": "02-04",
    "update-position": "02-05", "create-requisition": "02-06", "background-checks": "02-07",
    "executive-search": "02-08",            # moved to Section 3 on Dec 23, 2026; keeps its code
    "convert-pending-worker": "02-09", "hire-staff": "02-10",
    "student-hiring-process": "03-01", "student-workers": "03-02", "student-expense-only": "03-03", "service-free-stipend": "03-04",
    "create-position-faculty": "03-05", "hire-faculty": "03-06", "early-faculty-hire": "03-07", "ferdc": "03-08", "emeritus": "03-09",
    "student-faculty-changes": "03-10", "hire-non-worker": "03-11", "hire-interns": "03-12", "union-employees": "03-13", "add-assignment": "03-14",
    "hcm-role-in-payroll": "04-01", "ukg-time-cards": "04-02", "additional-compensation": "04-03", "off-cycle-payment": "04-04",
    "payroll-cadence-by-state": "04-05",    # new Dec 21, 2026
    "change-assignment": "05-01", "change-working-hours": "05-02", "direct-reports": "05-03", "change-salary": "05-04",
    "promotions-transfers": "05-05", "voluntary-termination": "05-06", "involuntary-termination": "05-07", "reduction-in-force": "05-08",
    "end-assignment-vs-terminate": "05-09", "offboarding-requirements": "05-10",
    "leave-status-updates": "06-01", "leave-workflows": "06-02", "fmla-tmla-transactions": "06-03", "absence-records": "06-04",
    "non-exempt-leave": "06-05", "exempt-time-off": "06-06",
    "benefits-pto-eligibility": "06-07",    # new Dec 23, 2026
    "costing-fundamentals": "07-01", "enter-edit-costing": "07-02", "add-document-record": "07-03", "what-to-attach": "07-04",
    "bi-intro-playbook": "07-05", "reporting-201": "07-06", "reporting-301": "07-07",
}
assert len(set(CODES.values())) == len(CODES)


def code(slug):
    return PREFIX + CODES[slug]


def scorm_name(slug, tag="2004"):
    """The file number is the code, so a file, its course and its Keywords always match."""
    return f"HCM_Academy_{CODES[slug]}_{slug}_SCORM_{tag}.zip"
