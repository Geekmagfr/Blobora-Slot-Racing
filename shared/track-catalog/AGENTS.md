# Agent instructions — shared track catalog

- Treat this directory as the single source of truth for physical track-system definitions.
- Never duplicate catalogue geometry inside Builder, renderer, inventory or CAD modules.
- Resolve a placed part by stable `piece_id`; product numbers are aliases/market references.
- Keep physical platform identity separate from commercial range and electronic protocol.
- Do not infer interchangeability from appearance or scale alone.
- Preserve unknowns as null/unknown. Never invent measurements, radii, angles, connector profiles or compatibility.
- Each value must carry provenance to a source record and evidence class.
- Separate manufacturer-stated values, measured values, third-party claims and calculated values.
- Keep historical/discontinued products searchable; do not mark them active without evidence.
- Mark geometry as placement-ready only after track footprint, lane centre-lines, slot paths and connection ports are known and tested.
- Do not import third-party code or databases without checking redistribution and derivative-work permissions.
- Update the system index and source register whenever a new family, platform or source is added.
