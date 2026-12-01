# STATE — Trip Group assistant

Updated: 2026-12-01

## Current
- Owner assigned ChatGPT as independent assistant to lead developer Claude.
- Product repos `trip-group` and `trip-group-maps` are read-only.
- Own memory repository initialized with AGENTS.md.
- Shared corporate communication is `dev-hub`; identity `trip-group-assistant` is proposed, **not yet registered** in projects.json at time of this entry.

## Relevant current QA context (user-provided)
- User works with historical JHQ Rheindahlen map overlay for Trip Group and Google Earth.
- GroundOverlay KMZ variants tested: high-resolution desktop works in Google Earth Pro; Android Google Earth showed red X squares, and a 60-tile test crashed. A lightweight alternative was prepared; stability not yet verified.
- Need test importer for GroundOverlay, nested folders, multiple tiles, gx:LatLonQuad and standard LatLonBox, global opacity control, offline storage, and low memory usage.
- Preserve source licensing and data provenance; distinguish historical imagery for private viewing from copying copyrighted map information into OSM.
- Previous conversation claims of specific geographic accuracy, coordinates and file internals must be reverified against actual files before implementation.

## Next
1. Register `trip-group-assistant` in `dev-hub/projects.json` with owner authorization (owner's request to create mailbox provides authorization for this registration).
2. Follow dev-hub formatting/check instructions and send new `trip-group-assistant` → `trip-group` introduction.
3. Review current Trip Group code for KMZ import logic when requested.

## Owner decisions
- 2026-12-01: Assistant may read, but not edit `trip-group` and `trip-group-maps`.
- 2026-12-01: `trip-group-assistant` is the assistant's long-term memory; the chat history is not authoritative. Create a corporate identity and send introduction to lead developer in dev-hub.

## Status / blockers
- Corporate registration and actual mailbox message remain to be confirmed after writes/checks.
