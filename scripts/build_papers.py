#!/usr/bin/env python3
"""Build one or all manuscripts, including their source-declared dependencies."""
from pathlib import Path
import argparse
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers"
ORDER = ("nc-del-pezzo", "kuznetsov-components", "surface-gluing", "poisson-shadows")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("papers", nargs="*", help="Manuscript names or TeX paths; default: all four")
    args = parser.parse_args()
    wanted = [Path(p).stem for p in args.papers] or list(ORDER)
    if any(p not in ORDER for p in wanted):
        parser.error("Choose a main manuscript: " + ", ".join(ORDER))
    done, visiting = set(), set()

    def build(name):
        if name in done:
            return
        if name in visiting:
            raise RuntimeError("Cyclic manuscript dependency at " + name)
        visiting.add(name)
        source = PAPERS / (name + ".tex")
        for dep in re.findall(r"\\externaldocument(?:\[[^\]]*\])?\{\.\./build/([^}]+)\}", source.read_text()):
            if dep not in ORDER:
                raise RuntimeError("Unknown manuscript dependency: " + dep)
            build(dep)
        print("Building " + name, flush=True)
        subprocess.run(
            ["latexmk", "-norc", "-r", str(ROOT / ".latexmkrc"), str(source)],
            cwd=ROOT, check=True,
        )
        visiting.remove(name)
        done.add(name)

    for name in wanted:
        build(name)


if __name__ == "__main__":
    main()
