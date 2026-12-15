"""Check RDR Markdown and regenerate the two bundled references with --sync."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/repository-documentation-readability"
REFS = SKILL / "references"
SOURCES = {
    "GUIDE.md": ("(examples/before-after.md)", "(before-after.md)"),
    "examples/before-after.md": ("(../GUIDE.md)", "(GUIDE.md)"),
}


def bundle(sync):
    for source, (original, local) in SOURCES.items():
        body = (ROOT / source).read_text(encoding="utf-8")
        target = REFS / Path(source).name
        expected = (f"<!-- Generated from {source} by scripts/validate.py --sync. -->\n\n"
                    + body.replace(original, local))
        if sync:
            REFS.mkdir(exist_ok=True)
            target.write_text(expected, encoding="utf-8")
        if not target.is_file() or target.read_text(encoding="utf-8") != expected:
            yield f"{target.relative_to(ROOT)} differs from {source}. Run with --sync."


def markdown(path):
    # RDR uses backtick fences, ATX headings and inline links.
    headings, links = set(), []
    fenced = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            if match := re.match(r"^#{1,6} +(.+)", line):
                slug = re.sub(r"[^\w -]", "", match[1].lower()).replace(" ", "-")
                headings.add(slug)
            for url in re.findall(r"\]\(([^)]+)\)", line):
                if not re.match(r"[a-zA-Z]+:", url):
                    links.append((number, url))
    return headings, links, fenced


def validate():
    docs = {path: markdown(path) for folder in ("docs", "examples", "skills")
            for path in (ROOT / folder).rglob("*.md")}
    docs.update({path: markdown(path) for path in ROOT.glob("*.md")})
    for required in (ROOT / "README.md", SKILL / "SKILL.md"):
        if required not in docs:
            yield f"Missing {required.relative_to(ROOT)}"
    for path, (_, links, fenced) in docs.items():
        if fenced:
            yield f"{path.relative_to(ROOT)} has an unclosed code fence"
        for number, url in links:
            name, _, anchor = url.partition("#")
            target = (path.parent / name).resolve() if name else path
            if path.is_relative_to(SKILL) and not target.is_relative_to(SKILL):
                error = "link escapes installed skill"
            elif not target.is_relative_to(ROOT) or not target.exists():
                error = "missing local target"
            elif anchor and (target not in docs or anchor not in docs[target][0]):
                error = "missing heading"
            else:
                continue
            yield f"{path.relative_to(ROOT)}:{number} {error} ({url})"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="overwrite bundled copies")
    args = parser.parse_args()
    failures = [*bundle(args.sync), *validate()]
    if failures:
        raise SystemExit("\n".join(failures))
    print("RDR OK: bundled copies, local Markdown links, headings and fences.")
