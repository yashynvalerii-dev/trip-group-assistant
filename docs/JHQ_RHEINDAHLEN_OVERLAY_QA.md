# JHQ Rheindahlen — historical overlay QA case

Status: reference case, not a confirmed Trip Group defect. Updated 2026-12-01.

## Source
Historical map: https://jhq-rheindahlen.de/wp-content/uploads/JHQ_GermanOS_Map_P10_With_Addresses_Annotations_Index_2023.pdf
Do not commit map raster or redistribute it without checking permission and attribution.

## Observed user workflow
- Historical paper map converted to georeferenced KMZ and displayed in Google Earth Pro on desktop.
- Desktop showed multi-tile image and could adjust opacity. A first version had default KML color `ccffffff` (80% opacity); replacing it with `ffffffff` enabled 100% image opacity.
- On Android Google Earth, multiple GroundOverlay tiles showed red crosses rather than image. Increasing tiling from 15 to 60 did not fix the display and application crashed. This is a Google Earth Android observation, **not an established issue in Trip Group**.
- A reduced Mobile Lite version (reported 1.6 MB, 6 tiles, downscaled) was produced in earlier chat; no successful Android verification reported. Original filenames in user workspace included `JHQ_Rheindahlen_PDF_Overlay_100.kmz`, `JHQ_Rheindahlen_Mobile.kmz`, `JHQ_Rheindahlen_Mobile_Lite.kmz` (names are historical references, not persistent repository assets).

## User matched visual control points (WGS 84, latitude, longitude)
These were judged visually from pairs of screenshots, **not yet re-measured from raster pixels**. Original geometric residual claims need independent verification.

| # | Latitude | Longitude | Landmark |
|---|---:|---:|---|
| 1 | 51.176020 | 6.299498 | Queens Avenue / Snyders Road |
| 2 | 51.169613 | 6.296786 | Southampton Walk / Fife Drive |
| 3 | 51.178966 | 6.341439 | Norwich Walk / Hardter Straße |
| 4 | 51.180875 | 6.319606 | Chazal Road T-junction |
| 5 | 51.172856 | 6.341461 | Marlborough Road / Hardter Straße |
| 6 | 51.167254 | 6.299734 | Warwick Drive / Dorset Drive / Dundee Way |
| 7 | 51.180512 | 6.304355 | Hellbach above Queens Upper School, uncertain point offset |
| 8 | 51.182100 | 6.341558 | Queens Avenue / Hardter Straße |
| 9 | 51.168584 | 6.315765 | Antrim Drive (Peel) / Eichhofweg |
| 10 | 51.175423 | 6.316769 | Queens Avenue / Brock Road / St. Vincent Road |

## Importer capability wishlist (verify current Trip Group implementation before reporting missing features)
- KMZ ZIP and KML folder parsing; relative image paths; multiple `GroundOverlay` elements.
- `LatLonBox` incl. `rotation`, Google extension `gx:LatLonQuad`, corner ordering and correct longitude/latitude handling.
- Batch all tiles as a single logical overlay with global opacity and visibility; respect KML `color` and embedded alpha.
- Offline/local persistence without assuming that a 21 MB compressed file uses only 21 MB RAM; mobile pixel decoding can be much larger.
- Prevent partial red-X failures and crashes; verify artifacts with real Android devices. Prefer reduced-resolution fallback on tight-memory devices.
- Verify exact alignment at independently selected points and edges, not only fitted control-point residuals.
- Need source-license check before publishing the historical raster to a whole user group.

## Authority
- Product repos `trip-group` and `trip-group-maps` strictly read-only. This note belongs to assistant memory; it is not an implementation request or an approved architecture change.
