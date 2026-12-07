#!/usr/bin/env python3
"""Validation locale des liens Markdown internes, sans accès réseau."""
from __future__ import annotations
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXCLUDED_DIRS = {".git", ".local", ".venv", "venv", "__pycache__", "node_modules"}
LINK_RE = re.compile(r'!?\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))[^)]*\)')
HEADING_RE = re.compile(r'^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$')
HTML_ID_RE = re.compile(r'\b(?:id|name)=["\']([^"\']+)["\']', re.IGNORECASE)
SCHEME_RE = re.compile(r'^[a-zA-Z][a-zA-Z0-9+.-]*:')

def visible_lines(lines: list[str]) -> list[str]:
    output, fence, size = [], None, 0
    tick = chr(96)
    for line in lines:
        stripped = line.lstrip()
        marker = stripped[:1]
        run = len(stripped) - len(stripped.lstrip(marker)) if marker in (tick, "~") else 0
        if marker in (tick, "~") and run >= 3:
            if fence is None:
                fence, size = marker, run
            elif marker == fence and run >= size:
                fence, size = None, 0
            output.append("")
        elif fence:
            output.append("")
        else:
            output.append(re.sub(tick + r"+[^" + tick + r"]*" + tick + r"+", "", line))
    return output

def slugify(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value).strip().lower()
    value = re.sub(r"[^\w\- ]", "", value, flags=re.UNICODE)
    return re.sub(r"\s+", "-", value).strip("-")

def anchors_for(path: Path) -> set[str]:
    anchors, counts = set(), {}
    try:
        lines = visible_lines(path.read_text(encoding="utf-8").splitlines())
    except (OSError, UnicodeError):
        return anchors
    for line in lines:
        anchors.update(HTML_ID_RE.findall(line))
        match = HEADING_RE.match(line)
        if match:
            slug = slugify(match.group(1))
            index = counts.get(slug, 0)
            counts[slug] = index + 1
            anchors.add(slug if index == 0 else f"{slug}-{index}")
    return anchors

def validate_markdown(root: Path, target: Path | None = None) -> dict:
    root = root.resolve()
    scope = (target or root).resolve()
    if not scope.exists():
        raise FileNotFoundError(f"Chemin introuvable : {scope}")
    try:
        scope.relative_to(root)
    except ValueError as error:
        raise ValueError("Le périmètre doit rester dans la racine du dépôt") from error
    files = [scope] if scope.is_file() else sorted(
        p for p in scope.rglob("*.md")
        if not any(part in EXCLUDED_DIRS for part in p.relative_to(root).parts)
    )
    issues, checked = [], 0
    for source in files:
        if source.suffix.lower() != ".md":
            continue
        try:
            lines = visible_lines(source.read_text(encoding="utf-8").splitlines())
        except (OSError, UnicodeError) as error:
            issues.append({"severity": "error", "code": "read-error",
                           "path": source.relative_to(root).as_posix(), "line": 1,
                           "message": str(error)})
            continue
        for line_no, line in enumerate(lines, 1):
            for match in LINK_RE.finditer(line):
                destination = (match.group(1) or match.group(2) or "").strip().strip('"')
                if not destination or destination.startswith("//") or SCHEME_RE.match(destination):
                    continue
                checked += 1
                parts = urlsplit(destination)
                target_path, fragment = unquote(parts.path), unquote(parts.fragment)
                candidate = (source.parent / target_path).resolve() if target_path else source.resolve()
                try:
                    candidate.relative_to(root)
                except ValueError:
                    issues.append({"severity": "error", "code": "outside-repository",
                                   "path": source.relative_to(root).as_posix(),
                                   "line": line_no, "target": destination,
                                   "message": "Le lien sort de la racine du dépôt"})
                    continue
                if candidate.is_dir():
                    candidate = next((p for p in (candidate / "README.md", candidate / "index.md") if p.is_file()), candidate)
                if not candidate.exists():
                    issues.append({"severity": "error", "code": "missing-target",
                                   "path": source.relative_to(root).as_posix(),
                                   "line": line_no, "target": destination,
                                   "message": "Cible locale introuvable"})
                    continue
                if fragment and candidate.suffix.lower() == ".md" and fragment not in anchors_for(candidate):
                    issues.append({"severity": "error", "code": "missing-anchor",
                                   "path": source.relative_to(root).as_posix(),
                                   "line": line_no, "target": destination,
                                   "message": f"Ancre #{fragment} introuvable"})
    return {
        "summary": {"files_scanned": len(files), "links_checked": checked,
                    "error_count": len(issues), "warning_count": 0},
        "issues": issues,
        "limitations": [
            "Les liens externes ne sont pas interrogés.",
            "La syntaxe Markdown complexe peut nécessiter une validation complémentaire.",
            "Les ancres sont calculées selon une approximation des règles GitHub.",
        ],
    }
