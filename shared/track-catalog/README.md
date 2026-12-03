# BLOBORA shared track catalog

Canonical, application-independent catalog of Carrera and other slot-car track systems.

## Architecture

The catalog distinguishes three layers:

1. **Physical platform** — rail dimensions, lane/slot geometry, connection profile and physical piece definitions.
2. **Commercial/electronic system** — DIGITAL 132, DIGITAL 124, EVOLUTION, GO!!!, FIRST, etc.; describes vehicle scale, control technology and supported features.
3. **Product reference** — Carrera article number, market/year, pack quantity and lifecycle status.

A commercial range is not automatically a distinct physical platform. DIGITAL 132, DIGITAL 124 and EVOLUTION use the Carrera 1:24 track platform; their electronic capabilities and vehicle scales differ. GO!!! and DIGITAL 143 belong to the narrower 1:43 platform. FIRST and HYBRID are separate families and must not be merged into either platform.

## Repository layout

- `schema/`: versioned machine-readable contracts.
- `systems/carrera/`: Carrera platform and range definitions.
- `systems/carrera/digital-132/`: compatibility view and D132-specific catalogue.
- `imports/`: reviewed source imports only; raw third-party data is never canonical by default.

## Data quality rules

- All dimensions use millimetres.
- Every known value records its source and evidence class.
- `unknown` is a valid and preferred value when evidence is absent.
- Catalogue radius labels are not enough to define lane centre-lines or connector transforms.
- A catalogue entry is not placement-ready until footprint, lane paths, slots and ports are defined and validated.
- A product number identifies a marketed item, not necessarily a unique geometry.
- No third-party library, image or database is redistributed until its licence permits it.

## Carrera coverage

See [Carrera systems index](systems/carrera/README.md) and [source register](systems/carrera/sources.yaml).
