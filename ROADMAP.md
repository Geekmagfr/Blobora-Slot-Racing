# BLOBORA Slot Racing — Roadmap

## Track catalog and Builder data

### Active scope — Carrera 1:24 track platform / vehicle scales 1:24 and 1:32

The exhaustive catalog work in the current roadmap is restricted to Carrera's 1:24 physical track platform, used by:

- Carrera DIGITAL 124 — cars 1:24, track 1:24.
- Carrera DIGITAL 132 — cars 1:32, track 1:24.
- Carrera EVOLUTION — cars 1:32, track 1:24.
- Relevant historical ranges only where their rails can be demonstrated to belong to this platform (for example selected EXCLUSIV / PRO-X generations). Historical connector and electrical compatibility must be assessed separately.

The catalog is maintained once in `shared/track-catalog/systems/carrera/platform-124/`. Range profiles reference that physical catalog and define their own electronic/control features. No duplicated rail geometry per range.

#### Work packages

- [ ] **CAT-124-01 — Exhaustive product inventory:** collect every Carrera 1:24-platform track-piece and accessory reference across official catalogues, spare-parts lists and historical editions; record market, year, status, pack quantity and source.
- [ ] **CAT-124-02 — Source reconciliation:** compare manufacturer catalogues with software libraries and specialist databases; document conflicts and licensing; do not redistribute restricted datasets.
- [ ] **CAT-124-03 — Geometric specification:** establish footprint, track width, lane centre-lines, slot path, curve centre-line radii, angles, elevation/banking, shoulder dimensions and connection ports for each unique piece.
- [ ] **CAT-124-04 — Digital-specific components:** document D124/D132 lane changes, pit modules, narrowing sections, sensors and electrical interfaces independently from passive track geometry.
- [ ] **CAT-124-05 — Physical validation:** measure representative rails and connectors; publish measurement method, tolerances, confidence and test evidence.
- [ ] **CAT-124-06 — Builder-ready release:** validate catalog files against JSON Schema, run consistency tests, and only mark pieces placement-ready when all required geometry and ports are authoritative or validated.
- [ ] **CAT-124-07 — CAD/3D assets:** create parametric source models and derived exports for the validated 1:24-platform parts.

### Deferred scope — all other scales and track platforms

- [ ] **MILESTONE TBD — Other Carrera scales/platforms:** future work to inventory and model all other Carrera scales and track families, including 1:43 (GO!!! / DIGITAL 143 / GO!!! Plus), 1:50 (FIRST), HYBRID surface layouts and other vintage/non-1:24 systems.

**Schedule: not defined. Priority: not scheduled. Start condition: to be decided in a future roadmap revision.**

Until that milestone is defined, other-scale folders and records are placeholders/reference notes only. They are outside the current exhaustive-catalog commitment and must not be presented as complete or Builder-ready.

## Completion definition

The 1:24-platform catalog is not considered exhaustive merely because current catalogue pages are listed. Exhaustiveness requires a documented review of available Carrera catalogue editions and spare-parts sources, a deduplicated article-number register, a status for discontinued items, source traceability, and an explicit unresolved-items report. Geometric completeness is a separate acceptance gate.
