# Shared project resources

This directory contains canonical resources consumed by multiple BLOBORA Slot Racing modules.

## Track catalog

The shared track catalog is the single source of truth for physical track systems and reusable track-piece definitions.

- [Track catalog](track-catalog/README.md)
- [Catalog authoring rules](track-catalog/AGENTS.md)

The Builder, circuit validation, parts lists, 2D/3D previews and track-part CAD projects must consume this shared catalog. They must not maintain private copies of rail dimensions or geometry.

Project-specific CAD models remain under `3d-models/` and reference catalog IDs.
