#!/usr/bin/env python3
"""Build whitepaper.md into a styled PDF.

Usage: python3 scripts/build_whitepaper.py <output.pdf>

Needs pandoc on PATH and the weasyprint Python package.
"""
import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "whitepaper.md"
TEMPLATE = ROOT / "pdf" / "template.html"
CSS = ROOT / "pdf" / "whitepaper.css"


def split_header(md: str):
    """Take title, subtitle and version from the top of the markdown, drop that block."""
    head, sep, rest = md.partition("\n---\n")
    if not sep:
        sys.exit("whitepaper.md: expected a '---' line after the title block")
    title = re.search(r"^# (.+)$", head, re.M)
    subtitle = re.search(r"^## (.+)$", head, re.M)
    version = re.search(r"\*\*(Version [^*]+)\*\*", head)
    return (
        title.group(1).strip() if title else "SwissVote Whitepaper",
        subtitle.group(1).strip() if subtitle else "",
        version.group(1).strip() if version else "",
        rest,
    )


def commit_id() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "local"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    title, subtitle, version, body_md = split_header(SRC.read_text(encoding="utf-8"))

    html = subprocess.run(
        [
            "pandoc",
            "--from=gfm",
            "--to=html5",
            f"--template={TEMPLATE}",
            f"--metadata=pagetitle:{title}",
            f"--metadata=title:{title}",
            f"--metadata=subtitle:{subtitle}",
            f"--metadata=version:{version}",
            f"--metadata=date:{datetime.date.today().isoformat()}",
            f"--metadata=commit:{commit_id()}",
        ],
        input=body_md,
        capture_output=True,
        text=True,
        check=True,
    ).stdout

    # Turn the list under "Table of Contents" into a contents page with page numbers.
    html = re.sub(
        r'(<h2 id="table-of-contents">Table of Contents</h2>\s*)<ol[^>]*>',
        r'\1<ol class="toc-list">',
        html,
        count=1,
    )

    from weasyprint import CSS as WCSS, HTML

    out.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=html, base_url=str(ROOT)).write_pdf(
        out, stylesheets=[WCSS(filename=str(CSS))]
    )
    print(f"wrote {out} ({out.stat().st_size // 1024} KiB)")


if __name__ == "__main__":
    main()
