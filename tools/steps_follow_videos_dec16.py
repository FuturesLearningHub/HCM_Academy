"""The video is the source of truth (Dec 16, 2026, course owner): every step title in a course with a screen video is the
caption that video shows for that step. A course with two screen videos (part 1, part 2) numbers part 2's captions after
part 1's steps. The job aid rows follow the steps. Runs after jobaid_images_dec14, which keys a few pictures by title."""
import os, re
from faculty_dec16 import _edit

CHANGED_ON = "Dec 16, 2026"
NOTES = {}   # filled by apply(): only courses whose titles changed
NOTE = "Step titles now match the captions in the video."
CAP = re.compile(r"""capS\((\d+),\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")""")
HERE = os.path.dirname(os.path.abspath(__file__))


def captions(src):
    h = open(os.path.join(HERE, "video", os.path.basename(src)[:-4] + ".html"), encoding="utf-8").read()
    return {int(m.group(1)): (m.group(2) if m.group(2) is not None else m.group(3)).replace("\\'", "'").replace('\\"', '"')
            for m in CAP.finditer(h)}


def apply(courses):
    for c in courses:
        vs = [v for v in (c.get("videos") or ([c["video"]] if c.get("video") else [])) if v.get("kind") == "sim"]
        if not vs: continue
        caps, off = {}, 0
        for v in vs:
            k = captions(v["src"])
            caps.update({off + n: t for n, t in k.items()})
            off += max(k) if k else 0
        st = c["steps"]
        assert max(caps) <= len(st), (c["slug"], max(caps), len(st))
        edits = [(n, "t", st[n - 1]["t"], t) for n, t in sorted(caps.items()) if st[n - 1]["t"] != t]
        if edits:
            _edit(c, edits, c["slug"])
            NOTES[c["slug"]] = NOTE
    return courses
