# Türkiye / İstanbul City — Branch Work

This branch starts the Istanbul adaptation of Sky City. It keeps upstream `main`
untouched and adds a separate, reproducible content lane.

## Current milestone

- [x] Create `feature/turkiye-istanbul-city` from `main`.
- [x] Add an original Blender landmark-study generator for Galata Tower,
      Maiden's Tower and a historic Istanbul mosque composition.
- [ ] Validate the generated meshes in Blender 5.2 LTS and inspect scale,
      shading, normals and silhouette.
- [ ] Build a georeferenced Istanbul district input from OpenStreetMap.
- [ ] Add terrain, Bosphorus shoreline, bridges, roads and district zoning.
- [ ] Replace study meshes with production-quality, measured landmark assets.
- [ ] Import and validate the resulting assets in Unreal Engine 5.8.

## Asset and licensing rules

The upstream project requires third-party assets to be CC0 or CC BY 4.0,
with author, source URL and licence recorded in `CREDITS_AND_LICENCES.txt`.
Non-commercial, no-derivatives, editorial-only and unclear licences are not
acceptable. Landmark geometry in this branch is generated as original geometry
from public visual references; it is not ripped from another game or copied
from an unlicensed model. No third-party binary model is included yet.

## Initial Istanbul landmark set

| Landmark study | Purpose |
|---|---|
| Galata Tower | Cylindrical masonry tower, cornices, inset windows and conical roof |
| Maiden's Tower | Islet base, stone body, upper storey and roof |
| Historic mosque study | Prayer hall, central dome, semi-domes and minarets |

These are first-pass procedural studies, not final surveyed replicas. They need
visual review and refinement before being presented as production-ready assets.

## Run

From repository root with Blender 5.2 LTS:

```bash
blender --background --factory-startup --python-exit-code 1 -P Scripts/istanbul/landmarks_blender.py
```

The script creates editable objects in the `ISTANBUL_LANDMARKS` collection.
It does not alter existing maps or generated city data.
