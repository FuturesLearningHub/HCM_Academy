"""The video is the source of truth, checked last (Dec 18, 2026, course owner: "QA all content and make sure the videos
are the source of truth"). Runs after every other module, so a later edit can't leave a step title that differs from
its video's caption, and every job aid row repeats its step (title, detail, sub-bullets) with the step's picture."""
import steps_follow_videos_dec16 as SFV

CHANGED_ON = "Dec 18, 2026"
NOTES = {}


def apply(COURSES, VERIFY):
    SFV.apply(COURSES)
    for c in COURSES:
        d = c.get("detailed")
        if not d:
            continue
        assert len(d["steps"]) == len(c["steps"]), (c["slug"], len(d["steps"]), len(c["steps"]))
        for row, x in zip(d["steps"], c["steps"]):
            row["t"], row["d"] = x["t"], x.get("d", "")
            if x.get("sub"):
                row["sub"] = list(x["sub"])
            else:
                row.pop("sub", None)
