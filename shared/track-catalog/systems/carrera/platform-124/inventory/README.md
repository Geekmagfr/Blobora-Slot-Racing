# Carrera 1:24 platform — commercial product inventory

This directory separates the **commercial article-number register** from the canonical physical-piece catalogue.

- `product-register.yaml` records article numbers, catalogue descriptions, pack quantities, range applicability, source editions and unresolved conflicts.
- `../catalog.yaml` remains the canonical catalogue of unique physical track-piece geometries.
- A commercial article number is not a physical `piece_id`; several article numbers may map to one geometry, and a product pack may contain multiple geometries.
- A product is not Builder-ready merely because it appears in this register.
- `lifecycle: unknown` is intentional until dated manufacturer spare-parts lists and catalogue history have been fully reconciled.

## Initial status

The first register is a source-reconciled working inventory, not an exhaustive or release-ready list. It covers the 2025/2026 Carrera catalogue parts overview and the 2012 shared 1:24 platform inventory. The 2024 German/English Carrera catalogue has now been transcribed into a separate reconciliation file. The July 2026 documents linked by Carrera are vehicle-component spare-parts matrices, not rail-section inventories.

## Official shop review — 2026-12-03

Current official Carrera shop pages for DIGITAL 124 accessories, track barriers/holders and trackside decoration were reviewed as a current-market discovery source. The DIGITAL 124 listing's pages 13–14 were also checked for trackside structures and figures. The register now includes newly found items for Pit Lane adapters, single-lane adapters, the check lane, digital shoulder connections/complements, a DIGITAL 124 power supply, support sets, guardrail holders/mounts, guard-rail barriers with debris fencing, tire stacks, three DIGITAL 124 trackside buildings and a grandstand figure set. Exact shop article numbers are retained in `exact_shop_article_number` alongside the existing suffix form.

The review also confirms current shop listings for some references already present in the register, including the 20-piece track-connection clips, barrier products, shoulders and track-expansion sets. Shop presence establishes that Carrera lists an item; it does not establish a product's complete lifetime, discontinued status, historical completeness, geometry, or Builder readiness. The current shop also corroborates the 2024 descriptions for articles `20020517` and `20020587`, and identifies `20030373` as a chicane as the user confirmed. The user confirmed `20021130` as a tire wall (Carrera's shop calls it Tire Stacks), and `20030373` as a chicane. The prior catalogue wording for 21130 is consistent with a tire wall; the 30373 catalogue extraction discrepancy remains noted as a transcription issue. Trackside buildings, figures and decoration are included when Carrera explicitly lists them for the target system or scale; car-specific replacement parts remain outside this track-piece register. The inventory remains explicitly non-exhaustive until the historical editions and all applicable manufacturer sources have been reconciled.

## Conflict handling

Known discrepancies are recorded under `open_conflicts` in the YAML. In particular:

- two-piece standard straight article numbers differ between extracted catalogue editions/blocks;
- 1/3 and 1/4 straights use different article numbers in 2012 and 2025/2026;
- article 20517 has inconsistent descriptions;
- article 20587 is a crossing in the 2012 catalogue but an overpass in the 2025/2026 catalogue;
- the Pit Lane reference differs between the 2012 and 2025/2026 catalogues;
- the 2025/2026 catalogue extraction contains a differing description for article `30373`; the user confirmed it as a chicane, consistent with the 2024 catalogue and Carrera's current shop.

Do not merge or rename these records until the original catalogue pages, spare-parts lists and physical parts have been cross-checked.

## 2024 catalogue reconciliation

A detailed transcription of the 2024 German/English Carrera catalogue is maintained in [catalogue-reconciliation-2024.yaml](catalogue-reconciliation-2024.yaml). It records exact article numbers as printed, including the leading `200` prefix, the catalogue page, pack quantity and applicable range.

This evidence materially clarifies several earlier ambiguities:

- the two-piece 345 mm standard-straight pack is printed as `20020601`;
- the 115 mm and 86 mm short straights are printed as `20020611` and `20020612`;
- `20020517` is a passive lane-change section (two sections), not a powered digital lane-change assembly;
- `20020587` is a four-section crossing assembly;
- digital lane-change and pit-lane products use the `200303xx` family, while older catalogues may display the same suffix without the leading `200`.

For data interchange, retain both the exact printed manufacturer article number and the legacy number without the leading `200` as separate fields. Do not assume every historical catalogue used the same printed format.

## Important correction about Carrera spare-parts lists

The official July 2026 DIGITAL 124, DIGITAL 132 and EVOLUTION documents linked by Carrera are vehicle spare-parts overviews. They associate car model item numbers with replacement vehicle components (axles, tyres, guide keels, circuit boards, etc.). They are **not** rail-section catalogues and cannot establish the completeness of the track-piece inventory.

The official Carrera shop is useful for track accessories and replacement pieces; for example, article `20085201` is the standard track-support set, described by Carrera as six components. Such shop listings must be classified separately from car spare parts and from the physical rail geometry library.
