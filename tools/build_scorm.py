#!/usr/bin/env python3
"""Package HCM Academy as SCORM 1.2 and SCORM 2004 (4th Edition) zip files for an LMS.

  python3 tools/build_courses.py      # first, so the pages are current
  python3 tools/build_scorm.py        # writes ~/Downloads/HCM_Academy_SCORM/HCM_Academy_SCORM_1.2.zip and ..._2004.zip,
                                      # plus one file per section: sections/HCM_Academy_0N_<Section>_SCORM_<version>.zip
                                      # and one per assessment: assessments/HCM_Academy_00_Pre-Assessment_SCORM_<version>.zip, ..._08_Post-Assessment_...

The full package: one SCO holds the whole academy: landing page, courses, pre-assessment, final assessment, Playbook and
What changed. A section package (tools/modules.py) holds one section: its section page, its module pages, and their
courses. It starts on the section page, has no pre-assessment lock, and is complete when every course in it is. scorm.html is the launch page: it connects to the LMS and shows the academy in a frame.
Each page loads scorm/bridge.js first, which saves progress through the launch page to the LMS.
The public site is not changed by this build: without the launch page the bridge does nothing.

In the package (only):
  - folder links (courses/x/) point at index.html, since LMS file servers often do not serve folders
  - the Mock-up buttons (Mark all complete, Reset demo) are hidden
  - rows with no course yet are shown but do not count toward completion
  - pages outside the package open in a new tab
"""
import html, json, os, re, shutil, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import governance as G  # noqa: E402
from oracle_codes import scorm_name  # noqa: E402

SRC = os.path.join(HERE, "scorm")
# Zips go to Downloads, never into the repo under Documents (course owner, Dec 17, 2026). SCORM_OUT overrides.
DIST = os.environ.get("SCORM_OUT") or os.path.join(os.path.expanduser("~"), "Downloads", "HCM_Academy_SCORM")
INCLUDE = ["index.html", "assets", "courses", "sections", "modules", "assessment", "changes",
           "playbook/index.html", "playbook/playbook.css", "playbook/HCM_Playbook.pdf"]
SKIP = re.compile(r"(^|/)(__pycache__|\.DS_Store|Thumbs\.db)(/|$)|\.pyc$")
# Videos play from Vimeo (tools/vimeo_links.csv), so packages leave the MP4 files out. VIDEO_FILES=1 keeps them.
if os.environ.get("VIDEO_FILES") != "1":
    SKIP = re.compile(SKIP.pattern + r"|\.mp4$")
TITLE = "HCM Academy"
IDENT = "vu-hcm-academy"

landing = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
SLUGS = list(dict.fromkeys(re.findall(r'data-course="([^"]+)"', landing)))
PASS = float(re.search(r"\bpass:\s*([0-9.]+)", open(os.path.join(ROOT, "assets", "assessments.js"), encoding="utf-8").read()).group(1))
MASTERY = round(PASS * 100)


def course_minutes():
    from course_content import COURSES
    return sum(int(re.match(r"\d+", c["time"]).group()) for c in COURSES if c["slug"] in SLUGS)


def stage_files(stage, include=None):
    for item in include or INCLUDE:
        src = os.path.join(ROOT, item)
        if os.path.isdir(src):
            for dp, dn, fn in os.walk(src):
                dn[:] = [d for d in dn if not SKIP.search(d)]
                for f in fn:
                    rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/")
                    if SKIP.search(rel): continue
                    os.makedirs(os.path.dirname(os.path.join(stage, rel)), exist_ok=True)
                    shutil.copy2(os.path.join(dp, f), os.path.join(stage, rel))
        else:
            os.makedirs(os.path.dirname(os.path.join(stage, item)) or stage, exist_ok=True)
            shutil.copy2(src, os.path.join(stage, item))


FOLDER = re.compile(r'(href)="((?:\.\./|\./|[A-Za-z0-9_.-]+/)*)(#[^"]*)?"')


def rewrite(stage):
    """Bridge first in every page; folder links to index.html."""
    pages = []
    for dp, _, fn in os.walk(stage):
        for f in fn:
            if f.endswith(".html"): pages.append(os.path.join(dp, f))
    for p in pages:
        rel = os.path.relpath(p, stage).replace(os.sep, "/")
        up = "../" * rel.count("/")
        s = open(p, encoding="utf-8").read()

        def fix(m):
            path, frag = m.group(2), m.group(3) or ""
            if path == "" and frag: return m.group(0)          # in-page anchor
            if path in ("", "./"): path = "./"
            return f'{m.group(1)}="{path}index.html{frag}"'
        s = FOLDER.sub(fix, s)
        assert s.count("<head>") == 1, rel
        s = s.replace("<head>", f'<head>\n<script src="{up}scorm/bridge.js"></script>', 1)
        open(p, "w", encoding="utf-8").write(s)
    return pages


REF = re.compile(r'(?:href|src)="([^"]*)"')
CSSURL = re.compile(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)")


def check_links(stage):
    """Every link and asset inside the package must point at a file in it."""
    missing = []
    for dp, _, fn in os.walk(stage):
        for f in fn:
            if not f.endswith((".html", ".css")): continue
            p = os.path.join(dp, f); s = open(p, encoding="utf-8").read()
            s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
            refs = REF.findall(s) if f.endswith(".html") else CSSURL.findall(s)
            if f.endswith(".html"):
                for st in re.findall(r"<style[^>]*>(.*?)</style>", s, re.S): refs += CSSURL.findall(st)
            for r in refs:
                r = html.unescape(r)
                if re.match(r"^[a-z][a-z0-9+.-]*:|^//|^#|^$", r, re.I): continue
                path = r.split("#")[0].split("?")[0]
                if not path: continue
                tgt = os.path.normpath(os.path.join(dp, path))
                if not tgt.startswith(stage) or not os.path.isfile(tgt):
                    missing.append(f"{os.path.relpath(p, stage)} -> {r}")
    return missing


def manifest_12(files, minutes, ident=IDENT, title=None, mastery=True):
    fl = "\n".join(f'      <file href="{html.escape(f)}"/>' for f in files)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{ident}" version="1.0"
  xmlns="http://www.imsproject.org/xsd/imscp_rootv1p1p2"
  xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_rootv1p2"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://www.imsproject.org/xsd/imscp_rootv1p1p2 imscp_rootv1p1p2.xsd http://www.imsglobal.org/xsd/imsmd_rootv1p2p1 imsmd_rootv1p2p1.xsd http://www.adlnet.org/xsd/adlcp_rootv1p2 adlcp_rootv1p2.xsd">
  <metadata>
    <schema>ADL SCORM</schema>
    <schemaversion>1.2</schemaversion>
  </metadata>
  <organizations default="org-hcm-academy">
    <organization identifier="org-hcm-academy">
      <title>{TITLE} ({G.EDITION})</title>
      <item identifier="item-hcm-academy" identifierref="res-hcm-academy" isvisible="true">
        <title>{title or f"{TITLE}: {len(SLUGS)} courses, about {round(minutes / 60, 1)} hours"}</title>
{f"        <adlcp:masteryscore>{MASTERY}</adlcp:masteryscore>" if mastery else ""}
      </item>
    </organization>
  </organizations>
  <resources>
    <resource identifier="res-hcm-academy" type="webcontent" adlcp:scormtype="sco" href="scorm.html">
{fl}
    </resource>
  </resources>
</manifest>
'''


def manifest_2004(files, minutes, ident=IDENT, title=None, mastery=True, measure=False):
    obj = (f'''          <imsss:objectives>
            <imsss:primaryObjective objectiveID="pass" satisfiedByMeasure="true">
              <imsss:minNormalizedMeasure>{PASS}</imsss:minNormalizedMeasure>
            </imsss:primaryObjective>
          </imsss:objectives>
''' if measure else "")
    fl = "\n".join(f'      <file href="{html.escape(f)}"/>' for f in files)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{ident}" version="1.0"
  xmlns="http://www.imsglobal.org/xsd/imscp_v1p1"
  xmlns:adlcp="http://www.adlnet.org/xsd/adlcp_v1p3"
  xmlns:adlseq="http://www.adlnet.org/xsd/adlseq_v1p3"
  xmlns:adlnav="http://www.adlnet.org/xsd/adlnav_v1p3"
  xmlns:imsss="http://www.imsglobal.org/xsd/imsss"
  xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
  xsi:schemaLocation="http://www.imsglobal.org/xsd/imscp_v1p1 imscp_v1p1.xsd http://www.adlnet.org/xsd/adlcp_v1p3 adlcp_v1p3.xsd http://www.adlnet.org/xsd/adlseq_v1p3 adlseq_v1p3.xsd http://www.adlnet.org/xsd/adlnav_v1p3 adlnav_v1p3.xsd http://www.imsglobal.org/xsd/imsss imsss_v1p0.xsd">
  <metadata>
    <schema>ADL SCORM</schema>
    <schemaversion>2004 4th Edition</schemaversion>
  </metadata>
  <organizations default="org-hcm-academy">
    <organization identifier="org-hcm-academy">
      <title>{TITLE} ({G.EDITION})</title>
      <item identifier="item-hcm-academy" identifierref="res-hcm-academy" isvisible="true">
        <title>{title or f"{TITLE}: {len(SLUGS)} courses, about {round(minutes / 60, 1)} hours"}</title>
        <imsss:sequencing>
{obj}          <imsss:deliveryControls tracked="true" completionSetByContent="true" objectiveSetByContent="true"/>
        </imsss:sequencing>
        <adlnav:presentation>
          <adlnav:navigationInterface>
            <adlnav:hideLMSUI>previous</adlnav:hideLMSUI>
            <adlnav:hideLMSUI>continue</adlnav:hideLMSUI>
          </adlnav:navigationInterface>
        </adlnav:presentation>
      </item>
    </organization>
  </organizations>
  <resources>
    <resource identifier="res-hcm-academy" type="webcontent" adlcp:scormType="sco" href="scorm.html">
{fl}
    </resource>
  </resources>
</manifest>
'''


def build(version, minutes):
    tag = "1.2" if version == "1.2" else "2004"
    stage = os.path.join(DIST, f"scorm-{tag}")
    if os.path.isdir(stage): shutil.rmtree(stage)
    os.makedirs(stage)
    stage_files(stage)
    pages = rewrite(stage)
    os.makedirs(os.path.join(stage, "scorm"))
    for f in ("runtime.js", "bridge.js"): shutil.copy2(os.path.join(SRC, f), os.path.join(stage, "scorm", f))
    cfg = dict(version=tag, slugs=SLUGS, pass_mark=PASS, title=TITLE, edition=G.EDITION)
    shell = open(os.path.join(SRC, "scorm.html"), encoding="utf-8").read()
    assert "/*CONFIG*/{}" in shell
    open(os.path.join(stage, "scorm.html"), "w", encoding="utf-8").write(shell.replace("/*CONFIG*/{}", json.dumps(cfg)))

    missing = check_links(stage)
    if missing:
        print("\n".join(missing[:40])); sys.exit(f"SCORM {tag}: {len(missing)} links point outside the package")

    files = []
    for dp, _, fn in os.walk(stage):
        for f in fn: files.append(os.path.relpath(os.path.join(dp, f), stage).replace(os.sep, "/"))
    files.sort(key=lambda f: (f != "scorm.html", f))
    xsd_dir = os.path.join(SRC, "xsd", "12" if tag == "1.2" else "2004")
    for f in sorted(os.listdir(xsd_dir)): shutil.copy2(os.path.join(xsd_dir, f), os.path.join(stage, f))
    man = (manifest_12 if tag == "1.2" else manifest_2004)(files, minutes)
    open(os.path.join(stage, "imsmanifest.xml"), "w", encoding="utf-8").write(man)
    subprocess.run(["xmllint", "--noout", os.path.join(stage, "imsmanifest.xml")], check=True)

    out = os.path.join(DIST, f"HCM_Academy_SCORM_{tag}.zip")
    if os.path.exists(out): os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        allf = ["imsmanifest.xml"] + sorted(f for f in os.listdir(stage) if f.endswith((".xsd", ".dtd"))) + files
        for f in allf:
            zi = zipfile.ZipInfo(f, date_time=(2026, 11, 17, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_STORED if f.endswith((".pdf", ".woff2", ".png", ".jpg")) else zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            with open(os.path.join(stage, f), "rb") as fh: z.writestr(zi, fh.read())
    shutil.rmtree(stage)   # only the zip is kept
    print(f"SCORM {tag}: {out} ({os.path.getsize(out) / 1e6:.1f} MB, {len(files)} files, {len(pages)} pages)")
    return out


LIVE = "https://hcmacademy-two.vercel.app/"   # pages a section package does not hold open on the public site


def outside(stage, sec_page):
    """In a section package: links to the landing page go to the section page; other pages it does not hold go to the public site."""
    for dp, _, fn in os.walk(stage):
        for f in fn:
            if not f.endswith(".html"): continue
            p = os.path.join(dp, f); s = open(p, encoding="utf-8").read()
            def fix(m):
                attr, r = m.group(1), m.group(2)
                if re.match(r"^[a-z][a-z0-9+.-]*:|^//|^#|^$", r, re.I): return m.group(0)
                path, _, frag = r.partition("#"); path = path.split("?")[0]
                tgt = os.path.normpath(os.path.join(dp, path))
                if tgt.startswith(stage) and os.path.isfile(tgt): return m.group(0)
                rel = os.path.relpath(tgt, stage).replace(os.sep, "/")
                if rel == "index.html": return f'{attr}="{os.path.relpath(os.path.join(stage, sec_page), dp)}"'
                if rel.endswith("/index.html"): rel = rel[:-len("index.html")]
                return f'{attr}="{LIVE}{rel}{"#" + frag if frag else ""}"'
            s = re.sub(r'(href)="([^"]*)"', fix, s)
            open(p, "w", encoding="utf-8").write(s)


def zip_stage(stage, files, out):
    if os.path.exists(out): os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        allf = ["imsmanifest.xml"] + sorted(f for f in os.listdir(stage) if f.endswith((".xsd", ".dtd"))) + files
        for f in allf:
            zi = zipfile.ZipInfo(f, date_time=(2026, 11, 17, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_STORED if f.endswith((".pdf", ".woff2", ".png", ".jpg")) else zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            with open(os.path.join(stage, f), "rb") as fh: z.writestr(zi, fh.read())


def build_section(version, s):
    from course_content import COURSES
    tag = "1.2" if version == "1.2" else "2004"
    slugs = [x for m in s["modules"] for x in m["slugs"]]
    minutes = sum(int(re.match(r"\d+", c["time"]).group()) for c in COURSES if c["slug"] in slugs)
    name = re.sub(r"[^A-Za-z0-9]+", "_", s["title"]).strip("_")
    stage = os.path.join(DIST, "sections", f"stage-{s['no']}-{tag}")
    if os.path.isdir(stage): shutil.rmtree(stage)
    os.makedirs(stage)
    include = (["assets", "courses/course.css", "courses/course.js", f"sections/{s['id']}"]
               + [f"modules/{m['slug']}" for m in s["modules"]] + [f"courses/{x}" for x in slugs])
    stage_files(stage, include)
    start = f"sections/{s['id']}/index.html"
    pages = rewrite(stage)
    outside(stage, start)
    sp = os.path.join(stage, start); s_ = open(sp, encoding="utf-8").read()   # the section page is the top of the package: no "All sections" link
    s_ = re.sub(r'\s*<a class="back" href="index.html">&larr; All sections</a>', "", s_)
    open(sp, "w", encoding="utf-8").write(s_)
    os.makedirs(os.path.join(stage, "scorm"))
    for f in ("runtime.js", "bridge.js"): shutil.copy2(os.path.join(SRC, f), os.path.join(stage, "scorm", f))
    title = f"{TITLE} {s['no']}: {s['title']}"
    cfg = dict(version=tag, mode="section", slugs=slugs, start=start, title=title, edition=G.EDITION)
    shell = open(os.path.join(SRC, "scorm.html"), encoding="utf-8").read()
    shell = shell.replace("<title>HCM Academy</title>", f"<title>{html.escape(title)}</title>").replace('title="HCM Academy"', f'title="{html.escape(title)}"')
    open(os.path.join(stage, "scorm.html"), "w", encoding="utf-8").write(shell.replace("/*CONFIG*/{}", json.dumps(cfg)))
    missing = check_links(stage)
    if missing:
        print("\n".join(missing[:40])); sys.exit(f"SCORM {tag} section {s['no']}: {len(missing)} links point outside the package")
    files = []
    for dp, _, fn in os.walk(stage):
        for f in fn: files.append(os.path.relpath(os.path.join(dp, f), stage).replace(os.sep, "/"))
    files.sort(key=lambda f: (f != "scorm.html", f))
    xsd_dir = os.path.join(SRC, "xsd", "12" if tag == "1.2" else "2004")
    for f in sorted(os.listdir(xsd_dir)): shutil.copy2(os.path.join(xsd_dir, f), os.path.join(stage, f))
    label = f"{title}: {len(s['modules'])} modules, {len(slugs)} courses, about {minutes} min"
    man = (manifest_12 if tag == "1.2" else manifest_2004)(files, minutes, ident=f"{IDENT}-{s['id']}", title=html.escape(label), mastery=False)
    man = man.replace("<title>HCM Academy (", f"<title>{html.escape(title)} (", 1)
    open(os.path.join(stage, "imsmanifest.xml"), "w", encoding="utf-8").write(man)
    subprocess.run(["xmllint", "--noout", os.path.join(stage, "imsmanifest.xml")], check=True)
    out = os.path.join(DIST, "sections", f"HCM_Academy_{s['no']}_{name}_SCORM_{tag}.zip")
    zip_stage(stage, files, out)
    shutil.rmtree(stage)
    print(f"  {os.path.basename(out)} ({os.path.getsize(out) / 1e6:.1f} MB, {len(slugs)} courses, {len(pages)} pages)")
    return out


def build_course(version, s, n, slug):
    """One course on its own (one Oracle Learning offering): opens on the course page, complete when the course is."""
    from course_content import COURSES
    c = {x["slug"]: x for x in COURSES}[slug]
    tag = "1.2" if version == "1.2" else "2004"
    minutes = int(re.match(r"\d+", c["time"]).group())
    d = os.path.join(DIST, "courses", f"{s['no']}_{re.sub(r'[^A-Za-z0-9]+', '_', s['title']).strip('_')}")
    os.makedirs(d, exist_ok=True)
    stage = os.path.join(d, f"stage-{slug}-{tag}")
    if os.path.isdir(stage): shutil.rmtree(stage)
    os.makedirs(stage)
    stage_files(stage, ["assets", "courses/course.css", "courses/course.js", f"courses/{slug}"])
    start = f"courses/{slug}/index.html"
    pages = rewrite(stage)
    outside(stage, start)
    os.makedirs(os.path.join(stage, "scorm"))
    for f in ("runtime.js", "bridge.js"): shutil.copy2(os.path.join(SRC, f), os.path.join(stage, "scorm", f))
    title = f"{TITLE}: {c['name']}"
    cfg = dict(version=tag, mode="section", slugs=[slug], start=start, title=title, edition=G.EDITION)
    shell = open(os.path.join(SRC, "scorm.html"), encoding="utf-8").read()
    shell = shell.replace("<title>HCM Academy</title>", f"<title>{html.escape(title)}</title>").replace('title="HCM Academy"', f'title="{html.escape(title)}"')
    open(os.path.join(stage, "scorm.html"), "w", encoding="utf-8").write(shell.replace("/*CONFIG*/{}", json.dumps(cfg)))
    missing = check_links(stage)
    if missing:
        print("\n".join(missing[:40])); sys.exit(f"SCORM {tag} course {slug}: {len(missing)} links point outside the package")
    files = []
    for dp, _, fn in os.walk(stage):
        for f in fn: files.append(os.path.relpath(os.path.join(dp, f), stage).replace(os.sep, "/"))
    files.sort(key=lambda f: (f != "scorm.html", f))
    xsd_dir = os.path.join(SRC, "xsd", "12" if tag == "1.2" else "2004")
    for f in sorted(os.listdir(xsd_dir)): shutil.copy2(os.path.join(xsd_dir, f), os.path.join(stage, f))
    man = (manifest_12 if tag == "1.2" else manifest_2004)(files, minutes, ident=f"{IDENT}-{slug}", title=html.escape(f"{title}, about {minutes} min"), mastery=False)
    man = man.replace("<title>HCM Academy (", f"<title>{html.escape(title)} (", 1)
    open(os.path.join(stage, "imsmanifest.xml"), "w", encoding="utf-8").write(man)
    subprocess.run(["xmllint", "--noout", os.path.join(stage, "imsmanifest.xml")], check=True)
    out = os.path.join(d, scorm_name(slug, tag))
    zip_stage(stage, files, out)
    shutil.rmtree(stage)
    print(f"  {os.path.relpath(out, DIST)} ({os.path.getsize(out) / 1e6:.1f} MB, {len(pages)} pages)")
    return out


ASSESS_FILES = {"pre": ("00", "Pre-Assessment", "Pre-assessment"), "final": ("08", "Post-Assessment", "Post-assessment (final)")}


def build_assessment(version, kind):
    """One assessment on its own: opens straight to the questions, no course lock. Pre: completed with its score.
    Final: passed or failed against the pass mark (the manifest carries the mastery score), with the score; it also reports
    the learner's pre-assessment score when this browser has it, so the LMS can show growth."""
    tag = "1.2" if version == "1.2" else "2004"
    no, fname, label = ASSESS_FILES[kind]
    stage = os.path.join(DIST, "assessments", f"stage-{kind}-{tag}")
    if os.path.isdir(stage): shutil.rmtree(stage)
    os.makedirs(stage)
    stage_files(stage, ["assets", "courses/course.css", f"assessment/{kind}"])
    start = f"assessment/{kind}/index.html"
    pages = rewrite(stage)
    outside(stage, start)
    sp = os.path.join(stage, start); s_ = open(sp, encoding="utf-8").read()   # the assessment is the whole package: no "All courses" link
    s_ = re.sub(r'\s*<a class="back" href="[^"]*">&larr; All courses</a>', "", s_)
    open(sp, "w", encoding="utf-8").write(s_)
    os.makedirs(os.path.join(stage, "scorm"))
    for f in ("runtime.js", "bridge.js"): shutil.copy2(os.path.join(SRC, f), os.path.join(stage, "scorm", f))
    title = f"{TITLE} {label}"
    cfg = dict(version=tag, mode="assessment", kind=kind, slugs=[], start=start, pass_mark=PASS, title=title, edition=G.EDITION)
    shell = open(os.path.join(SRC, "scorm.html"), encoding="utf-8").read()
    shell = shell.replace("<title>HCM Academy</title>", f"<title>{html.escape(title)}</title>").replace('title="HCM Academy"', f'title="{html.escape(title)}"')
    open(os.path.join(stage, "scorm.html"), "w", encoding="utf-8").write(shell.replace("/*CONFIG*/{}", json.dumps(cfg)))
    missing = check_links(stage)
    if missing:
        print("\n".join(missing[:40])); sys.exit(f"SCORM {tag} {kind} assessment: {len(missing)} links point outside the package")
    files = []
    for dp, _, fn in os.walk(stage):
        for f in fn: files.append(os.path.relpath(os.path.join(dp, f), stage).replace(os.sep, "/"))
    files.sort(key=lambda f: (f != "scorm.html", f))
    xsd_dir = os.path.join(SRC, "xsd", "12" if tag == "1.2" else "2004")
    for f in sorted(os.listdir(xsd_dir)): shutil.copy2(os.path.join(xsd_dir, f), os.path.join(stage, f))
    bank = open(os.path.join(ROOT, "assets", "assessments.js"), encoding="utf-8").read()
    n = bank.split("\n  final:", 1)[0 if kind == "pre" else 1].count('"topic"')
    minutes = 5 if kind == "pre" else 15
    desc = (f"{title}: {n} questions, not graded" if kind == "pre" else f"{title}: {n} questions, {MASTERY}% to pass")
    man = (manifest_12(files, minutes, ident=f"{IDENT}-{kind}-assessment", title=html.escape(desc), mastery=(kind == "final")) if tag == "1.2" else
           manifest_2004(files, minutes, ident=f"{IDENT}-{kind}-assessment", title=html.escape(desc), mastery=(kind == "final"), measure=(kind == "final")))
    man = man.replace("<title>HCM Academy (", f"<title>{html.escape(title)} (", 1)
    open(os.path.join(stage, "imsmanifest.xml"), "w", encoding="utf-8").write(man)
    subprocess.run(["xmllint", "--noout", os.path.join(stage, "imsmanifest.xml")], check=True)
    out = os.path.join(DIST, "assessments", f"HCM_Academy_{no}_{fname}_SCORM_{tag}.zip")
    zip_stage(stage, files, out)
    shutil.rmtree(stage)
    print(f"  {os.path.basename(out)} ({os.path.getsize(out) / 1e6:.1f} MB, {n} questions)")
    return out


if __name__ == "__main__":
    # the longest progress record must fit SCORM 1.2's 4,096-character suspend_data
    worst = len(json.dumps({"p": 1, "f": 1, "d": SLUGS, "t": len(SLUGS), "b": 100}))
    assert worst < 3800, f"progress record is {worst} characters"
    minutes = course_minutes()
    print(f"{len(SLUGS)} courses, {minutes} minutes of courses, pass mark {MASTERY}%, progress record up to {worst} characters")
    os.makedirs(DIST, exist_ok=True)
    if not (os.environ.get("SECTION") or os.environ.get("COURSES") or os.environ.get("ASSESS")):
        for v in ("1.2", "2004"): build(v, minutes)
    from modules import SECTIONS
    if os.environ.get("ASSESS"):   # ASSESS=1: only the pre- and post-assessment files
        os.makedirs(os.path.join(DIST, "assessments"), exist_ok=True)
        for v in ("1.2", "2004"):
            for k in ("pre", "final"): build_assessment(v, k)
        sys.exit(0)
    if os.environ.get("COURSES"):   # COURSES=1: one file per course in that section (Oracle Learning offerings)
        sec = SECTIONS[int(os.environ["COURSES"]) - 1]
        slugs = [x for m in sec["modules"] for x in m["slugs"]]
        for v in ("1.2", "2004"):
            for n, slug in enumerate(slugs, 1): build_course(v, sec, n, slug)
        sys.exit(0)
    if os.environ.get("SECTION"):   # SECTION=1: only that section's files
        os.makedirs(os.path.join(DIST, "sections"), exist_ok=True)
        for v in ("1.2", "2004"): build_section(v, SECTIONS[int(os.environ["SECTION"]) - 1])
        sys.exit(0)
    os.makedirs(os.path.join(DIST, "sections"), exist_ok=True)
    print(f"section files ({len(SECTIONS)} sections):")
    for v in ("1.2", "2004"):
        for s in SECTIONS: build_section(v, s)
    os.makedirs(os.path.join(DIST, "assessments"), exist_ok=True)
    print("assessment files (one each, standalone):")
    for v in ("1.2", "2004"):
        for k in ("pre", "final"): build_assessment(v, k)
