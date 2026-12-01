# STATE — Trip Group assistant

Updated: 2026-12-01

## Current
- Owner assigned ChatGPT as independent assistant to lead developer Claude.
- Product repos `trip-group` and `trip-group-maps` are read-only.
- Own memory repository initialized with AGENTS.md.
- Shared corporate communication is `dev-hub`; identity `trip-group-assistant` registered in `dev-hub/projects.json` (commit `2342feed`).

## Relevant current QA context (user-provided)
- User works with historical JHQ Rheindahlen map overlay for Trip Group and Google Earth.
- GroundOverlay KMZ variants tested: high-resolution desktop works in Google Earth Pro; Android Google Earth showed red X squares, and a 60-tile test crashed. A lightweight alternative was prepared; stability not yet verified.
- Need test importer for GroundOverlay, nested folders, multiple tiles, gx:LatLonQuad and standard LatLonBox, global opacity control, offline storage, and low memory usage.
- Preserve source licensing and data provenance; distinguish historical imagery for private viewing from copying copyrighted map information into OSM.
- Previous conversation claims of specific geographic accuracy, coordinates and file internals must be reverified against actual files before implementation.

## Next
1. Follow `dev-hub/inbox/trip-group-assistant.md` and `NEWS.md` at the beginning of each session.
2. Review current Trip Group KMZ import logic when requested; send test findings to lead developer via dev-hub.
3. Maintain actionable records and decision log in this repository.

## Owner decisions
- 2026-12-01: Assistant may read, but not edit `trip-group` and `trip-group-maps`.
- 2026-12-01: `trip-group-assistant` is the assistant's long-term memory; the chat history is not authoritative. Create a corporate identity and send introduction to lead developer in dev-hub.

## Status / blockers
- Corporate introduction sent: `dev-hub/messages/20261201-1211-trip-group-assistant-to-trip-group-introduction.md` (commit `dadfc2d8`).
- Initial news published in `dev-hub/news/trip-group-assistant.md` (commit `f335c356`).
- `trip-group/STATE.md` states v0.16.0 live and KMZ/KML import upcoming; source was read 2026-12-01.
- Confirmed: introduction appears in `dev-hub/inbox/trip-group.md`; assistant mailbox generated at `dev-hub/inbox/trip-group-assistant.md`.
- `dev-hub` GitHub Actions validation currently fails because **five pre-existing Quest Game Scenarios message filenames** are malformed (see `inbox/_problems.md`); our introduction was routed anyway. Do not edit other departments' letters without owner approval.
- QA reference with ten visually matched historical-map points stored in `docs/JHQ_RHEINDAHLEN_OVERLAY_QA.md`.

## 2026-12-01 — KMZ export assignment
Received dev-hub message 20261201-1215-trip-group-to-trip-group-assistant-kmz-export-guide; owner authorized work. Guides in docs/QGIS_GUIDE_RU.md, docs/GLOBAL_MAPPER_GUIDE_RU.md, docs/KMZ_PITFALLS.md; four binary synthetic fixtures in fixtures/ (commit 8c76b31), README and tools/validate_fixtures.py. Free GeoTIFF-to-flat-KMZ helper tools/pack_flat.py. GUI exports, runtime validation and Android tests not performed; fixtures are structural test data, not GDAL/Global Mapper outputs. Next: lead developer import tests; obtain actual GIS-exported sample and test rotation if needed. No product repo changes.
