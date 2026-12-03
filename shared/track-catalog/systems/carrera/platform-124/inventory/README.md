# Carrera 1:24 platform — commercial product inventory

This directory separates the **commercial article-number register** from the canonical physical-piece catalogue.

- `product-register.yaml` records article numbers, catalogue descriptions, pack quantities, range applicability, source editions and unresolved conflicts.
- `../catalog.yaml` remains the canonical catalogue of unique physical track-piece geometries.
- A commercial article number is not a physical `piece_id`; several article numbers may map to one geometry, and a product pack may contain multiple geometries.
- A product is not Builder-ready merely because it appears in this register.
- `lifecycle: unknown` is intentional until dated manufacturer spare-parts lists and catalogue history have been fully reconciled.

## Initial status

The first register is a source-reconciled working inventory, not an exhaustive or release-ready list. It covers the 2025/2026 Carrera catalogue parts overview and the 2012 shared 1:24 platform inventory. Official July 2026 spare-parts documents have been located through Carrera's own finder, but their contents still need extraction and comparison.

## Conflict handling

Known discrepancies are recorded under `open_conflicts` in the YAML. In particular:

- two-piece standard straight article numbers differ between extracted catalogue editions/blocks;
- 1/3 and 1/4 straights use different article numbers in 2012 and 2025/2026;
- article 20517 has inconsistent descriptions;
- article 20587 is a crossing in the 2012 catalogue but an overpass in the 2025/2026 catalogue;
- the Pit Lane reference differs between the 2012 and 2025/2026 catalogues.

Do not merge or rename these records until the original catalogue pages, spare-parts lists and physical parts have been cross-checked.
