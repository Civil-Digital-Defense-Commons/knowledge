# MVP 1 · Local catalog drafts

These are unpublished drafts for the [pilot](../../ARCHITECTURE.md#mvp-1-scope).
The [source manifest](../../archive/cyberpapayas/manifest.json) pins the
Spanish originals. Source rights remain unchanged. Confirm CC0 permission
and review all translations and new descriptions before distribution.

- `CDP.jsonld`: Spanish keys from `diagnostico.json` → `perfiles`.
  Only the `actividades` suggestions become links. Team flags and context
  suggestions remain in the archive, outside this pilot.
- `CDAC.jsonld`: Spanish keys from `diagnostico.json` → `actividades`.
  Resolve each asset key through `cda.json` → `assets[].key`.
- `CDA.jsonld`: retain each source ID, Spanish title and description.
  An absent vector link means unknown. No CDAV records have been approved.

CDP and CDAC numbers follow the one-based order in the pinned snapshot.
Keep those assignments stable; never renumber after sorting. All English
text and the Spanish profile and activity descriptions are editorial drafts.
Activities without a suggested profile remain independently selectable.

Run the [offline checks](../../proposals/pilot-validation.md) to compare
the expanded graph with the archive. Do not combine it with test fixtures.
