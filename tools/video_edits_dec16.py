"""Course text that follows the Dec 16, 2026 video edits (the video is the source of truth).
- What is an HCM: the closing card adds a third point, confidentiality, and so do the watch-outs.
- Eight narrated videos now say F U M as letters; the course text already writes FUM.
- Staff hold only one assignment (End an assignment or terminate employment; Offboarding requirements).
- Hire a faculty member and Early faculty hire: request the background check on the Compliance Request Form."""
CHANGED_ON = "Dec 16, 2026"
CONF = ("You'll see sensitive, private information about people. Keep it in confidence, and never share it with "
        "anyone who doesn't need it for their work.")
FUM = "The narration now says F U M as letters."
NOTES = {"what-is-an-hcm": "The video and watch-outs add a confidentiality reminder. " + FUM}
CRF = "https://cielosharedservices.formstack.com/forms/vanderbilt_university_compliance_request"
NOTES["hire-faculty"] = "Before you start now includes the background check, requested on the Compliance Request Form."
NOTES["early-faculty-hire"] = "Step 8 now says to request a background check on the Compliance Request Form."
STAFF1 = "Staff can hold only one assignment. More than one assignment applies to students and faculty."
NOTES["end-assignment-vs-terminate"] = "The video and steps now say staff hold only one assignment."
NOTES["offboarding-requirements"] = "The video and steps now say staff hold only one assignment."
for s in ("costing-fundamentals", "enter-edit-costing", "sign-on-bonus", "staff-supplement", "student-expense-only", "what-to-attach"):
    NOTES[s] = FUM


def apply(courses):
    c = {x["slug"]: x for x in courses}["what-is-an-hcm"]
    w = c["watch"]
    assert w[1].startswith("Payroll can only pay what the record says"), w
    assert CONF not in w
    w.insert(2, CONF)

    # Titles come from the captions (steps_follow_videos_dec16 runs after this layer).
    hf = {x["slug"]: x for x in courses}["hire-faculty"]["steps"][0]
    assert "signed appointment letter" in hf["d"] and CRF not in hf["d"]
    hf["d"] += (" Faculty hires don't go through a requisition, so the background check isn't automated. Request it from PEBC, "
                f"the Pre-Employment Background Check team, on the Compliance Request Form ({CRF}).")
    ef = {x["slug"]: x for x in courses}["early-faculty-hire"]["steps"][7]
    assert ef["d"].startswith("A background check is required only if")
    ef["d"] = ("A background check is required only if the person needs access to people, buildings, or systems for more than five days. "
               f"Then request it from PEBC, the Pre-Employment Background Check team, on the Compliance Request Form ({CRF}). "
               "Otherwise the affiliate position needs no background check and no I-9.")
    by = {x["slug"]: x for x in courses}
    ea = by["end-assignment-vs-terminate"]
    assert ea["steps"][0]["d"].startswith("Go to Our Workforce > Employment Info")
    ea["steps"][0]["d"] += " Staff can hold only one assignment, so for staff, ending the job is a termination. More than one assignment applies to students and faculty."
    ea["intro"][0] += " Staff hold only one assignment."
    ea["watch"].insert(0, STAFF1 + " For staff, use Terminate Employment.")
    ob = by["offboarding-requirements"]
    assert ob["steps"][1]["d"].startswith("In Employment Info, check whether")
    ob["steps"][1]["d"] = ("Staff can hold only one assignment, so for staff, go straight to the termination. For a student or faculty member, "
                           "check Employment Info for other assignments, and end only yours if they keep one.")
    w = ob["watch"]; assert w[0].startswith("Do not terminate someone who keeps another job")
    w[0] = "Do not terminate a student or faculty member who keeps another job; end only your assignment. Staff hold only one assignment."
    return courses
