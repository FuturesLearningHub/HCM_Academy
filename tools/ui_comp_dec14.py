# Individual Compensation and Hire an Employee paths matched to the real Vanderbilt Oracle UI (Dec 14, 2026 video audit, "comp").
# The recording "Adding Staff Supplements in Oracle" shows Individual Compensation as a direct Our Workforce quick action (not under
# Show More), "+ Add" opening the Additional compensation panel directly (no menu), and exactly four plans: Add One-Time or Recurring
# Payment, Add Staff Supplement, Annual Base Benefit Rate, Record Taxable Item. An earlier recording shows Plan "Add One-Time or
# Recurring Payment" with Option "Lump Sum Payment", so one-time payment types (Lump Sum Payment, a sign-on bonus, a bonus) are
# Options under that plan. apply(COURSES, VERIFY) edits the existing course dicts in place (steps, detailed, watch, quiz).
# Rules: no em or en dashes; no individual names.
CHANGED_ON = "Dec 14, 2026"

NOTES = {
    "sign-on-bonus": ("Matched to Vanderbilt's screens: Individual Compensation is a direct Our Workforce quick action, Add opens the "
                      "panel with Plan Add One-Time or Recurring Payment, and the payment type (such as Sign on Bonus) is the Option."),
    "net-one-time-stipend": ("Matched to Vanderbilt's screens: Individual Compensation is a direct Our Workforce quick action, Add opens "
                             "the panel directly, and Lump Sum Payment is the Option under Plan Add One-Time or Recurring Payment."),
    "hcm-role-in-payroll": ("The Individual Compensation screen in the video now shows the real Plan list, with Bonus as the Option "
                            "under Add One-Time or Recurring Payment."),
    "ferdc": ("The retirement incentive is now added on the real Additional Compensation page and panel: Plan Add One-Time or "
              "Recurring Payment, Option Faculty Assisted Retirement."),
    "early-faculty-hire": ("Hire an Employee is a direct Our Workforce quick action, not under Show More, and the payment uses Plan Add "
                           "One-Time or Recurring Payment with Lump Sum Payment, Sign on Bonus, or Relocation as the Option."),
}

PLAN = "Add One-Time or Recurring Payment"
IC_OLD = "Our Workforce > Show More > Compensation > Individual Compensation"
IC_NEW = "Our Workforce > Quick Actions > Individual Compensation"

# slug: [(old, new), ...] applied to every string in steps (t, d, sub), detailed steps, watch, and quiz
EDITS = {
    "sign-on-bonus": [
        (IC_OLD, IC_NEW),
        ("Click Add, then choose One-time or recurring payment.", f"Click Add, then choose {PLAN} as the plan."),
        ("Add is at the top of the payments list. A sign-on bonus is a one-time payment.",
         f"Add is at the top of the payments list. It opens the Additional compensation panel. Under Plan, select {PLAN}. "
         "A sign-on bonus is a one-time payment."),
        ("Plan: pick the payment type, such as Bonus.", "Option: pick the payment type, such as Sign on Bonus."),
        ("Open the plan list and pick the plan that matches the payment. The plan ties the payment to its pay element",
         "Open the Option list and pick the option that matches the payment, such as Sign on Bonus or Bonus. The plan and option "
         "tie the payment to its pay element"),
        ("Not sure which plan? Ask your FUM", "Not sure which option? Ask your FUM"),
    ],
    "net-one-time-stipend": [
        (IC_OLD, IC_NEW),
        ("Click Add, then choose One-time or recurring payment.", "Click Add to open the Additional compensation panel."),
        ("Add is at the top of the payments list. A new payment entry opens with fields for the plan, dates, and amount.",
         "Add is at the top of the payments list. The Additional compensation panel opens, with fields for the plan, option, "
         "dates, and amount."),
        ("Plan: Lump sum payment.", f"Plan: {PLAN}. Option: Lump Sum Payment."),
        ("Open the plan list and pick Lump sum payment. Lump sum is the plan for this scenario; other individual compensation "
         "plans fit other situations. The plan decides which pay element is used and how it is taxed and reported.",
         f"Under Plan, pick {PLAN}. Under Option, pick Lump Sum Payment. Lump sum is the option for this scenario; other options "
         "fit other situations. The plan and option decide which pay element is used and how it is taxed and reported."),
    ],
    "ferdc": [
        ("In Individual Compensation, add Faculty Retirement, then Faculty Assisted Retirement.",
         f"Open Individual Compensation (Our Workforce > Quick Actions), click Add, choose Plan {PLAN}, then Option Faculty "
         "Assisted Retirement."),
        ("Plan: Faculty Retirement", f"Plan: {PLAN}"),
    ],
    "early-faculty-hire": [
        ("On the Home page, go to Our Workforce, select Show More, then Hire an Employee under New Person.",
         "On the Home page, go to Our Workforce. Under Quick Actions, select Hire an Employee."),
        ("Our Workforce > Show More > New Person > Hire an Employee", "Our Workforce > Quick Actions > Hire an Employee"),
        ("Enter the supplemental payment through the compensation option. The choices are Lump Sum Payment, Sign on Bonus, and "
         "Relocation.",
         f"Enter the supplemental payment in the compensation section: Plan {PLAN}, then the option. The option choices are Lump "
         "Sum Payment, Sign on Bonus, and Relocation."),
        ("Add Individual Compensation with the right plan and option, such as Lump Sum Payment,",
         f"Add Individual Compensation with Plan {PLAN} and the right option, such as Lump Sum Payment,"),
    ],
}

# list items that are only an option name become "Option: ..." under the plan (early-faculty-hire step 7)
SUB_OPTIONS = {"early-faculty-hire": ("Lump Sum Payment", "Sign on Bonus", "Relocation")}

VERIFY_ADD = {
    "sign-on-bonus": ["the exact Option label for a sign-on bonus under Plan Add One-Time or Recurring Payment (shown as Sign on Bonus)"],
    "net-one-time-stipend": ["the Option list under Plan Add One-Time or Recurring Payment (the video shows Bonus, Lump Sum Payment, "
                             "and Sign on Bonus)"],
    "hcm-role-in-payroll": ["that Bonus is an Option under Plan Add One-Time or Recurring Payment"],
    "ferdc": ["that Faculty Assisted Retirement is an Option under Plan Add One-Time or Recurring Payment (the process document names "
              "a Faculty Retirement plan, which is not in the Plan list), and its exact label"],
    "early-faculty-hire": ["the Option labels Lump Sum Payment, Sign on Bonus, and Relocation under Plan Add One-Time or Recurring "
                           "Payment in the hire's compensation section, and the option used with Annual Base Benefit Rate"],
}


def _fix(x, edits):
    if isinstance(x, str):
        for a, b in edits:
            x = x.replace(a, b)
        return x
    if isinstance(x, list):
        return [_fix(v, edits) for v in x]
    if isinstance(x, dict):
        return {k: (_fix(v, edits) if k in ("t", "d", "sub", "q", "o", "why") else v) for k, v in x.items()}
    return x


def _steps(steps, slug, edits):
    for s in steps:
        for k in ("t", "d", "sub"):
            if k in s:
                s[k] = _fix(s[k], edits)
        if slug in SUB_OPTIONS and isinstance(s.get("sub"), list) and tuple(s["sub"]) == SUB_OPTIONS[slug]:
            s["sub"] = [f"Plan: {PLAN}"] + [f"Option: {o}" for o in s["sub"]]


def apply(courses, verify):
    by = {c["slug"]: c for c in courses}
    for slug, edits in EDITS.items():
        c = by[slug]
        _steps(c.get("steps", []), slug, edits)
        if isinstance(c.get("detailed"), dict):
            _steps(c["detailed"].get("steps", []), slug, edits)
        c["watch"] = _fix(c.get("watch", []), edits)
        c["quiz"] = [_fix(q, edits) for q in c.get("quiz", [])]
    for slug, items in VERIFY_ADD.items():
        cur = list(verify.get(slug, []))
        verify[slug] = cur + [v for v in items if v not in cur]
    return courses
