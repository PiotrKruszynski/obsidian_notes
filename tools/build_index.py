#!/usr/bin/env python3
"""Buduje index.md z frontmatter notatek wiki.

Uruchom: python3 tools/build_index.py
index.md jest plikiem generowanym, nie edytuj go ręcznie.
"""
import json
import os
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
WIKI_DIRS = ["5 - Notes", "6 - Recepty"]
RAW_DIRS = ["2 - Source Materials/PW Big Data", "1 - Raw Notes"]
TYPE_ORDER = ["map", "concept", "tool", "recipe", "source", "project"]
MAX_ALIASES = 4
MAX_SUMMARY = 120


def nfc(s):
    return unicodedata.normalize("NFC", s)


def split_fm(text):
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[1:i], lines[i + 1:]
    return [], lines


def parse_fm(fm):
    data, key = {}, None
    for line in fm:
        m = re.match(r"^([^\s:#][^:]*):\s*(.*)$", line)
        if m:
            key, val = nfc(m.group(1).strip()), m.group(2).strip()
            if val.startswith("["):
                try:
                    data[key] = json.loads(val)
                except ValueError:
                    data[key] = [x.strip().strip("\"'") for x in val.strip("[]").split(",") if x.strip()]
            elif val == "":
                data[key] = []
            else:
                data[key] = val.split(" #")[0].strip().strip("\"'")
        elif key and isinstance(data.get(key), list) and re.match(r"^\s*-\s+", line):
            data[key].append(re.sub(r"^\s*-\s+", "", line).strip().strip("\"'"))
    return data


def scalar(data, key):
    val = data.get(key, "")
    return val if isinstance(val, str) else ""


def clean(s):
    s = re.sub(r"!\[\[[^\]]*\]\]", "", s)
    s = re.sub(r"\[\[[^\]|]*\\?\|([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>|[*`]", "", s)
    s = re.sub(r"^[>\-\s]+", "", s)
    return " ".join(s.split())


def summary(body):
    """Pierwsza linia callouta z góry notatki, a gdy go nie ma, pierwsza linia zwykłego tekstu."""
    in_code = in_callout = False
    first_plain, seen = "", 0
    for line in body:
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            in_callout = in_callout and bool(s)
            continue
        seen += 1
        if re.match(r"^>\s*\[!", s):
            in_callout = True
            continue
        if in_callout and s.startswith(">"):
            text = clean(s)
            if text:
                return text
            continue
        in_callout = False
        if s.startswith(("#", "|", "![[", "<!--", "---")):
            continue
        if not first_plain:
            first_plain = clean(s)
        if seen > 12 and first_plain:
            break
    return first_plain


def collect():
    notes = []
    for top in WIKI_DIRS:
        for dirpath, _, files in os.walk(VAULT / top):
            for name in files:
                if not name.endswith(".md"):
                    continue
                path = Path(dirpath) / name
                fm, body = split_fm(path.read_text(encoding="utf-8", errors="replace"))
                data = parse_fm(fm)
                rel = nfc(str(path.relative_to(VAULT)))
                parts = rel.split("/")
                domain = scalar(data, "domain") or (parts[1].lower() if len(parts) > 2 else "root")
                text = summary(body)
                if len(text) > MAX_SUMMARY:
                    text = text[:MAX_SUMMARY].rsplit(" ", 1)[0] + "..."
                notes.append({
                    "name": nfc(name[:-3]), "rel": rel[:-3], "domain": domain,
                    "type": scalar(data, "type") or "?", "status": scalar(data, "status"),
                    "aliases": [a for a in data.get("aliases", []) if isinstance(a, str)] if isinstance(data.get("aliases"), list) else [],
                    "tags": data.get("tags", []) if isinstance(data.get("tags"), list) else [],
                    "raw": data.get("raw", "") if isinstance(data.get("raw"), (str, list)) else "", "summary": text,
                })
    return notes


def pending_sources(notes):
    done = set()
    for n in notes:
        if n["type"] == "source" and n["raw"]:
            for raw in ([n["raw"]] if isinstance(n["raw"], str) else n["raw"]):
                done.add(nfc(re.sub(r"[\[\]]", "", str(raw))).lower())
    out = []
    for raw_dir in RAW_DIRS:
        folder = VAULT / raw_dir
        if not folder.is_dir():
            continue
        for name in sorted(os.listdir(folder)):
            base = nfc(name[:-3])
            if name.endswith(".md") and name != "README.md" and base.lower() not in done:
                out.append((base, raw_dir))
    return out


def main():
    notes = collect()
    dup = {k for k, v in Counter(n["name"].lower() for n in notes).items() if v > 1}
    by_domain = defaultdict(list)
    for n in notes:
        by_domain[n["domain"]].append(n)
    domains = sorted(by_domain, key=lambda d: (d != "root", d))
    out = [
        "# Index", "",
        f"Plik generowany przez `tools/build_index.py` ({date.today().isoformat()}). Nie edytuj ręcznie.",
        f"Notatek: {len(notes)}. Linia: nazwa (aliasy) - typ - opis. Dopisek `seed` oznacza notatkę do uzupełnienia.", "",
        "Działy: " + " · ".join(f"[[#{d}]]" for d in domains), "",
    ]
    for d in domains:
        items = sorted(by_domain[d], key=lambda n: (TYPE_ORDER.index(n["type"]) if n["type"] in TYPE_ORDER else 99, n["name"].casefold()))
        out += [f"## {d}", ""]
        for n in items:
            link = f"[[{n['rel']}|{n['name']}]]" if n["name"].lower() in dup else f"[[{n['name']}]]"
            aliases = f" ({', '.join(n['aliases'][:MAX_ALIASES])})" if n["aliases"] else ""
            ctx = [t for t in n["tags"] if isinstance(t, str) and t.lower() not in (d, "moc")]
            line = f"- {link}{aliases} - {n['type']} - {n['summary'] or 'brak opisu'}"
            if n["status"] == "seed":
                line += " · seed"
            if ctx and d == "data-engineering":
                line += " · " + ", ".join(ctx)
            out.append(line)
        out.append("")
    pending = pending_sources(notes)
    out += ["## Czeka na ingest", ""]
    out += [f"- [[{base}]] (`{folder}`)" for base, folder in pending] or ["- nic"]
    (VAULT / "index.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"index.md: {len(notes)} notatek, {len(domains)} działów, {len(pending)} źródeł czeka na ingest")


if __name__ == "__main__":
    main()
