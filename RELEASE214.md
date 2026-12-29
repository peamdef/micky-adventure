# v2.14 Release candidate

Implemented: local save shape validation, rollback backups, confirmation on restart, guarded import/cloud restore, pagehide/visibility saves in active gameplay, invalid-position recovery on load.

Local verification: JavaScript syntax on the v2.12 fixture plus RC core; isolated mocked-storage tests for legacy and current save shapes, malformed inputs, quota failure, restart cancellation, backup/restore and lifecycle handlers. Full v2.13 -> v2.14 build and real-device validation remain required.

Release gates: confirm deployed build; play through opening, memory theft, tunnel, all main quest stages, forest guardian, final boss and ending; test all twelve regions and four dual-character pads, old saves and PWA updates; check full-quality and safe-mode FPS, touch controls and audio on iPhone and PC. Verify cloud account isolation and revision conflicts after dedicated Supabase configuration. Do not mark v3.0 production-ready until those tests pass.
