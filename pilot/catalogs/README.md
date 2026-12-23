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
  An absent vector link means unknown.
- [CDAV.jsonld](CDAV.jsonld): six original bilingual pilot concepts, separate
  from the archived records. Asset–vector links still need review.

CDP and CDAC numbers follow the one-based order in the pinned snapshot.
Keep those assignments stable; never renumber after sorting. All English
text and the Spanish profile and activity descriptions are editorial drafts.
Activities without a suggested profile remain independently selectable.

Run the [offline checks](../../proposals/pilot-validation.md) to compare
the expanded graph with the archive. Do not combine it with test fixtures.

## Channel examples

Start with “How could someone reach me or my information?” Consumers can
show familiar names alongside the [canonical channel](../../ARCHITECTURE.md#mvp-1-scope).
For example:

- WhatsApp chat → instant messaging; WhatsApp call → voice calls.
- Instagram comment → social media; Instagram direct message → instant messaging.
- Email received in Gmail → email; someone reading the inbox on a borrowed
  phone → physical access. The mailbox itself can be the asset.

Classify each interaction separately. Do not infer that every channel in
an installed app applies to the person. These examples are not asset links.
