# Explainer videos for every remaining course (Dec 14, 2026, course owner request: "a video for everything, looking like our
# Vanderbilt Oracle system, with the images"). Each is built from tools/video/<slug>.html and narrated (Sarah Explains). Oracle
# steps are rebuilt in the look of Vanderbilt's Oracle screens from the HCM training recordings (Employment Info, Change
# Assignment, Change Salary, Individual Compensation); steps outside Oracle are a process board. The detailed job aid uses the
# course's own steps, one still per step from the video. As process documents arrive, a course's layer replaces its video.
# apply(COURSES) runs after the other layers in tools/course_content.py.
import os

CHANGED_ON = "Dec 14, 2026"
SIM = ("Screens from the HCM Academy training simulation of Vanderbilt's Oracle HCM, rebuilt from the HCM training recordings "
       "and standard Oracle. Names are fictional; check labels against your screen.")
BOARD = "Diagrams from the HCM Academy explainer video. The steps are the course's own."

# slug: kind (sim = Oracle screens, board = process board). Titles come from the course.
VIDEOS = {
    "job-architecture": "board",
    "job-architecture-oracle": "sim",
    "student-hiring-process": "board",
    "student-workers": "sim",
    "student-faculty-changes": "sim",
    "hire-interns": "board",
    "add-assignment": "sim",
    "hcm-role-in-payroll": "board",
    "sign-on-bonus": "sim",
    "staff-supplement": "sim",
    "net-one-time-stipend": "sim",
    "off-cycle-payment": "sim",
    "change-assignment": "sim",
    "change-working-hours": "sim",
    "change-salary": "sim",
    "promote": "sim",
    "transfer-without-requisition": "sim",
    "involuntary-termination": "sim",
    "reduction-in-force": "sim",
    "end-assignment-vs-terminate": "sim",
    "offboarding-requirements": "board",
    "leave-workflows": "sim",
    "fmla-tmla-transactions": "sim",
    "exempt-time-off": "sim",
    "costing-fundamentals": "sim",
    "enter-edit-costing": "sim",
    "what-to-attach": "board",
    "bi-intro-playbook": "sim",
    "reporting-201": "sim",
    "reporting-301": "sim",
}

NOTES = {s: ("New narrated explainer video, and a detailed job aid with a picture from the video for every step.") for s in VIDEOS}

def apply(courses):
    root = os.path.join(os.path.dirname(__file__), "..", "courses")
    by = {c["slug"]: c for c in courses}
    for slug, kind in VIDEOS.items():
        c = by[slug]
        name = f"{c['title_pre']} {c['title_em']}".strip()
        title, aid = name, f"{name}, step by step"
        from retire_individual_comp_dec16 import RETIRED   # retired Dec 16, 2026: media removed, the course leaves at the end
        from promotions_transfers_dec16 import RETIRED as R2
        if slug not in RETIRED and slug not in R2 and not os.path.exists(os.path.join(root, slug, "video", f"{slug}.mp4")):
            # Still rendering: leave the course as it was. VIDEOS_STRICT=1 makes the final build fail instead.
            assert not os.environ.get("VIDEOS_STRICT"), f"no video for {slug}"
            continue
        c["video"] = {"src": f"video/{slug}.mp4", "poster": f"video/{slug}.jpg", "title": title, "narrated": True, "kind": kind}
        c["detailed"] = {"title": aid, "source": SIM if kind == "sim" else BOARD,
                         "steps": [{"t": s["t"], "d": s.get("d", ""), "img": f"step-{i:02d}.jpg"} for i, s in enumerate(c["steps"], 1)]}
    return courses
