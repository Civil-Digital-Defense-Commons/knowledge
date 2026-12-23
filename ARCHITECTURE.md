# Knowledge architecture

This is the working contract for the pilot. It does not announce a stable
vocabulary, an approved standard, or a published package.

## Ownership

- **CDDC Knowledge** maintains reusable definitions, relationships, evidence,
  translations, validation rules and versioned data distributions.
  `proposals/` holds Markdown proposals only. Executable validation tools
  belong with the data, not in a proposal.
- **CyberPapayas** owns the [diagnostic flow](https://github.com/CyberPapayas/cyberpapayas.github.io/blob/main/docs/diagnostic-flow.md),
  Astro pages, forms, scoring, filters, visualizations and GitHub Pages
  deployment. Other consumers have the same access to the public data.
- Dependencies go from consumers to a specific knowledge release.
  Knowledge must work without an adjacent website checkout. Keep personal
  answers, application state and UI selection logic in the consumer.

## MVP 1 scope

The pilot answers one question: **which potential interaction routes are
documented for the assets associated with a profile's activities?** This
section governs the pilot even where the wider domain draft discusses
other possibilities.

Use exactly four domain types and three directed relationships:

```text
CDP  --associatedWithActivity------> CDAC
CDAC --involvesAsset---------------> CDA
CDA  --potentiallyExposedThrough---> CDAV
```

For this pilot, a Civil Digital Attack Vector (CDAV) is a channel or means
of interaction through which a threat could affect an asset. Classify the
interaction, not the brand. See the [channel examples](pilot/catalogs/README.md#channel-examples).

Each attack vector (CDAV) is a reusable concept with its own provisional
`@id` and explicit `@type`. Link to it by ID. A route such as physical
access can apply to several assets. A linked pair means possible relevance,
not confirmed exposure. A missing pair means unknown.

### Direct exposure only

Use `potentiallyExposedThrough` only when the interaction itself can reach
the asset under consideration. If another asset, decision or action must
intervene, represent each step explicitly before deriving an indirect path.
Never store the shortcut as a direct link. This predicate is not transitive.

For example, a chat can carry a payment request. Moving funds requires a
separate authorization. The request alone does not justify a direct link
from funds to instant messaging. The pilot cannot yet represent that
authorization step. Leave the pair unmapped until the path can be described.

Do not encode a vector in a scenario ID or substitute a threat for a vector.
Scenarios (CDRS), threats (CDT), weaknesses (CDW), other domain types,
personal assessments, scores and attack paths are outside this pilot.
Metadata such as labels and provenance is still allowed.

The direct asset–vector link is a pilot hypothesis. Whether CDAV eventually
becomes a standalone catalog or a controlled vocabulary remains open;
neither option changes the need for identifiable vector nodes here.

## Data contract

1. Edit catalog records and pilot fixtures in **JSON-LD 1.1** (`.jsonld`).
   RDF defines the meaning of the graph. Use explicit typed links and a
   shared, versioned context that can be resolved locally. Do not maintain
   a second graph in plain JSON or positional arrays.
2. Preserve existing IDs. Use clearly provisional identifiers for fictional
   examples. Follow the [domain proposal](proposals/domain-model.md) for
   working definitions; its unresolved questions are not settled by code.
3. Validate the compact document with JSON Schema. Expand JSON-LD into RDF
   and check relationships with SHACL. Check identifier uniqueness before
   RDF processing can merge duplicate records. Verify references, rights,
   language tags and review status before distribution.
4. Generate Turtle and any consumer-specific exports from the same graph.
   A proposed versioned package would bundle the data, context, vocabulary,
   validation rules, license and changelog. Consumers pin a version and
   adapt it locally. No package name, registry or release is implied.

### Reviewed MVP 1 conventions

Use the [archived source](archive/cyberpapayas/README.md) for the local
CDP, CDAC and CDA drafts. Keep fictional data in `pilot/fixtures/` for
tests only. Never merge fixtures and catalogs: their IDs overlap.
Use the provisional namespace
`https://example.invalid/mvp1/id/` for identifiers such as `CDP-001`,
`CDAC-001`, `CDA-001` and `CDAV-001`. Vocabulary terms use
`https://example.invalid/mvp1/terms/`. Keep original CyberPapayas
catalogs unchanged. The numeric suffix has at least three ASCII digits.

Keep the JSON-LD catalogs, versioned local context, RDF vocabulary,
JSON Schema and SHACL shapes in separate files. Define labels and
descriptions with JSON-LD language maps (`@container: @language`) and
provide English and Spanish entries. Additional BCP 47 languages are allowed.

All three relationships in [MVP 1 scope](#mvp-1-scope) support many-to-many
links. Each activity involves at least one asset. Check identifier uniqueness across catalogs before expansion.
Resolve every reference against the combined records and verify its target
type. Exercise multiple targets per source and shared targets across
sources without duplicating records.

## Decision and review boundaries

- Before implementing a new contract, present the proposed terms, namespace,
  example links, validation strategy and trade-offs to a human. Wait for
  explicit approval. Use provisional examples in the discussion.
- Record the review outcome on the task. Use the existing
  [CDIP process](GOVERNANCE.md) for durable architectural decisions,
  including alternatives, rationale and compatibility. Pilot permission
  does not replace community review.
- Obtain separate approval for tooling, permanent identifiers, package
  format, publication and consumer integration. If an unresolved choice
  blocks work, ask rather than inventing a fallback.
- At handoff, identify the artifact, revision, verification results and
  unresolved issues. Stop. Start consumer work only on explicit request
  in the consumer workspace under its own instructions.

See the [pilot acceptance criteria](ROADMAP.md#3-validate-the-data-contract).
