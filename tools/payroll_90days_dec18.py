"""Payroll's comment, Dec 18, 2026: HCMs should review assignments that haven't been paid for a while and either
terminate them or change them from Active - Payroll Eligible to Active - Not payroll eligible, by running the report
Employee Assignments not paid in 90 days every month (payroll calls it Employees Not Paid in 90 Days). Left undone,
unpaid active assignments bog down the payroll system. The report is in the department playbook; its catalog path is
/shared/Custom/Process Performance/Licensing/Employee Assignments not paid in 90 days, saved as a favorite under
Reporting in Oracle. Added to Payroll essentials as step 22, after the Active no payroll error (the video shows it on
the Reports and Analytics page). Runs after feedback_dec18b and before videos_truth_dec18."""

CHANGED_ON = "Dec 18, 2026"
NOTES = {}
SLUG = "hcm-role-in-payroll"
REPORT = "Employee Assignments not paid in 90 days"
PATH = "/shared/Custom/Process Performance/Licensing/Employee Assignments not paid in 90 days"

STEP = {
    "t": "Every month: run Employee Assignments not paid in 90 days.",
    "d": ("Run the report " + REPORT + " (payroll calls it Employees Not Paid in 90 Days) as part of your monthly "
          "to-do list. Find it in the department playbook, or in Reports and Analytics at " + PATH + ", and save it "
          "as a favorite. Review each assignment on the list: terminate it, or change it to Active - Not payroll eligible."),
    "sub": [
        "No longer working in that job: end the assignment or terminate",
        "Still affiliated but not paid: change Active - Payroll Eligible to Active - Not payroll eligible",
        "Unpaid assignments left active bog down the payroll system",
    ],
}


def apply(COURSES, VERIFY):
    c = next(x for x in COURSES if x["slug"] == SLUG)
    at = next(i for i, s in enumerate(c["steps"]) if "Active no payroll" in s["t"]) + 1
    c["steps"].insert(at, dict(STEP, sub=list(STEP["sub"])))
    rows = c["detailed"]["steps"]
    rows.insert(at, {"t": STEP["t"], "d": STEP["d"], "sub": list(STEP["sub"])})
    for i, r in enumerate(rows):
        if r.get("img", "").startswith("step-"):
            r["img"] = "step-%02d.jpg" % (i + 1)
    rows[at]["img"] = "step-%02d.jpg" % (at + 1)
    c["watch"].append("Every month, run " + REPORT + " and terminate or update each unpaid assignment. Unpaid "
                      "assignments left Active - Payroll Eligible bog down the payroll system.")
    c["quiz"].append({
        "q": "How often should you run " + REPORT + "?",
        "o": ["Only when payroll asks", "Every month, as part of your to-do list", "Once a year"],
        "a": 1,
        "why": "Payroll asks HCMs to run it every month and terminate or update each unpaid assignment it lists.",
    })
    NOTES[SLUG] = ("Payroll comment: new step 22, run " + REPORT + " every month and terminate each unpaid "
                   "assignment or change it to Active - Not payroll eligible; also a watch-out and a check question.")
