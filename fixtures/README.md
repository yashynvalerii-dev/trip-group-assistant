# KMZ fixtures — synthetic QA
All four archives generated programmatically (not exported by QGIS or Global Mapper). Coordinates are arbitrary test geometry in the Gulf of Guinea, not user locations. PNG palette grid, no external assets.
| File | Bytes | Images | Expected |
|---|---:|---:|---|
| 01_single_overlay.kmz | 17160 | 1 × 128×128 | One opaque raster rectangle |
| 02_tiled_overlay.kmz | 18548 | 4 × 64×64 | One continuous grid, mixed LatLonBox / gx:LatLonQuad in Folder |
| 03_superoverlay.kmz | 25359 | 5 × 64×64 | Overview and 4 child tiles via local NetworkLink, two levels, Region/Lod |
| 04_vector_styles.kmz | 1597 | 0 | Four Placemarks: point with UTF-8 and ExtendedData, red line, green alpha polygon with hole, MultiGeometry |
All bounds: west 0, east .01, south .005, north .015. No personal data.
Superoverlay is a handcrafted structural analogue, not actual GDAL output. Actual QGIS/Global Mapper exports remain to be tested. No rotated fixture yet; quad in 02 is axis-aligned. Test opacity 0/50/100 manually. Actual Android rendering not tested.
Run local archive checks: python tools/validate_fixtures.py. Then test import, visibility, alignment, zoom, offline restart, styles and hole. Unsupported superoverlay should report a clear error, not silently lose tiles.
