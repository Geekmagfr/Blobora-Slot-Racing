# BLOBORA shared track catalog

Canonical, application-independent catalog of physical slot-car track systems and track pieces.

## Why this exists

The Builder needs a reliable description of every piece that can be placed in a circuit. The same definition must also be usable by:

- 2D circuit layout and snapping;
- 3D circuit preview and scene generation;
- circuit closure, collision and lane-length validation;
- inventory and shopping/parts lists;
- CAD models and printable adapters;
- importers/exporters for external track-planning software.

This catalog is shared project data, not Builder UI data and not a 3D-model collection.

## Layout

- `schema/`: versioned machine-readable contracts.
- `systems/<manufacturer>/<system>/`: one catalog per physical track system.
- `imports/`: temporary or reviewed source imports; never treat raw imports as canonical without normalization and provenance.

## Canonical identity

Every physical piece has a stable `piece_id` independent of product name, language, image, product number or UI label. Product numbers are identifiers supplied by the manufacturer and may vary by market or edition.

## Geometry contract

A piece definition separates:
1. physical footprint;
2. track/lane centreline geometry;
3. slot/guide geometry;
4. electrical rails and contacts;
5. connection ports and mating rules;
6. elevation and banking;
7. visual/3D assets.

Unknown dimensions remain null with an explicit status. Never derive slot centre lines from the outside footprint unless the source explicitly supports that derivation.

## Builder contract

The Builder places catalog pieces by connecting compatible ports. It reads geometry from this catalog and stores placed-piece transforms and user choices in a circuit document. It must not rewrite catalog definitions when a user edits a circuit.

See [Builder integration](BUILDER_INTEGRATION.md) and [the data schema](schema/track-piece.schema.json).

## Current systems

- [Carrera DIGITAL 132](systems/carrera/digital-132/README.md) — initial source-backed catalog; geometry is intentionally incomplete pending measurements.

## Provenance and licensing

Each value carries a source reference and confidence/status. External software databases and community files are research inputs only. Do not copy or redistribute third-party catalogs, images or source files until their license and terms permit it.
