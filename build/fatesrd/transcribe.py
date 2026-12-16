"""Transcribe Evil Hat's official Fate SRDs into rules hubs.

Source: the "official CC-BY SRDs" ZIP linked from Evil Hat's licensing page
(https://fate-srd.com/official-licensing-fate, which says to work from these
files rather than the website text). Each SRD is released under Creative
Commons Attribution 3.0 Unported and opens with the attribution its users
must print; the hub quotes it.

    python3 build/fatesrd/transcribe.py <folder of the unzipped SRDs> <job> [<job> ...]

Every chapter (h1) becomes one page; the SRD's own opening section (title,
copyright, licence) is not a page, since the hub carries it. Only layout
changes: headings shift down one level under the page title.
"""

import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "build" / "psrd"))
sys.path.insert(0, str(ROOT / "build" / "srd"))
from html_to_md import html_to_md  # noqa: E402
from ingest import heading_anchors  # noqa: E402  (build/psrd/ingest.py: ids as js/build.mjs makes them)
from markup import drop_images, drop_trailing_breaks, drop_typed_list_numbers, mark_headings, tidy_markdown  # noqa: E402

SOURCE_URL = "https://fate-srd.com/downloads/CC-BY-SRDs.zip"

# hub slug -> the SRD file it is made from
JOBS = {
    "fate-condensed": {"file": "Fate-Condensed-SRD-CC-BY.html"},
    "fate-accelerated": {"file": "Fate-Accelerated-SRD-CC.html"},
}



def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


INLINE_TAG = r"(?:span|a|b|i|em|strong)"
WORD_BOUNDARY_SLIPS = [
    re.compile(rf"(?<=[A-Za-z])((?:</{INLINE_TAG}>)+)(?=[A-Za-z])"),            # "<i>twice</i>for"
    re.compile(rf"(?<=[A-Za-z])((?:<{INLINE_TAG}(?: [^>]*)?>)+)(?=[A-Za-z])"),  # "an<span>opponent"
]


def restore_word_spaces(source, label):
    """Put back the space the SRDs' export drops where an inline tag sits between two words.

    Every insertion is printed so it can be checked: in the files reviewed so
    far (Condensed, Accelerated) each one falls between two words, never
    inside one.
    """
    for pattern in WORD_BOUNDARY_SLIPS:
        for match in pattern.finditer(source):
            context = re.sub(r"<[^>]+>", "", source[max(0, match.start() - 80):match.end() + 40])
            print(f"  {label}: space restored in …{context[-50:]}…")
        source = pattern.sub(lambda m: m.group(1) + " " if m.group(1).startswith("</") else " " + m.group(1), source)
    return source


def chapters(source):
    """(title, html) for each h1 chapter, after the opening licence section."""
    parts = re.split(r"<h1[^>]*>(.*?)</h1>", source, flags=re.S)
    found = []
    for i in range(1, len(parts), 2):
        title = html.unescape(re.sub(r"<[^>]+>", "", parts[i])).replace("\u00a0", " ")
        title = re.sub(r"\s+", " ", title).strip()
        found.append((title, parts[i + 1]))
    return found[1:]   # the first is the SRD's title, copyright and licence


def attribution(source):
    """The attribution sentence the SRD requires, as printed in its opening section."""
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", source.split("<h1", 2)[1]))
    match = re.search(r"(This work is based on .*?\(http://creativecommons\.org/licenses/by/3\.0/\)\.)", text)
    if not match:
        raise ValueError("attribution sentence not found")
    return match.group(1).strip()


def to_markdown(fragment):
    return tidy_markdown(html_to_md(drop_images(mark_headings(drop_typed_list_numbers(drop_trailing_breaks(fragment)), levels="23456"))))


def page(slug, hub, title, fragment):
    front = f'---\ntitle: "{title}"\nslug: {slug}\nparent: {hub}\npublished: true\n---\n\n'
    return front + f"## {title}\n\n" + to_markdown(fragment) + "\n"


def transcribe(folder, hub):
    """Write the hub's pages; return {slug: markdown} and the source record."""
    path = folder / JOBS[hub]["file"]
    raw = path.read_bytes()
    source = restore_word_spaces(raw.decode("utf-8"), hub)
    out = ROOT / "games" / hub / "content" / "rules"
    out.mkdir(parents=True, exist_ok=True)
    pages = {}
    for title, fragment in chapters(source):
        slug = slugify(title)
        if slug in pages:
            raise ValueError(f"{hub}: two chapters slug to {slug}")
        pages[slug] = page(slug, hub, title, fragment)
        (out / f"{slug}.md").write_text(pages[slug], encoding="utf-8")
        print(f"  {hub} page {slug:40} {len(pages[slug]):>7,} chars")
    record = {"file": JOBS[hub]["file"], "from": SOURCE_URL, "sha256": hashlib.sha256(raw).hexdigest(),
              "attribution": attribution(source)}
    return pages, record


# --- Data files for tools ----------------------------------------------------
# Read back out of the transcribed pages, so a data file can never say
# something its page does not.

def section(markdown, heading):
    """The text under a heading, up to the next heading of the same or a higher level."""
    match = re.search(rf"(?m)^(#+) {re.escape(heading)}\s*$", markdown)
    if not match:
        raise ValueError(f"heading not found: {heading}")
    rest = markdown[match.end():]
    end = re.search(rf"(?m)^#{{1,{len(match.group(1))}}} ", rest)
    return rest[:end.start()] if end else rest


def link(pages, slug, heading):
    return {"page": slug, "anchor": heading_anchors(pages[slug])[heading][0]}


def ladder(pages, slug, heading):
    """The adjective ladder table under a heading (or in a page) as [{rating, adjective}]."""
    text = section(pages[slug], heading) if heading else pages[slug]
    rows = re.findall(r"(?m)^\| *([+\-−]?\d+) *\| *([A-Za-z]+) *\|", text)
    if len(rows) < 9:
        raise ValueError(f"{slug}: ladder not found")
    return [{"rating": int(r.replace("−", "-")), "adjective": a} for r, a in rows]


def condensed_skills(pages):
    md = pages["getting-started"]
    names = re.findall(r"(?m)^- \*\*(\w+)\*\*$", section(md, "Skill List"))
    rows = []
    for name in names:
        match = re.search(rf"(?m)^\*\*{name}:\*\* (.+)$", md)
        rows.append({"name": name, "description": match.group(1).strip(), **link(pages, "getting-started", "Skill List")})
    if len(rows) != 19:
        raise ValueError(f"expected 19 skills, read {len(rows)}")
    return rows


def accelerated_approaches(pages):
    slug = "how-to-do-stuff-outcomes-actions-and-approaches"
    items = re.findall(r"(?m)^- (Careful|Clever|Flashy|Forceful|Quick|Sneaky): (.+)$", section(pages[slug], "Choose Your Approach"))
    if len(items) != 6:
        raise ValueError(f"expected 6 approaches, read {len(items)}")
    return [{"name": n, "description": d.strip(), **link(pages, slug, "Choose Your Approach")} for n, d in items]


def accelerated_characters(pages):
    """The four example characters: aspects, approach ratings, stunts, stress and refresh."""
    slug = "example-characters"
    md = pages[slug]
    rows = []
    for title in re.findall(r"(?m)^### (.+)$", md):
        text = section(md, title)
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        def field(label):
            match = re.search(rf"(?m)^{label}:\s*(?:\n\n)?(.+)$", text)
            return match.group(1).strip() if match else None
        approaches = {a: int(v) for a, v in re.findall(r"(?m)^(Careful|Clever|Flashy|Forceful|Quick|Sneaky): \w+ \(\+(\d)\)$", text)}
        stunts_block = text.split("STUNTS", 1)[1].split("STRESS", 1)[0]
        stunts = [s.strip() for s in stunts_block.split("\n\n") if s.strip()]
        rows.append({
            "name": title, "description": paragraphs[0],
            "high_concept": field("High Concept"), "trouble": field("Trouble"),
            "other_aspects": [a.strip() for a in (field("Other Aspects") or "").split(";") if a.strip()],
            "approaches": approaches, "stunts": stunts,
            "stress_boxes": text.split("STRESS", 1)[1].split("\n", 1)[0].count("O"),
            "refresh": int(re.search(r"REFRESH: (\d+)", text).group(1)),
            **link(pages, slug, title),
        })
        if len(approaches) != 6 or not rows[-1]["high_concept"]:
            raise ValueError(f"{title}: character not read in full")
    return rows


DATA = {
    "fate-condensed": lambda pages: {
        "skills.json": ("skills", condensed_skills(pages)),
        "ladder.json": ("ladder", ladder(pages, "getting-started", "The Adjective Ladder")),
    },
    "fate-accelerated": lambda pages: {
        "approaches.json": ("approaches", accelerated_approaches(pages)),
        "ladder.json": ("ladder", ladder(pages, "who-do-you-want-to-be", "Approaches")),
        "example-characters.json": ("characters", accelerated_characters(pages)),
    },
}


def unescape(value):
    """Markdown escapes ("\\*Yawn\\*") are page syntax, not data."""
    if isinstance(value, str):
        return value.replace("\\*", "*")
    if isinstance(value, list):
        return [unescape(v) for v in value]
    if isinstance(value, dict):
        return {k: unescape(v) for k, v in value.items()}
    return value


def write_data(hub, pages, record):
    out = ROOT / "games" / hub / "data"
    out.mkdir(exist_ok=True)
    for name, (key, rows) in DATA[hub](pages).items():
        doc = {"licence": "CC BY 3.0", "attribution": record["attribution"], key: unescape(rows)}
        (out / name).write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  {hub} data {name:25} {len(rows)} records")


def main():
    folder = Path(sys.argv[1])
    sources_path = ROOT / "build" / "fatesrd" / "sources.json"
    sources = json.loads(sources_path.read_text()) if sources_path.exists() else {}
    for hub in sys.argv[2:]:
        pages, record = transcribe(folder, hub)
        write_data(hub, pages, record)
        sources[hub] = record
    sources_path.write_text(json.dumps(sources, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
