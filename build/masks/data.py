"""Data files for the masks hub, read back from the pages transcribe.py wrote.

Every record carries the page and heading anchor it was read from, so a search
result lands on its own text.
"""

import json
import re
from pathlib import Path

PLAYBOOKS = ["the-beacon", "the-bull", "the-delinquent", "the-doomed", "the-janus", "the-legacy",
             "the-nova", "the-outsider", "the-protege", "the-transformed"]


def slugify(text):
    """The build's heading id rule (js/build.mjs slugify); JavaScript's \\w is ASCII only."""
    text = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.ASCII)
    return re.sub(r"-+", "-", re.sub(r"\s+", "-", text)).strip("-")


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("**", "").replace("*", "").strip()


def sections(path):
    """[level, heading, anchor, body lines] for every heading, anchors deduplicated as the build does."""
    lines = path.read_text().split("---\n", 2)[2].splitlines()
    seen, out = {}, []
    for line in lines:
        m = re.match(r"^(#{2,6}) (.+)$", line)
        if m:
            base = slugify(m.group(2))
            seen[base] = seen.get(base, 0) + 1
            anchor = base if seen[base] == 1 else f"{base}-{seen[base]}"
            out.append([len(m.group(1)), m.group(2), anchor, []])
        elif out:
            out[-1][3].append(line)
    return out


def move_text(body):
    """A move as printed: its first paragraph and the list that follows it."""
    out, started = [], False
    for line in body:
        if not line.strip():
            if started and out and not out[-1].startswith("- ") and not any(
                    l.startswith("- ") for l in body[body.index(line) + 1:body.index(line) + 2]):
                break
            continue
        if line.startswith("#"):
            break
        if started and not line.startswith(("- ", "    ")) and out[-1].startswith(("- ", "    ")):
            out.append(line)
            break
        out.append(line)
        started = True
    return "\n".join(plain(l) for l in out)


def basic_moves(hub, rel, kind):
    path = hub / "content" / f"{rel}.md"
    moves = []
    for level, heading, anchor, body in sections(path):
        if level == 3 and body and any(l.startswith("When ") for l in body[:3]):
            moves.append({"name": heading, "kind": kind, "from": f"{kind.title()} move", "text": move_text(body),
                          "page": rel, "anchor": anchor})
    return moves


def playbook(hub, slug):
    path = hub / "content" / "playbooks" / f"{slug}.md"
    secs = sections(path)
    name = next(h for lv, h, a, b in secs if lv == 2 and h != "The Playbook")
    record = {"name": name, "page": f"playbooks/{slug}", "anchor": slugify(name),
              "labels": {}, "moves": []}
    for level, heading, anchor, body in secs:
        if heading == "Labels":
            for line in body:
                m = re.match(r"^\| (Danger|Freak|Savior|Superior|Mundane) \| ([-+]?\d) \|$", line)
                if m:
                    record["labels"][m.group(1)] = int(m.group(2))
        # the Doomed's moves are its doomsigns; the Nova's are the flares under Burn
        if (heading.endswith(" Moves") and heading not in ("Team Moves", "Other Moves")) \
                or heading in ("Doomsigns", "Burn"):
            record["moves_anchor"] = anchor
            for line in body:
                m = re.match(r"^- \*\*(.+?):\*\* (.*)$", line)
                if m:
                    record["moves"].append({"name": m.group(1).rstrip("."), "text": plain(m.group(2))})
    return record


def roster(hub):
    out = {}
    for level, heading, anchor, body in sections(hub / "content" / "playbooks" / "the-roster.md"):
        if level == 3:
            text = [plain(l) for l in body if l.strip()]
            labels = re.match(r"Important Labels?: (.*?)\. The playbook", text[1]).group(1)
            out[heading] = {"summary": text[0], "important_labels": [x.strip() for x in labels.split(",")]}
    return out


def conditions(hub):
    path = hub / "content" / "playbooks" / "the-beacon.md"
    body = next(b for lv, h, a, b in sections(path) if h == "Conditions")
    out = []
    for line in body:
        m = re.match(r"^- (\w+) \((-2 to .*)\)$", line)
        if m:
            out.append({"name": m.group(1), "penalty": m.group(2),
                        "page": "rules/conditions", "anchor": "conditions"})
    return out


def build(hub):
    data = hub / "data"
    data.mkdir(exist_ok=True)
    summaries = roster(hub)
    playbooks = []
    for slug in PLAYBOOKS:
        p = playbook(hub, slug)
        p.update(summaries[p["name"]])
        playbooks.append(p)
    moves = basic_moves(hub, "rules/basic-moves", "basic") + basic_moves(hub, "rules/adult-moves", "adult")
    for p in playbooks:
        for m in p["moves"]:
            moves.append({"name": m["name"], "kind": "playbook", "from": p["name"], "text": m["text"],
                          "page": p["page"], "anchor": p["moves_anchor"]})
    conds = conditions(hub)
    files = {"playbooks.json": {"playbooks": playbooks}, "moves.json": {"moves": moves},
             "conditions.json": {"conditions": conds}}
    for name, payload in files.items():
        (data / name).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    return {"playbooks": len(playbooks), "moves": len(moves), "conditions": len(conds)}
