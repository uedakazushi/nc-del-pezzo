#!/usr/bin/env python3
"""Check manuscript ownership, TeX labels/citations, and local Markdown links."""
from pathlib import Path
from collections import Counter, defaultdict
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers"
DOCS = {"I": "nc-del-pezzo", "II": "kuznetsov-components", "III": "surface-gluing", "IV": "poisson-shadows"}
KEYS = {"I": "NCDPModuli", "II": "NCDPKuznetsov", "III": "NCDPGluing", "IV": "NCDPShadows"}


def main():
    errors, owned, texts, labels = [], defaultdict(list), {}, {}
    bib = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)", (ROOT / "references.bib").read_text()))

    def read_tree(path, part, stack):
        if path in stack:
            errors.append("Cyclic input: " + str(path))
            return ""
        if not path.is_file():
            errors.append("Missing input: " + str(path))
            return ""
        content = path.read_text()
        if path.parent == PAPERS / "sections":
            owned[path].append(part)
            expected = "% !TeX root = ../" + DOCS[part] + ".tex"
            if expected not in content.splitlines()[:4]:
                errors.append("Wrong editor root: " + str(path.relative_to(ROOT)))
        # Shared preamble declares formatting only, not theorem ownership.
        if path.parent.name == "shared":
            return ""
        result = [content]
        for inc in re.findall(r"\\input\{([^}]+)\}", content):
            child = PAPERS / inc
            if child.suffix != ".tex":
                child = child.with_suffix(".tex")
            result.append(read_tree(child, part, stack + [path]))
        return "\n".join(result)

    for part, name in DOCS.items():
        text = read_tree(PAPERS / (name + ".tex"), part, [])
        texts[part] = text
        labs = re.findall(r"\\label\{([^}]+)\}", text)
        for lab, count in Counter(labs).items():
            if count != 1 or lab in labels:
                errors.append("Duplicate label: " + lab)
            labels[lab] = part
    for path in (PAPERS / "sections").glob("*.tex"):
        if len(owned[path]) != 1:
            errors.append("Section must belong to exactly one paper: " + str(path.relative_to(ROOT)))
    cross = Counter()
    for part, text in texts.items():
        for label in re.findall(r"\\(?:ref\*?|eqref|pageref)\{([^}]+)\}", text):
            if labels.get(label) != part:
                errors.append("Unresolved local label in " + part + ": " + label)
        for key, prefixed in re.findall(r"\\paper(?:eq)?ref\{([^}]+)\}\{([^}]+)\}", text):
            prefix, sep, label = prefixed.partition("-")
            if not sep or prefix not in DOCS or labels.get(label) != prefix or KEYS.get(prefix) != key:
                errors.append("Bad external reference: " + prefixed)
            elif list(DOCS).index(prefix) >= list(DOCS).index(part):
                errors.append("Reverse proof reference: " + prefixed)
            else:
                cross[part + "->" + prefix] += 1
        for cite in re.findall(r"\\cite\w*\*?(?:\[[^\]]*\])?\{([^}]+)\}", text):
            for key in cite.split(","):
                if key.strip() not in bib:
                    errors.append("Missing citation in " + part + ": " + key)
    links = 0
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or "build" in path.parts:
            continue
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            target = target.split("#", 1)[0].split(" ", 1)[0]
            if not target or re.match(r"[a-z]+:", target):
                continue
            links += 1
            if not (path.parent / unquote(target)).exists():
                errors.append("Broken link in " + str(path.relative_to(ROOT)) + ": " + target)
    print("Papers:", len(DOCS), "sections:", len(owned), "labels:", len(labels), "local Markdown links:", links)
    print("External reference occurrences:", dict(sorted(cross.items())))
    for error in errors:
        print("ERROR:", error)
    if errors:
        return 1
    print("All manuscript ownership, label, citation and local-link checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
