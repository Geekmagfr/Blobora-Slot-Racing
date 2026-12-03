# Builder integration contract

## Responsibility boundary

The shared catalog defines what a physical piece is. The Builder defines how a user places pieces in a circuit.

The Builder must load catalog definitions by `piece_id`; it must not embed copied dimensions or maintain its own competing rail database.

## Minimum Builder capabilities

1. Browse systems, families and pieces using catalog metadata.
2. Place a piece by selecting one of its connection ports.
3. Snap compatible ports using their local position, orientation and connector profile.
4. Compose the world transform from the placed-piece transform and the selected local port.
5. Display lane centrelines and piece outlines when those geometries are available.
6. Validate circuit connectivity, closure, collisions and lane lengths only to the precision supported by the source data.
7. Display an explicit incomplete-data warning when required geometry is unknown.
8. Generate a parts list from stable piece IDs and quantities.
9. Save a circuit document containing catalog references and placement transforms, not duplicated catalog definitions.

## Placement model

Each catalog piece has a local coordinate frame:
- origin: documented in the piece definition;
- X/Y: ground-plane coordinates in millimetres;
- Z: height in millimetres;
- heading: degrees, counter-clockwise from +X;
- port heading: direction pointing outward from the piece.

A placed instance stores a transform from local coordinates to circuit/world coordinates. When connecting port A to port B, align their positions and make their outward headings oppose one another (180 degrees apart), subject to connector compatibility and tolerances.

## Geometry precision

Geometry has an explicit status. The Builder must distinguish:
- `authoritative`: manufacturer specification or verified physical measurement;
- `derived`: mathematically derived from traceable authoritative inputs;
- `approximate`: suitable for preview only;
- `unknown`: unavailable.

Do not claim exact closure, collision clearance or equal lane length if the required geometric data is approximate or unknown.

## Circuit document versus catalog

A circuit document stores:
- catalog/system version or revision;
- placed piece IDs;
- per-instance transforms and orientation;
- optional user annotations and scenery;
- validation results with the data revision used.

It must not mutate shared catalog data.
