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
