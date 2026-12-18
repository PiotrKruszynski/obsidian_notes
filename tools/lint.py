#!/usr/bin/env python3
"""Mechaniczny lint vaultu. Tylko raport, niczego nie zmienia.

Sprawdza: martwe linki, sieroty, notatki seed, braki we frontmatter,
duplikaty nazw, fiszki bez separatora lub bez linku do notatki.
Uruchom: python3 tools/lint.py
"""
import os
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from build_index import VAULT, WIKI_DIRS, parse_fm, scalar, split_fm

SKIP_DIRS = {".git", ".venv", ".obsidian", "tools"}
CARDS_DIR = "3 - Fiszki"
LINK = re.compile(r"(!?)\[\[([^\]]+?)\]\]")
LIMIT = 40


def nfc(s):
    return unicodedata.normalize("NFC", s)


def show(title, items):
    print(f"\n## {title}: {len(items)}")
    for item in items[:LIMIT]:
        print(f"- {item}")
    if len(items) > LIMIT:
        print(f"- ... i {len(items) - LIMIT} więcej")


def main():
    files, md = set(), defaultdict(list)
    for dirpath, dirs, names in os.walk(VAULT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            rel = nfc(str((Path(dirpath) / name).relative_to(VAULT)))
            files.add(rel.lower())
            files.add(nfc(name).lower())
            if name.endswith(".md"):
                md[nfc(name[:-3]).lower()].append(rel)

    def resolves(target):
        t = nfc(target).strip().lower()
        return t in md or t in files or t + ".md" in files

    wiki = [r for rels in md.values() for r in rels if r.split("/")[0] in WIKI_DIRS]
    incoming, dead, no_fm, no_alias, seeds = Counter(), [], [], [], []
    types = {}
    for rel in sorted(wiki):
        text = (VAULT / rel).read_text(encoding="utf-8", errors="replace")
        fm, _ = split_fm(text)
        data = parse_fm(fm)
        name = rel.rsplit("/", 1)[-1][:-3]
        types[name.lower()] = scalar(data, "type")
        missing = [k for k in ("type", "domain", "status") if not scalar(data, k)]
        if missing:
            no_fm.append(f"{rel}: brak {', '.join(missing)}")
        if scalar(data, "type") in ("concept", "tool", "recipe") and not data.get("aliases"):
            no_alias.append(rel)
        if scalar(data, "status") == "seed":
            seeds.append(rel)
        prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        for embed, raw in LINK.findall(prose):
            target = re.split(r"\\?\||#", raw)[0].rstrip("\\").strip()
            if not target:
                continue
            if resolves(target) or resolves(target.rsplit("/", 1)[-1]):
                key = nfc(target.rsplit("/", 1)[-1]).lower()
                if key != name.lower():
                    incoming[key] += 1
            elif not embed or not re.search(r"\.\w{2,4}$", target):
                dead.append(f"{rel} -> [[{target}]]")
            else:
                dead.append(f"{rel} -> brak załącznika {target}")

    orphans = [r for r in sorted(wiki)
               if incoming[r.rsplit("/", 1)[-1][:-3].lower()] == 0 and types.get(r.rsplit("/", 1)[-1][:-3].lower()) != "map"]
    dups = [f"{k}: {', '.join(v)}" for k, v in sorted(md.items()) if len(v) > 1 and k != "readme"]
    bad_cards = []
    cards_root = VAULT / CARDS_DIR
    n_cards = 0
    if cards_root.is_dir():
        for dirpath, _, names in os.walk(cards_root):
            for name in names:
                if not name.endswith(".md"):
                    continue
                n_cards += 1
                path = Path(dirpath) / name
                _, body = split_fm(path.read_text(encoding="utf-8", errors="replace"))
                links = [re.split(r"\\?\||#", r)[0].strip() for _, r in LINK.findall("\n".join(body))]
                rel = nfc(str(path.relative_to(VAULT)))
                if not any(line.strip() == "---" for line in body):
                    bad_cards.append(f"{rel}: brak separatora ---")
                elif not any(resolves(l) for l in links):
                    bad_cards.append(f"{rel}: brak linku do istniejącej notatki")

    print(f"# Lint vaultu\n\nNotatek wiki: {len(wiki)}, fiszek: {n_cards}")
    show("Martwe linki", dead)
    show("Sieroty (bez linków przychodzących)", orphans)
    show("Notatki seed", seeds)
    show("Braki we frontmatter", no_fm)
    show("Concept/tool/recipe bez aliasów", no_alias)
    show("Duplikaty nazw plików", dups)
    show("Fiszki do poprawy", bad_cards)


if __name__ == "__main__":
    main()
