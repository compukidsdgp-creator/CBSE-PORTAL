"""Internal links for search engines and students — injected at publish time (pages-deploy), never into source files.

  python3 seo_links.py deploy     on the build copy: every subject Mock Zone page gets a "Study <subject> chapter by
                                  chapter" map (notes · chapter quiz · labs · formulas) between <!-- STUDY-MAP:START/END -->
  python3 seo_links.py check      print what would be injected (counts per page), change nothing

Why at publish time: the map always reflects what is live today (new notes appear by themselves), and frozen
source pages are never edited.
"""
import html as H
import re
import sys
from pathlib import Path

import syllabus

ROOT = Path(__file__).resolve().parent
A, B = "<!-- STUDY-MAP:START -->", "<!-- STUDY-MAP:END -->"

# subject key -> (mock page, lab folder or None)
PAGES = {
    "class10/science": ("cbse-class-10-science-mock-tests.html", None),
    "class10/maths": ("cbse-class-10-maths-standard-mock-tests.html", "mathematics"),
    "class10/social-science": ("cbse-class-10-social-science-mock-tests.html", None),
    "class10/computer-applications": ("cbse-class-10-computer-applications-mock-tests.html", "computer-science"),
    "class10/english-ll": ("cbse-class-10-english-language-literature-mock-tests.html", None),
    "class10/english-comm": ("cbse-class-10-english-communicative-mock-tests.html", None),
    "class10/hindi-a": ("cbse-class-10-hindi-course-a-mock-tests.html", None),
    "class12/physics": ("cbse-class-12-physics-mock-papers.html", "physics"),
    "class12/chemistry": ("cbse-class-12-chemistry-mock-papers.html", "chemistry"),
    "class12/biology": ("cbse-class-12-biology-mock-papers.html", "biology"),
    "class12/maths": ("cbse-class-12-maths-mock-papers.html", "mathematics"),
    "class12/english-core": ("cbse-class-12-english-core-mock-papers.html", None),
}
EXTRA = {  # second page that shares a syllabus
    "cbse-class-10-maths-basic-mock-tests.html": "class10/maths",
}
# pages with no syllabus entry (frozen subjects): links only, built from what exists
PLAIN = {
    "cbse-class-10-ai-mock-papers.html": ("Artificial Intelligence (417)", "10", [
        ("📒 Class 10 AI study notes", "resources/ai-x.html"), ("🧪 AI & ML virtual labs", "virtual-labs/ai-ml/index.html"),
        ("📖 Introduction to AI — chapter quiz", "chapters/ai-introduction-10.html")]),
    "cbse-class-12-computer-science-mock-papers.html": ("Computer Science (083)", "12", [
        ("📒 Class 12 Computer Science study notes", "resources/cs-xii.html"),
        ("🧪 Computer Science virtual labs", "virtual-labs/computer-science/index.html")]),
}
CSS = ("<style>.smap{max-width:980px;margin:28px auto;padding:0 18px;font-size:15px;line-height:1.5}"
       ".smap h2{font-size:1.3em;margin:0 0 6px}.smap p{margin:0 0 12px;color:#4a5568}"
       ".smap table{width:100%;border-collapse:collapse}.smap td{padding:9px 6px;border-bottom:1px solid rgba(120,130,150,.25);vertical-align:top}"
       ".smap td:first-child{font-weight:600}.smap a{display:inline-block;margin:0 10px 4px 0;padding:4px 0;font-weight:600;color:#1a56b0;text-decoration:underline}"
       ".smap .more a{background:rgba(26,86,176,.08);border-radius:10px;padding:8px 12px;text-decoration:none}"
       "@media(max-width:600px){.smap td{display:block;border:0;padding:2px 0}.smap tr{display:block;padding:9px 0;border-bottom:1px solid rgba(120,130,150,.25)}}"
       "@media(prefers-color-scheme:dark){.smap p{color:#aab4c4}.smap a{color:#8ab4ff}}</style>")


def live(rel):
    p = ROOT / rel
    if not p.exists():
        return False
    if p.suffix == ".html":
        head = p.read_text(encoding="utf-8", errors="ignore")[:6000]
        if "noindex" in head:
            return False
    return True


def block(key, page):
    subj = next(s for s in syllabus.SUBJECTS if s["key"] == key)
    cls, slug = subj["class"], key.split("/")[1]
    lab = PAGES.get(key, (None, None))[1]
    rows, n = [], 0
    for c in [c for c in syllabus.chapters() if c["subject"] == key]:
        links = []
        note = f"notes/class-{cls}/{slug}/{c['slug']}.html"
        if live(note):
            links.append(f'<a href="{note}">Notes</a>')
        if c.get("quiz") and live(f"chapters/{c['quiz']}.html"):
            links.append(f'<a href="chapters/{c["quiz"]}.html">Chapter quiz</a>')
        n += len(links)
        rows.append(f"<tr><td>{c['number']}. {H.escape(c['title'])}</td><td>{' '.join(links) or '—'}</td></tr>")
    if n == 0:
        return None, 0
    more = []
    if live(f"notes/class-{cls}/{slug}/index.html"):
        more.append(f'<a href="notes/class-{cls}/{slug}/">📒 All Class {cls} {H.escape(subj["name"])} chapter notes</a>')
    for hub in subj.get("hubs", []):
        if live(hub):
            more.append(f'<a href="{hub}">📚 {H.escape(subj["name"])} study resources</a>')
            break
    if key == "class10/science":
        for f, t in (("physics", "Physics"), ("chemistry", "Chemistry"), ("biology", "Biology")):
            more.append(f'<a href="virtual-labs/{f}/index.html">🧪 {t} virtual labs</a>')
    elif lab and live(f"virtual-labs/{lab}/index.html"):
        more.append(f'<a href="virtual-labs/{lab}/index.html">🧪 {H.escape(subj["name"].split(" (")[0])} virtual labs</a>')
    if slug in ("science", "maths", "physics", "chemistry") and live("formula-board/index.html"):
        more.append('<a href="formula-board/">🧮 Formula board</a>')
    name = subj["name"].split(" (")[0]
    h = (f'{A}{CSS}<section class="smap" aria-label="Chapter-wise study map"><h2>Study Class {cls} {H.escape(name)} chapter by chapter</h2>'
         f'<p>Every chapter of the CBSE 2026–27 syllabus, with the free notes and chapter quiz for each. Revise the chapter, then come back to the mock papers above.</p>'
         f'<table>{"".join(rows)}</table><p class="more" style="margin-top:14px">{" ".join(more)}</p></section>{B}')
    return h, n


def plain(page):
    title, cls, links = PLAIN[page]
    ls = [f'<a href="{u}">{t}</a>' for t, u in links if live(u)]
    if not ls:
        return None, 0
    return (f'{A}{CSS}<section class="smap" aria-label="Study links"><h2>Study Class {cls} {H.escape(title)}</h2>'
            f'<p>Free notes, quizzes and virtual labs for this subject, to use alongside the mock papers above.</p>'
            f'<p class="more">{" ".join(ls)}</p></section>{B}'), len(ls)


def main():
    write = len(sys.argv) > 1 and sys.argv[1] == "deploy"
    jobs = [(p, k) for k, (p, _) in PAGES.items()] + list(EXTRA.items())
    total = 0
    for page, key in jobs + [(p, None) for p in PLAIN]:
        f = ROOT / page
        if not f.exists():
            print("missing", page); continue
        h, n = block(key, page) if key else plain(page)
        if not h:
            print(f"  –  {page}: nothing live to link yet"); continue
        total += n
        print(f"  {n:3d} links  {page}")
        if write:
            s = f.read_text(encoding="utf-8")
            s = re.sub(re.escape(A) + ".*?" + re.escape(B), "", s, flags=re.S)
            i = s.rfind("<footer")
            if i < 0:
                i = s.rfind("</body>")
            f.write_text(s[:i] + h + "\n" + s[i:], encoding="utf-8")
    print(f"study maps: {total} links" + ("" if write else "  (check only)"))


if __name__ == "__main__":
    main()
