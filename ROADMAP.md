# Roadmap

Our first goal is a small, verifiable collection that someone can reuse
without installing CyberPapayas. This is a plan, not a release schedule.

## 1. Establish the commons

- [x] Create the repository with a CC0 1.0 dedication.
- [x] Draft the charter, contribution guide, and interim governance process.
- [ ] Invite community review, document the outcome, and identify maintainers.
- [ ] Agree on a public credit and citation process that respects anonymity.
- [ ] Define how to preserve releases independently of the primary host.

## 2. Define the domain

- [x] Draft the [domain model](proposals/domain-model.md) for discussion.
- [x] Record the [design checkpoint](proposals/domain-model.md#design-checkpoint-2026-12-21)
  separating working decisions from unresolved proposals.
- [ ] Test the open choices against account access, payment fraud, and
  accidental data loss before fixing cardinalities or writing schemas.
- [ ] Explain relationships between domain concepts through everyday physical
  analogies. Pair each analogy with a digital example and note where the
  comparison breaks down. Start with the attack vector (a window), weakness
  (a broken latch), and threat (unauthorized entry).
- [ ] Open the scope discussion, assign a CDIP number, and review the draft
  against the worked examples before adopting the relationship rules.

The working catalog names use the **Civil Digital** prefix. The questions
below explain the role of each catalog; they are not questionnaire wording.

| ID | English term | Español | Guiding question |
|---|---|---|---|
| CDP | Profile | Perfil | Who am I? |
| CDAC | Activity | Actividad | What do I do? |
| CDX | Context | Contexto | Under what conditions do I do it? |
| CDA | Asset | Activo | What do I need to protect? |
| CDTA | Threat Actor | Actor de amenaza | Who could cause harm? |
| CDT | Threat | Amenaza | What could happen? |
| CDAP | Attack Pattern | Patrón de ataque | How could someone do it? |
| CDW | Weakness | Debilidad | What weakness could be exploited? |
| CDC | Countermeasure | Contramedida | How can I reduce exposure? |
| CDIR | Incident Response | Respuesta a incidentes | What can I do if it happens? |
| CDRS | Risk Scenario | Escenario de riesgo | How could this happen in a specific situation? |
| CDI | Impact | Impacto | What harm could result, and to whom? |

- [ ] Define relationships, their direction, and which are optional. Include
  accidental loss as a scenario that may have no threat actor.
- [ ] Distinguish potential harms from severity and likelihood ratings made
  by a person in a particular assessment. Keep individual answers out of the data.
- [ ] Define persistent identifiers, a durable namespace, and rules for
  corrections, retirement, replacement, and backward compatibility.
- [ ] Document language tags, source provenance, translation status, and review
  status. Test with a Spanish source and an English translation.

## 3. Validate the data contract

Follow the [MVP 1 scope](ARCHITECTURE.md#mvp-1-scope). The [consumer plan](https://github.com/CyberPapayas/cyberpapayas.github.io/blob/main/ROADMAP.md#diagnostic-development-plan)
is an external use case, not an implementation task here.

- [x] Show one complete profile-to-vector chain in a single inline JSON-LD
  graph. Trace all three links by ID and show the resulting asset–vector
  pair. Reject examples that require parsing IDs or introducing other
  domain types. Review terms, context, identifiers and validation with a
  human before implementing the contract.
- [x] Validate a minimal graph offline using the local context. Confirm JSON
  Schema checks structure, SHACL checks graph constraints, and invalid inputs
  fail as expected. Record commands and results.
- [x] Migrate the [MVP 0 source](archive/cyberpapayas/README.md) into local
  [CDP, CDAC and CDA drafts](pilot/catalogs/README.md) and reconcile links.
- [x] Draft [six interaction channels](pilot/catalogs/CDAV.jsonld) using
  everyday language and distinguish overlapping app features.
- [ ] Review asset–vector mappings and test approved links against the drafts.
  Verify two assets can reference one vector without duplicating it.
  Compare the expanded RDF links with the intended source and target IDs.
  Verify that an unmapped pair stays unknown. Review whether a controlled
  list suffices before proposing CDAV as a catalog.
- [ ] Identify the validated artifact and request review before distribution.

## MVP 0 · Preserve the original sources before migration

- [x] Verify the [local snapshot](archive/cyberpapayas/README.md) against
  the pinned source revision and test restoration.
- [ ] Confirm redistribution rights and obtain explicit publication approval.
- [ ] Verify restoration from a fresh remote clone before any source retirement.

## 4. Review the source catalogs for distribution and further migration

- [ ] Inventory CyberPapayas assets, weaknesses, and countermeasures. Verify
  provenance and permission for CC0 redistribution before importing material.
- [ ] Preserve existing CDA, CDW, and CDC identifiers. Document mappings for
  legacy keys and references that point outside the pilot.
- [ ] Apply the reviewed pilot contract to the migration and compare source
  relationships with the expanded graph.
- [ ] Test coverage queries, including countermeasures linked through risk
  scenarios rather than directly through weaknesses.

## 5. Publish and test reuse

- [ ] Publish reviewed, versioned JSON-LD and Turtle distributions with
  provenance, license, changelog, citation guidance, and reproducible checks.
- [ ] Provide example SPARQL queries and an accessible graph explorer.
- [ ] Verify that CyberPapayas and an independent example can use the same
  release without relying on private files or application-specific logic.
- [ ] Prioritize further catalogs with community feedback and evidence from
  the pilot. Record substantial decisions through [CDIPs](GOVERNANCE.md).
