# BLOBORA shared track catalog

Canonical, application-independent catalog of slot-car track systems.

## Current project scope

The active exhaustive catalog covers **Carrera's 1:24 physical track platform**, serving Carrera DIGITAL 124 (1:24 cars), DIGITAL 132 (1:32 cars) and EVOLUTION (1:32 cars). See [ROADMAP.md](../../ROADMAP.md) for scope and acceptance criteria.

All other scales/platforms are deferred to a future milestone explicitly marked **TBD**. Their existing directories are reference placeholders, not complete catalogs and not Builder-ready.

## Architecture

1. **Physical platform** — rail dimensions, lane/slot geometry, connection profile and physical piece definitions.
2. **Commercial/electronic system** — DIGITAL 124, DIGITAL 132, EVOLUTION; defines vehicle scale, control technology and supported features.
3. **Product reference** — Carrera article number, market/year, pack quantity and lifecycle status.

DIGITAL 124, DIGITAL 132 and EVOLUTION share one physical track catalog. Never duplicate the rail geometry per range.

## Data quality rules

- All dimensions use millimetres.
- Every known value records its source and evidence class.
- `unknown` is valid and preferred over invented measurements.
- Catalogue radius labels do not define lane centre-lines or connector transforms.
- A piece is not Builder-ready until its footprint, lane paths, slots and ports are defined and validated.
- Product numbers identify marketed items, not necessarily unique geometries.
- Third-party datasets are not redistributed without checking their licence.
