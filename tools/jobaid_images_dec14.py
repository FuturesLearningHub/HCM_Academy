# Every step of a job aid for a course with a video gets a picture from that video (Dec 14, 2026, course owner request).
# Steps that came from a merged best-practices course had no picture; each now points to the video still that shows the same
# screen, or to the closing watch-outs card (step-wrap.jpg, captured from the last seconds of the video).
# apply(COURSES) runs after the other layers in tools/course_content.py and fails the build if a video course still has a gap.
CHANGED_ON = "Dec 14, 2026"
NOTES = {"create-position": "Every step in the detailed job aid and the Playbook now has a picture from the video, including the eight best practices."}

FILL = {
    "create-position": {
        "Inactivate and reactivate on purpose.": "step-wrap.jpg",
        "Use the job code from the memo.": "step-08.jpg",
        "Request new positions through VU Compensation.": "step-08.jpg",
        "Standard working hours are always 40.": "step-11.jpg",
        "Leave Manager blank on the position.": "step-08.jpg",
        "Set the real location.": "step-09.jpg",
        "Fix the position before the requisition.": "step-wrap.jpg",
        "Keep documents on the position.": "step-14.jpg",
    },
}

def apply(courses):
    gaps = []
    for c in courses:
        d = c.get("detailed")
        if not (c.get("video") and d): continue
        for x in d["steps"]:
            if not x.get("img"):
                x["img"] = FILL.get(c["slug"], {}).get(x["t"])
                if not x["img"]: gaps.append(f'{c["slug"]}: {x["t"]}')
    assert not gaps, "job aid steps with no video still: " + "; ".join(gaps)
    return courses
