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

## 3. Test the model through a diagnostic

Build the [eight-step diagnostic](proposals/diagnostic-flow.md) in four
increments. Use the checklists below as acceptance criteria. Record gaps
in the model here and review proposed changes through [governance](GOVERNANCE.md).

### MVP 1 · 2D attack surface · Steps 1–4

Start with fictional examples covering five assets and six candidate vectors.
Test `potentiallyExposedThrough` and whether a controlled list is enough
before proposing a separate CDAV catalog.

- [ ] Complete steps 1–4 without a matching profile.
- [ ] Combine suggestions without duplicates and offer the full list at each selection step.
- [ ] Explain why a pair appeared and let the person change its status.
- [ ] Remove an asset without leaving stale entries in the matrix.
- [ ] Offer equivalent list controls on mobile and by keyboard, without relying on color or hover.

Pause here for feedback before building MVP 2.

### MVP 2 · Threats and weaknesses · Steps 5–6

- [ ] Distinguish an applicable route from a confirmed weakness.
- [ ] Allow unanswered checks without assuming exposure.
- [ ] Show threats even when no weakness has been documented.
- [ ] Include accidental events without requiring an actor or attack vector.

### MVP 3 · 3D risk surface · Step 7

- [ ] Keep scenarios sharing a coordinate individually inspectable.
- [ ] Document the aggregation rule before showing one height for multiple scenarios.
- [ ] Distinguish unrated scenarios from low scores.
- [ ] Keep events without a vector visible in the table.

### MVP 4 · Personal protection plan · Step 8

- [ ] Adjust recommendations without changing the original assessment.
- [ ] If no option fits, explain which constraint matters and let the person revisit it.
- [ ] Distinguish choosing a measure from confirming its implementation.

## 4. Pilot migration of the three existing catalogs

- [ ] Inventory CyberPapayas assets, weaknesses, and countermeasures. Verify
  provenance and permission for CC0 redistribution before importing material.
- [ ] Preserve existing CDA, CDW, and CDC identifiers. Document mappings for
  legacy keys and references that point outside the pilot.
- [ ] Define a JSON-LD context and RDF vocabulary. Compare a small linked
  example with its original meaning before migrating the full catalogs.
- [ ] Check document structure with JSON Schema and graph constraints with
  SHACL. Detect duplicate identifiers, missing targets, and wrong target types.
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
