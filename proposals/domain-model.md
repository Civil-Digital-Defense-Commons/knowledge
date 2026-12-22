# How the Civil Digital catalogs fit together

For MVP 1 use the [bounded pilot graph](../ARCHITECTURE.md#mvp-1-scope).
The questions below concern the wider model, not prerequisites for the pilot.

**CDIP working draft · 2026-12-18 · Not adopted**

Number and discussion link: pending a scope issue and maintainer assignment.
Public review has not started. Allow at least 14 calendar days after opening
the formal proposal and obtain independent review under [governance](../GOVERNANCE.md).
Feedback, decision, rationale, and dissent: pending.

## Design checkpoint 2026-12-21

This records the founding design discussion, not a community vote. The
diagram and table below contain **17 proposed relationship rules** across
12 working classes. Only the three positive rules listed here have been
explicitly confirmed in the relationship review.

### Working decisions

| Review item | Decision |
|---|---|
| 1.01 | CDP `associatedWithActivity` CDAC, 0..* |
| 1.02 | CDP `associatedWithContext` CDX, 0..* |
| 1.03 | CDAC `involvesAsset` CDA, 1..* |
| 1.04 | Omit a direct CDX → CDA link. Context characterizes the situation. |
| 2.01 | Omit direct CDTA → CDAP attribution. |
| 2.05 | Omit a direct CDT → CDA link for now. The later proposal to associate weaknesses with an asset–threat pair remains open. |

- Follow the [design principles](../README.md#design-principles). Available
  time, budget, and technical experience are application filters.
- Distinguish TOTP, external FIDO2 keys, and device or manager passkeys as
  setup choices. The example records and permanent identifiers remain drafts.
- Keep personal answers and scores outside shared knowledge. The intended
  risk view uses asset (X), estimated risk (Y), and attack vector (Z).
  This is a visualization goal, not a new catalog decision.

### Open questions, in review order

1. **Scenario identity.** Does CDRS describe a reusable situation, an
   asset–threat pair, or a combination assembled during diagnosis? Test two
   ways to access the same inbox: an unlocked phone and a fraudulent request.
   Can both retain distinct weaknesses and ratings? Decide which links need
   explicit scope and whether a scenario needs a primary asset or threat.
2. **Threats and exposure.** Review 2.02 (pattern → threat), 2.03 (pattern →
   weakness), and 2.04 (weakness → asset), including their cardinalities.
   Decide how to represent an unknown actor, accidental events, and a
   weakness that has not been checked. Separate profile-based suggestions
   from claims about people or adversaries.
3. **Countermeasure effects.** Test `mitigates`, `reducesLikelihoodOf`,
   `limits`, and the draft `reducesExposureIn` against a transfer limit and
   a backup. Decide what belongs on a measure versus its use in a scenario.
   Do not define a weakness solely as the absence of a preferred solution.
4. **Assessment.** Define the baseline for inherent risk and the measures
   assumed for residual risk. Decide how to display multiple assessments
   at one coordinate, missing ratings, and events without an attack vector.
5. **Vectors and dependencies.** Decide whether a vector needs a controlled
   term, a role, or a catalog. Distinguish asset dependencies from feasible
   transitions. Do not assume an asset–vector matrix proves a path exists.
6. **Remaining scope.** Review impact and response links, catalog versus
   vocabulary boundaries, and the proposed authentication mappings before
   starting the migration.

## Problem and scope

A shared phone can matter to a parent, a reporter, or a shopkeeper for
different reasons. Someone might read a message on it, or the owner might
lose the only copy of a recording. A list of phones and security settings
cannot tell a workshop facilitator which harm each action addresses.

This proposal connects twelve catalogs in one graph. Each record describes
a reusable concept, not a person, a specific incident, or a diagnostic result.
The model should work for a community workshop, a public dataset, and an
independent application without requiring any of them to share a questionnaire.

## Concepts

Each English class name below follows **Civil Digital**. The
[catalog glossary](../ROADMAP.md#2-define-the-domain) gives Spanish terms and
the question each class answers.

| Class                    | Meaning                                                                                               | Example                                            |
| ------------------------ | ----------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| CDP · Profile            | A starting point for suggesting relevant questions, never a claim about an individual.                | Community reporter                                 |
| CDAC · Activity          | Something a person or group does.                                                                     | Recording an interview                             |
| CDX · Context            | A circumstance that helps explain how a risk arises or whom it could harm.                           | Using a shared device                              |
| CDA · Asset              | Information, access, resources, or capabilities worth protecting.                                     | Original interview recordings                      |
| CDTA · Threat Actor      | A category of potential actors defined by relevant behavior, intent, or access.                       | Someone with physical access to a shared device    |
| CDT · Threat             | A possible adverse event, deliberate or accidental.                                                   | Unauthorized disclosure                            |
| CDAP · Attack Pattern    | A repeatable method of deliberate action.                                                             | Impersonating a trusted contact to request a code  |
| CDW · Weakness           | An observable condition that can make an adverse event or harm more likely or severe.                 | No recoverable copy                                |
| CDC · Countermeasure     | A preventive or protective action with a way to check it.                                             | Test restoration from a separate backup            |
| CDRS · Risk Scenario     | A situation connecting an adverse event to assets and possible consequences in context.               | A damaged phone held the only copy of an interview |
| CDI · Impact             | A possible consequence for people or communities, without a universal severity score.                 | Loss of irreplaceable testimony                    |
| CDIR · Incident Response | Guidance for a suspected or confirmed incident, including when to act and relevant safety conditions. | Check available backups before attempting recovery |

**Boundary test:** a threat tells us what could happen; a pattern explains
how someone might cause it; a scenario describes the circumstances; an
impact explains why it matters and to whom. The same action can serve
different purposes: testing a backup beforehand is prevention, while
restoring it after a loss is response.

## Context and application filters

Sharing a device, working in public, handling confidential information, or
living under political surveillance can change the meaning of a risk scenario.
Sharing a device is a context; leaving a private session open is a weakness.
To find assets at stake in a context, follow `inContext` backwards to a
scenario and then `involvesAsset` to its assets. Keep legacy context-to-asset
shortcuts in the questionnaire, outside the public graph.

Available time, budget, and technical experience help a person choose a
measure. They are application filters, not catalogs or CDX entries. A measure
can describe its prerequisites without recording anyone's resources. For
example, needing a compatible security key does not imply a purchase if one
is already available. Missing cost information does not mean zero cost.

## Choosing a countermeasure

The [three draft examples](authentication-options.md) illustrate alternatives
for `CDW-018` (single-factor access). The source link from `CDC-004` to
`CDW-018` remains intact. The new keys are local to this example, not
permanent catalog IDs. The first two refine the source recommendation; the
third is a proposed addition. Review each mapping before migration.

| Choice | What distinguishes it | What to check |
|---|---|---|
| Password plus authenticator app (TOTP) | A time-based code can be phished. | The service requires the code after the password. |
| External FIDO2 security key | Requires a compatible physical key. | The service verifies the key as a second factor or requires local user verification for passwordless access. |
| Passkey on a device or in a credential manager | Uses an existing supported authenticator rather than a separate key. | The service requires user verification, such as a device PIN or biometric. |

A physical security key can also hold a passkey. These choices distinguish
setup paths, not mutually exclusive protocols. In this example, a passkey
without required user verification is insufficient evidence of multiple
factors. Check other enabled sign-in paths before concluding that single-factor
access is gone. A budget filter should not imply that TOTP is phishing-resistant.

## Relationship map

Read each arrow as a sentence from source to target. These are possible
relationships between classes, not a chain that every record must complete.

```mermaid
flowchart TD
    P["CDP · Profile"] -->|associatedWithActivity| A["CDAC · Activity"]
    P -->|associatedWithContext| X["CDX · Context"]
    A -->|involvesAsset| B["CDA · Asset"]
    S["CDRS · Risk Scenario"] -->|involvesAsset| B
    S -->|duringActivity| A
    S -->|inContext| X
    S -->|hasThreat| T["CDT · Threat"]
    S -->|mayInvolveActor| H["CDTA · Threat Actor"]
    S -->|mayUsePattern| M["CDAP · Attack Pattern"]
    M -->|mayExploit| W["CDW · Weakness"]
    S -->|hasWeakness| W
    W -->|affects| B
    S -->|mayCause| I["CDI · Impact"]
    C["CDC · Countermeasure"] -->|mitigates| W
    C -->|reducesExposureIn| S
    R["CDIR · Incident Response"] -->|respondsTo| S
    R -->|mayLimit| I
```

## Relationship rules

The following table is the proposed contract for a complete, reviewed
graph. Counts apply **per source record** and count distinct targets.
`0..*` means optional; `1..*` means at least one. Several sources may
share a target. The field names are working terms, not published RDF IRIs.

| Source | Predicate           | Target | Count | Assertion                                         |
| ------ | ------------------- | ------ | ----- | ------------------------------------------------- |
| CDP    | `associatedWithActivity` | CDAC | 0..* | The activity is relevant to the profile, not assumed of every individual. |
| CDP    | `associatedWithContext`  | CDX  | 0..* | The condition can be relevant without being true of every individual. |
| CDAC   | `involvesAsset`          | CDA  | 1..* | The activity uses, creates, handles, or otherwise involves this asset. |
| CDRS   | `involvesAsset`     | CDA    | 1..*  | The asset is at stake in this situation.          |
| CDRS   | `duringActivity`    | CDAC   | 0..*  | The situation can arise during this activity.     |
| CDRS   | `inContext`         | CDX    | 0..*  | This condition is relevant to the scenario.       |
| CDRS   | `hasThreat`         | CDT    | 1..*  | This event could occur.                           |
| CDRS   | `mayInvolveActor`   | CDTA   | 0..*  | This type of actor could be involved.             |
| CDRS   | `mayUsePattern`     | CDAP   | 0..*  | This method could be used in the situation.       |
| CDRS   | `hasWeakness`       | CDW    | 0..*  | This condition could contribute to the scenario.  |
| CDAP   | `mayExploit`        | CDW    | 0..*  | The method can take advantage of this condition.  |
| CDW    | `affects`           | CDA    | 1..*  | This condition can expose the asset.              |
| CDRS   | `mayCause`          | CDI    | 1..*  | This harm is possible, not certain.               |
| CDC    | `mitigates`         | CDW    | 0..*  | The measure addresses this condition.             |
| CDC    | `reducesExposureIn` | CDRS   | 0..*  | The measure directly addresses the situation.     |
| CDIR   | `respondsTo`        | CDRS   | 1..*  | The response applies to this situation.           |
| CDIR   | `mayLimit`          | CDI    | 0..*  | The response could limit this harm.               |

Additional rules:

- A reviewed profile is associated with at least one activity **or** context. A reviewed
  countermeasure mitigates a weakness **or** reduces exposure in a scenario;
  both routes can coexist. Applications decide separately whether to use
  profile associations to suggest questions.
- `involvesAsset` has one meaning for both activities and scenarios. Its
  source may be either class; using it does not make a record both.
- Record each assertion once. Compute reverse lookups from the graph. Do not
  treat a path as a new assertion: a measure addressing a weakness is a
  **candidate** for related scenarios, not necessarily suitable for every one.
- A missing optional link means no assertion. An actor and a pattern in the
  same scenario do not establish that the actor used that pattern. If the
  distinction matters, describe separate situations and cite evidence.
- Missing coverage is worth reporting. A weakness without a known remedy is
  valid knowledge; do not invent a measure to make validation pass.
- Validate target classes and reject duplicate identifiers. In a complete
  release, reject dangling links. In a partial export, declare dependencies
  and resolve them before checking completeness. In drafts, flag missing
  required links for review rather than inventing placeholder entities.

## Record identity and evidence

Use a stable local identifier such as `CDA-007`, one catalog class, a
language-tagged preferred label and description, sources, and review status.
Keep existing identifiers through spelling changes and translations. Never
reuse a retired identifier. For a change of meaning, retain the historical
record and document replacement links. The permanent namespace, serialization,
and versioning policy require a separate decision.

For example, `CDA-007` can have an `es` label *Correo y cuentas vinculadas*
and a proposed `en` translation *Email and linked accounts*. A translation
needs its own source revision and review status; it does not create a new
asset. Keep the original language of evidence independent of label language.

For each relationship, record which source and revision support it and
whether it is transcribed or proposed by an editor. Distinguish verification
of a mapping from review of the underlying security advice. A source file
can establish that a link exists without proving that a measure is effective.

Scenario descriptions should explain who might be affected and how. Describe
groups without identifying individuals. Store personal answers, resources,
support contacts, likelihood, severity, and calculated scores outside the
public graph. A user's choice of profile never asserts their circumstances.

## Worked examples and acceptance checks

These examples reference the CyberPapayas working catalogs, not a CDDC
release. Legacy scenario keys below are scoped to the source application.
No new permanent identifiers are assigned here.

### 1. A request from an impersonated contact

The source `CDW-020` lists `CDA-007`, `CDC-006`, and `correo-suplantacion`.
The source scenario names the email asset. Normalize those links as:

```text
scenario:correo-suplantacion  involvesAsset  CDA-007
scenario:correo-suplantacion  hasWeakness    CDW-020
CDW-020                      affects        CDA-007
CDC-006                      mitigates      CDW-020
```

**Check:** a query starting at the scenario finds `CDC-006` through the
weakness. It must not report a direct `reducesExposureIn` assertion. Loss
of account access and exposure of contacts are candidate impacts to review.

### 2. Profiling through communication metadata

`mensajes-perfilamiento` names `CDC-026` directly. No source weakness lists
this scenario. Preserve `CDC-026 reducesExposureIn scenario:mensajes-perfilamiento`.

**Check:** a coverage report finds this measure even without a weakness.
Do not assume missing encryption: relationships between people can be
inferred even when message content is encrypted.

### 3. Accidental loss of a recording

The base scenario `material` and `CDW-013` refer to `CDA-012`; `CDC-021`
addresses `CDW-013`. Proposed classification for review:

| Scenario link   | Proposed value                                                   |
| --------------- | ---------------------------------------------------------------- |
| `involvesAsset` | `CDA-012`                                                        |
| `hasThreat`     | Loss of the only recording after device failure                  |
| `mayCause`      | Loss of irreplaceable testimony for the interviewee and reporter |
| `hasWeakness`   | `CDW-013`                                                        |

**Check:** once the threat and impact are reviewed and resolved, this
scenario can be complete without a threat actor or attack pattern. A link
from `CDC-021` to an impact using `mitigates` must fail: its target must be
a weakness.

## Migration and alternatives

Keep direct actor-to-pattern and threat-to-asset links out of the model.
An actor and a pattern appearing in the same scenario are not evidence of
attribution. To find assets at risk from a threat, retrieve the scenarios
that mention the threat and inspect the assets at stake in each. Preserve
scenario identity: two situations can involve the same asset and threat
but receive different assessments. When a scenario lists multiple assets
and threats, do not assume every combination applies.

The pilot should preserve `cdw.json` → `assetIds` in the same direction,
reverse `controlIds` into `CDC mitigates CDW`, and reverse `scenarioIds`
into `CDRS hasWeakness CDW`. Resolve legacy `activo` values through the CDA
key mapping. Treat `escenarios.json` → `cdc` as direct scenario coverage.
The separate `control` value is a questionnaire key, not a CDC identifier.
Resolve actor positions against the matching source revision before assigning
stable IDs. Never equate a base scenario and an asset because they share a key.

An asset-only model would collapse different situations involving the same
phone. Requiring a weakness for every measure would lose direct scenario
coverage. Maintaining duplicate links in each catalog would risk disagreement
when one side changes. The proposed model instead requires consumers to
support reverse lookups and distinguish direct from indirect coverage.

There is no stable CDDC release to migrate. Before import, pin source
revisions, verify redistribution rights, and compare the original and
transformed relationships. Existing applications can retain their own
keys through a mapping table.

## Questions for public review

1. Should a reviewed scenario always require an explicit impact, even when
   the consequence is sensitive or uncertain?
2. Can the proposed actor categories describe behavior without implying that
   someone is dangerous solely because of their role or relationship?
3. When one scenario has multiple impacts, do we need a structured way to
   distinguish who experiences each one, beyond the scenario description?
