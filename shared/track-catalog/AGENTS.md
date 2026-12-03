# Agent instructions — shared track catalog

You are editing the canonical track catalog consumed by the entire BLOBORA Slot Racing project.

## Non-negotiable rules

- Read this file, `README.md`, the schema and the target system README before editing.
- Never create a second/private copy of a physical rail catalog in Builder, CAD or generated assets.
- Preserve stable `piece_id` values once published.
- Do not invent dimensions. Unknown means `null`, with status `unknown`.
- Every non-null physical value must have a provenance record and a status.
- Distinguish manufacturer-published, third-party, software-derived, calculated, assumed and physically measured values.
- Keep product metadata separate from geometric properties.
- Do not confuse vehicle scale with track-system scale.
- Do not infer slot centre lines, lane spacing, connector dimensions or electrical contact geometry from an outer footprint.
- A 2D drawing or 3D visual is not proof of mechanical or electrical compatibility.
- Never import third-party database files or images into this repository without checking redistribution rights.

## Changes

- Validate all catalog data against the JSON schema.
- Update the system README when adding or changing piece families.
- Record source URLs, edition/date, page/section and extraction method.
- Keep raw source imports outside canonical catalog data and mark them as unreviewed.
- Keep the catalog independent of any particular Builder framework or rendering engine.
