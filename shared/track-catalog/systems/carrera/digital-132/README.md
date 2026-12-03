# Carrera DIGITAL 132 — shared track system catalog

System ID: `carrera.digital-132`

This is the shared source for Builder and all other modules using Carrera DIGITAL 132 track pieces. The vehicle scale is 1:32; Carrera documentation identifies the rail system as 1:24 scale.

## Current status

Initial nominal data is available for standard straights and curve families. This is not yet a complete placement-ready geometry catalog.

- Product identity and published nominal dimensions: partially documented.
- Track footprint and lane centreline paths: incomplete.
- Slot dimensions and exact slot centreline: unknown.
- Electrical contacts and connector geometry: unknown.
- Port positions and snap tolerances: unknown.
- Special pieces (lane changes, crossings, pit lane, banked curves): cataloguing required.

## Data files

- `catalog.yaml`: system metadata and currently documented piece records.
- `sources.yaml`: source registry for values in the catalog.
- Shared schema: `../../schema/track-piece.schema.json`.

## Important

Do not let the Builder treat a piece as precisely placeable merely because its nominal length or curve radius is known. A piece becomes placement-ready only when its ports, coordinate frame and lane geometry are sufficiently defined and validated.
