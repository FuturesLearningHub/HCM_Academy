# Packages every course explainer video into one ZIP for upload to Vimeo, with a manifest (videos.csv) that gives each file's
# title, description, section, module, and course link, so the Vimeo uploads are named and described consistently.
# Run: python3 tools/package_videos.py [output.zip]   (default: ~/Downloads/HCM_Academy_Videos.zip)
import csv, io, os, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
os.chdir(os.path.dirname(__file__))
import course_content as CC, modules as M

SITE = "https://hcmacademy-two.vercel.app"
out = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Downloads/HCM_Academy_Videos.zip")
B = {c["slug"]: c for c in CC.COURSES}
rows, missing = [], []
for si, s in enumerate(M.SECTIONS, 1):
    for mi, m in enumerate(s["modules"], 1):
        for l in m["lessons"]:
            if not isinstance(l, str):
                continue
            c = B[l]
            vids = c.get("videos") or ([c["video"]] if c.get("video") else [])   # a course can have a part 1 and a part 2
            if not vids:
                missing.append(l)
                continue
            for v in vids:
                name = os.path.basename(v["src"])[:-4]
                mp4 = os.path.join("..", "courses", l, "video", f"{name}.mp4")
                if not os.path.exists(mp4):
                    missing.append(name)
                    continue
                title = f"{c['title_pre']} {c['title_em']}".strip() + (f" (part {v['part']}: {v['title']})" if c.get("videos") else "")
                desc = (c.get("use_when") or "").strip()
                rows.append(dict(file=f"{si}-{s['id']}/{name}.mp4", title=f"HCM Academy: {title}", course=title,
                                 description=f"{desc} Course, job aid, and check: {SITE}/courses/{l}/".strip(),
                                 section=f"{si}. {s['title']}", module=m["title"], system=c.get("system", ""),
                                 course_url=f"{SITE}/courses/{l}/", src=mp4, poster=mp4[:-4] + ".jpg"))
if missing:
    print("missing videos (not packaged):", ", ".join(missing))
buf = io.StringIO()
w = csv.DictWriter(buf, fieldnames=["file", "title", "description", "section", "module", "system", "course_url", "vimeo_url"],
                   extrasaction="ignore")
w.writeheader()
for r in rows:
    w.writerow({**r, "vimeo_url": ""})
with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:   # MP4s are already compressed
    z.writestr("videos.csv", buf.getvalue())
    for r in rows:
        z.write(r["src"], r["file"])
        if os.path.exists(r["poster"]):
            z.write(r["poster"], r["file"][:-4] + ".jpg")
mb = os.path.getsize(out) / 1e6
print(f"wrote {out}: {len(rows)} videos, {mb:.0f} MB")
