"""Fail when publication candidates contain private files or obvious secrets."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ALLOWED_ROOT_FILES = {".gitignore", "README.md", "mkdocs.yml", "requirements.txt"}
ALLOWED_DIRS = {".github", "docs", "samples", "scripts"}
FORBIDDEN_NAMES = {"WIKI_SPEC.md", "review_report.md"}
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".py", ".cpp", ".h", ".txt", ".json", ".cmake"}
SECRET_PATTERNS = {
    "private key": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "GitHub token": re.compile(r"gh[opsu]_[A-Za-z0-9]{20,}"),
    "generic API secret": re.compile(r"(?i)(?:api[_-]?key|secret[_-]?key|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
    "email address": re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
    "Windows absolute path": re.compile(r"(?i)\b[A-Z]:\\(?:Users|ClaudeCode)\\"),
}


def publication_files() -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, text=True, capture_output=True, check=False
    )
    if result.returncode == 0:
        return [ROOT / line for line in result.stdout.splitlines() if line]

    files: list[Path] = []
    for name in ALLOWED_ROOT_FILES:
        path = ROOT / name
        if path.is_file():
            files.append(path)
    for directory in ALLOWED_DIRS:
        base = ROOT / directory
        if base.exists():
            files.extend(
                path
                for path in base.rglob("*")
                if path.is_file() and path.name not in FORBIDDEN_NAMES
            )
    return files


def main() -> None:
    errors: list[str] = []
    for path in publication_files():
        relative = path.relative_to(ROOT)
        if any(part in FORBIDDEN_NAMES for part in relative.parts):
            errors.append(f"forbidden file: {relative}")
            continue
        if len(relative.parts) == 1 and relative.name not in ALLOWED_ROOT_FILES:
            errors.append(f"root file is not allowlisted: {relative}")
        elif len(relative.parts) > 1 and relative.parts[0] not in ALLOWED_DIRS:
            errors.append(f"directory is not allowlisted: {relative}")
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {"CNAME", ".gitignore", "CMakeLists.txt"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"not UTF-8 text: {relative}")
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(content):
                errors.append(f"{label}: {relative}")

    if errors:
        print("Publication safety check failed:", file=sys.stderr)
        print("\n".join(f"- {error}" for error in errors), file=sys.stderr)
        raise SystemExit(1)
    print("Publication safety check passed.")


if __name__ == "__main__":
    main()
