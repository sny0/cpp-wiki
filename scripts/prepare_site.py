"""Create the MkDocs input tree from the explicit public allowlist."""

from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / ".build" / "site-src"
PRIVATE_DOCS = {"review_report.md"}


def ignore_private_docs(_directory: str, names: list[str]) -> set[str]:
    return PRIVATE_DOCS.intersection(names)


def main() -> None:
    if DEST.exists():
        shutil.rmtree(DEST)
    shutil.copytree(ROOT / "docs", DEST, ignore=ignore_private_docs)
    shutil.copytree(ROOT / "samples", DEST / "samples")

    # In the repository, pages live under docs/<section> and samples live at
    # repository root, so links use ../../samples. In the assembled MkDocs
    # tree, samples is inside the documentation root and is one level up from
    # each section. Rewrite only the disposable build copy.
    for page in DEST.rglob("*.md"):
        content = page.read_text(encoding="utf-8")
        rewritten = content.replace("../../samples", "../samples")
        if rewritten != content:
            page.write_text(rewritten, encoding="utf-8")

    leaked = [name for name in PRIVATE_DOCS if (DEST / name).exists()]
    if leaked:
        raise SystemExit(f"Private files copied into site source: {leaked}")


if __name__ == "__main__":
    main()
