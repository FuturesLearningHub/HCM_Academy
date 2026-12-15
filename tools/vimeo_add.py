"""Add Vimeo links to tools/vimeo_links.csv from pasted embed codes or links.
Usage: python3 tools/vimeo_add.py < pasted.txt   (embed titles must be the course slug, as Vimeo names them from the file)"""
import csv, re, sys, os
P = os.path.join(os.path.dirname(__file__), "vimeo_links.csv")
text = sys.stdin.read()
rows = list(csv.DictReader(open(P, newline="")))
by = {r["slug"]: r for r in rows}
for m in re.finditer(r'player\.vimeo\.com/video/(\d+)\?(?:h=([0-9a-f]+))?[^>]*?title="([^"]+)"', text):
    vid, h, slug = m.groups()
    slug = slug.strip().removesuffix(".mp4")
    if slug not in by:
        print("not a course slug:", slug); continue
    by[slug]["vimeo link"] = f"https://vimeo.com/{vid}" + (f"/{h}" if h else ""); print("added", slug)
    st = by[slug].get("status", "")
    if st == "Upload": by[slug]["status"] = "Done"
    elif st.startswith("Wait"): by[slug]["status"] = "Done"   # the new file was ready before upload
with open(P, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(sum(1 for r in rows if r["vimeo link"]), "of", len(rows), "videos have a Vimeo link")
