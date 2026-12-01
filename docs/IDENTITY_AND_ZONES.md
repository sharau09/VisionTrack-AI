# Asset Identity & Zone Logic

## Three different identifiers
1. class_name: semantic category (for example, forklift).
2. track_id: short-lived tracker identifier within a video/session.
3. asset_id: persistent business identity from a verified source such as barcode, QR, RFID, OCR, or trained re-identification plus human review.

Never silently convert a tracker ID into a permanent asset ID.

## Zone events
Zones are polygons in frame pixel coordinates. Calibrate each camera independently. Camera movement, zoom, or perspective changes invalidate existing polygons. The included engine uses the track center and emits entry/exit transitions; production systems should add polygon-overlap logic, debounce windows, missing-track grace periods, and camera calibration.
