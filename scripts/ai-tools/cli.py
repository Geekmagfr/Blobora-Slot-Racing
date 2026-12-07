#!/usr/bin/env python3
"""Point d'entrée commun des outils locaux Blobora Slot Racing."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = Path(__file__).resolve().parent
TOOL_VERSION = "1.1.0"
sys.path.insert(0, str(TOOLS_DIR))
from inventory.scan_repository import scan_repository
from validation.validate_docs import validate_markdown
try:
    from catalog.audit_catalog import audit_catalog
except ImportError:
    audit_catalog = None


def git_commit(root: Path) -> str | None:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, check=True,
        )
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def render_markdown(report: dict) -> str:
    lines = [
        f"# Rapport {report['tool']}", "",
        f"- **Statut :** {report['status']}",
        f"- **Généré :** {report['generated_at']}",
        f"- **Commit :** {report['git_commit'] or 'indisponible'}", "",
        "## Résumé", "",
    ]
    for key, value in report["summary"].items():
        lines.append(f"- **{key} :** {value}")
    lines.extend(["", "## Anomalies", ""])
    issues = report.get("issues", [])
    if not issues:
        lines.append("Aucune anomalie détectée.")
    else:
        for issue in issues:
            location = f"{issue.get('path', '?')}:{issue.get('line', issue.get('node', '$'))}"
            extra = f" ({issue['target']})" if issue.get("target") else ""
            lines.append(f"- **{issue['severity']}** {location} — {issue['message']}{extra}")
    if report.get("limitations"):
        lines.extend(["", "## Limites", ""])
        lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Outils locaux reproductibles Blobora Slot Racing.")
    parser.add_argument("--root", type=Path, default=ROOT, help="Racine du dépôt.")
    parser.add_argument("--format", choices=("summary", "json", "markdown"), default="summary")
    parser.add_argument("--output", type=Path, help="Rapport sous <racine>/.local/ (extension .md pour Markdown, sinon JSON).")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inventory", help="Inventaire des fichiers.")
    docs = sub.add_parser("validate-docs", help="Validation des liens Markdown internes.")
    docs.add_argument("--path", type=Path, default=Path("."), help="Fichier ou dossier Markdown.")
    catalog = sub.add_parser("catalog-audit", help="Audit local, en lecture seule, du catalogue YAML.")
    catalog.add_argument("--path", type=Path, default=Path("shared/track-catalog"), help="Catalogue ou sous-répertoire YAML.")
    args = parser.parse_args()
    root = args.root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"racine introuvable : {root}")
    try:
        if args.command == "inventory":
            raw = scan_repository(root)
            tool, status = "inventory", "success"
            parameters = {"root": str(root)}
            report_data = {"summary": raw["summary"], "files": raw["files"], "limitations": raw["limitations"]}
        elif args.command == "validate-docs":
            target = args.path if args.path.is_absolute() else root / args.path
            raw = validate_markdown(root, target)
            tool = "validate-docs"
            status = "error" if raw["summary"]["error_count"] else "success"
            parameters = {"path": str(target.resolve())}
            report_data = raw
        else:
            if audit_catalog is None:
                raise RuntimeError("Dépendance absente : installer requirements-ai-tools.txt.")
            target = args.path if args.path.is_absolute() else root / args.path
            raw = audit_catalog(root, target)
            tool = "catalog-audit"
            status = "error" if raw["summary"]["errors"] else "success"
            parameters = {"path": str(target.resolve())}
            report_data = raw
        report = {
            "tool": tool, "tool_version": TOOL_VERSION,
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "git_commit": git_commit(root), "status": status,
            "parameters": parameters, **report_data,
        }
    except (OSError, ValueError, RuntimeError) as error:
        print(f"ERREUR: {error}", file=sys.stderr)
        return 2
    if args.output:
        output = args.output.expanduser()
        if not output.is_absolute():
            output = root / output
        output = output.resolve()
        local_dir = (root / ".local").resolve()
        try:
            output.relative_to(local_dir)
        except ValueError:
            print(f"ERREUR: le rapport doit être écrit sous {local_dir}", file=sys.stderr)
            return 2
        rendered = render_markdown(report) if output.suffix.lower() == ".md" else json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        try:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(rendered, encoding="utf-8")
        except OSError as error:
            print(f"ERREUR: impossible d'écrire {output}: {error}", file=sys.stderr)
            return 2
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    elif args.format == "markdown":
        print(render_markdown(report), end="")
    elif tool == "inventory":
        summary = report["summary"]
        print(f"Inventaire : {summary['file_count']} fichiers, {summary['total_size_bytes']} octets.")
    elif tool == "validate-docs":
        summary = report["summary"]
        print(f"Documentation : {summary['files_scanned']} fichiers, {summary['links_checked']} liens, {summary['error_count']} erreur(s).")
    else:
        summary = report["summary"]
        print(f"Catalogue : {summary['files_scanned']} fichiers YAML, {summary['errors']} erreur(s), {summary['warnings']} avertissement(s).")
    return 1 if report["status"] == "error" else 0


if __name__ == "__main__":
    raise SystemExit(main())
