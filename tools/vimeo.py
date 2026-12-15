# Vimeo hosting for the explainer videos (Dec 14, 2026). tools/vimeo_links.csv maps each course slug to its Vimeo link,
# as https://vimeo.com/<id>/<hash> (the hash is the private key of an unlisted video). A course with a link plays the
# Vimeo player; a course without one keeps playing its local MP4. Replace a re-rendered video on Vimeo (Replace video)
# so its link never changes.
import csv, os, re

CSV = os.path.join(os.path.dirname(__file__), "vimeo_links.csv")

def links():
    if not os.path.exists(CSV):
        return {}
    with open(CSV, newline="") as f:
        return {r["slug"]: r["vimeo link"].strip() for r in csv.DictReader(f) if r.get("vimeo link", "").strip()}

def player(link):
    """https://vimeo.com/123/abc (or a player.vimeo.com URL with h=abc) -> the player URL."""
    m = re.search(r"vimeo\.com/(?:video/)?(\d+)(?:/([0-9a-f]+))?", link)
    assert m, f"not a Vimeo link: {link}"
    h = m.group(2) or (re.search(r"[?&]h=([0-9a-f]+)", link) or [None, None])[1]
    return f"https://player.vimeo.com/video/{m.group(1)}?" + (f"h={h}&" if h else "") + "dnt=1&title=0&byline=0&portrait=0"
