#!/usr/bin/env python3
"""Inventorie le dépôt sans modifier ses sources.

Le rapport JSON est envoyé sur stdout, ou vers un fichier explicitement demandé.
Aucune dépendance externe n'est nécessaire.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
EXCLUDED_DIRS = {
    ".git",
    ".local",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "dist",
    "build",
}
MAX_PATHS_IN_SUMMARY = 40


def scan_repository(root: Path) -> dict:
    """Construit un inventaire déterministe des fichiers suivables/présents."""
    extension_counts: Counter[str] = Counter()
    top_level_counts: Counter[str] = Counter()
    files: list[dict[str, int | str]] = []
    skipped_directories = 0

    for current, directories, filenames in __import__("os").walk(root):
        current_path = Path(current)
        directories[:] = sorted(
            name for name in directories if name not in EXCLUDED_DIRS
        )
        skipped_directories += 0

        for filename in sorted(filenames):
            path = current_path / filename
            try:
                if path.is_symlink() or not path.is_file():
                    continue
                relative = path.relative_to(root).as_posix()
                size = path.stat().st_size
            except OSError:
                continue

            suffix = path.suffix.lower() or "[sans extension]"
            extension_counts[suffix] += 1
            first_part = relative.split("/", 1)[0]
            top_level_counts[first_part] += 1
            files.append({"path": relative, "size_bytes": size})

    files.sort(key=lambda item: str(item["path"]))
    total_bytes = sum(int(item["size_bytes"]) for item in files)

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "root": str(root),
        "summary": {
            "file_count": len(files),
            "total_size_bytes": total_bytes,
            "extension_counts": dict(sorted(extension_counts.items())),
            "top_level_file_counts": dict(sorted(top_level_counts.items())),
            "paths_included_in_summary": min(len(files), MAX_PATHS_IN_SUMMARY),
        },
        "files": files,
        "limitations": [
            "Inventaire des fichiers présents, pas une preuve de suivi Git.",
            "Les répertoires exclus sont omis pour éviter les dépendances et sorties générées.",
            "Les liens symboliques ne sont pas suivis.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inventorie les fichiers du dépôt sans modifier les sources."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Racine du dépôt (défaut : racine détectée depuis le script).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Chemin JSON de sortie. Sans cette option, le rapport est affiché.",
    )
    args = parser.parse_args()

    root = args.root.expanduser().resolve()
    if not root.is_dir():
        print(f"ERREUR: racine introuvable: {root}", file=sys.stderr)
        return 2

    report = scan_repository(root)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"

    if args.output:
        output = args.output.expanduser().resolve()
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(rendered, encoding="utf-8")
        except OSError as error:
            print(f"ERREUR: impossible d'écrire {output}: {error}", file=sys.stderr)
            return 2
        print(
            f"Inventaire terminé : {report['summary']['file_count']} fichiers, "
            f"{report['summary']['total_size_bytes']} octets. Rapport : {output}"
        )
    else:
        print(rendered, end="")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
