"""Audit local, non destructif des données YAML du catalogue de rails."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import math
from typing import Any

import yaml

TOOL_VERSION = "1.0.0"
GEOMETRY_STATES = {"authoritative", "derived", "approximate", "incomplete", "unknown"}


def _walk(value: Any, path: str = "$"):
    if isinstance(value, dict):
        yield path, value
        for key, child in value.items():
            yield from _walk(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _walk(child, f"{path}[{index}]")


def audit_catalog(root: Path, catalog_dir: Path | None = None) -> dict:
    """Analyse les YAML du catalogue sans modifier les fichiers ni accéder au réseau."""
    root = root.resolve()
    base = (catalog_dir or root / "shared/track-catalog").resolve()
    try:
        base.relative_to(root)
    except ValueError as exc:
        raise ValueError("Le catalogue doit rester dans la racine du dépôt.") from exc
    if not base.is_dir():
        raise ValueError(f"Répertoire catalogue introuvable : {base}")

    files = sorted(base.rglob("*.yaml")) + sorted(base.rglob("*.yml"))
    issues: list[dict] = []
    documents: list[tuple[Path, Any]] = []
    source_ids: dict[str, str] = {}
    references: list[tuple[str, str, str]] = []
    identifiers: list[tuple[str, str, str]] = []
    yaml_errors = 0

    def add(severity: str, code: str, path: Path, node: str, message: str, target: str | None = None):
        item = {"severity": severity, "code": code, "path": path.relative_to(root).as_posix(),
                "node": node, "message": message}
        if target:
            item["target"] = target
        issues.append(item)

    for file in files:
        relative = file.relative_to(root).as_posix()
        try:
            with file.open("r", encoding="utf-8") as stream:
                data = yaml.safe_load(stream)
        except (OSError, UnicodeError, yaml.YAMLError) as exc:
            yaml_errors += 1
            add("error", "yaml-parse", file, "$", f"YAML illisible : {exc}")
            continue
        documents.append((file, data))
        if data is None:
            add("warning", "empty-document", file, "$", "Document YAML vide.")
            continue
        if not isinstance(data, (dict, list)):
            add("error", "invalid-root", file, "$", "La racine YAML doit être un objet ou une liste.")
            continue

        local_seen: dict[str, set[str]] = {"source_id": set(), "piece_id": set()}
        for node, mapping in _walk(data):
            for key, value in mapping.items():
                if key in {"source_id", "piece_id", "platform_id", "geometry_id"} and isinstance(value, str):
                    if key in local_seen:
                        if value in local_seen[key]:
                            add("error", "duplicate-identifier", file, node, f"Identifiant {key} dupliqué dans ce fichier.", value)
                        local_seen[key].add(value)
                    if key == "source_id":
                        if value in source_ids:
                            add("error", "duplicate-source-id", file, node, "Identifiant de source déjà déclaré.", value)
                        else:
                            source_ids[value] = relative
                if key == "source_ids" and isinstance(value, list):
                    for ref in value:
                        if isinstance(ref, str):
                            references.append((relative, node, ref))
                if key == "source_id" and isinstance(value, str) and node != "$":
                    # Les déclarations sont retirées des références lors de la résolution.
                    pass
                if key.endswith("_mm") and value is not None:
                    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
                        add("error", "invalid-dimension", file, f"{node}.{key}",
                            f"{key} doit être une valeur numérique finie strictement positive.")
                if key == "angle_deg" and value is not None:
                    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 < value <= 360:
                        add("error", "invalid-angle", file, f"{node}.{key}",
                            "angle_deg doit être compris dans ]0, 360].")
                if key == "geometry_status" and value not in GEOMETRY_STATES:
                    add("warning", "unknown-geometry-status", file, f"{node}.{key}",
                        "Statut géométrique non reconnu ; vérifier le vocabulaire contrôlé.", str(value))

    declared = set(source_ids)
    for file, data in documents:
        if data is None:
            continue
        relative = file.relative_to(root).as_posix()
        declared_here = set()
        for node, mapping in _walk(data):
            if isinstance(mapping.get("source_id"), str):
                declared_here.add(mapping["source_id"])
            refs = mapping.get("source_ids")
            if isinstance(refs, list):
                for ref in refs:
                    if isinstance(ref, str) and ref not in declared:
                        add("error", "missing-source", file, node, "Référence de source non déclarée dans le catalogue.", ref)

    counts = Counter(issue["severity"] for issue in issues)
    summary = {
        "files_scanned": len(files),
        "yaml_errors": yaml_errors,
        "source_ids_declared": len(source_ids),
        "errors": counts["error"],
        "warnings": counts["warning"],
        "information": counts["info"],
    }
    return {
        "summary": summary,
        "issues": issues,
        "limitations": [
            "Contrôle structurel générique : les schémas JSON du dépôt ne sont pas encore appliqués.",
            "Aucune vérification réseau des URL ou de disponibilité des sources.",
            "Aucune dimension n'est déduite ; les statuts unknown, approximate et incomplete restent acceptés.",
            "Les doublons commerciaux entre fichiers distincts ne sont pas automatiquement considérés comme des erreurs.",
        ],
    }
