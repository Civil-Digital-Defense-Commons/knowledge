---
# knowledge-21ii
title: Implement and verify the reviewed RDF contract
status: in-progress
type: task
priority: normal
tags:
    - mvp1
created_at: 2026-12-22T04:22:53Z
updated_at: 2026-12-22T04:38:16Z
blocked_by:
    - knowledge-9o3k
---

Scope: knowledge only.
Follow [architecture](../ARCHITECTURE.md).
Implement only the approved local context, vocabulary, JSON Schema and SHACL rules.
Check JSON-LD expansion and demonstrate valid and invalid examples with reproducible commands.
Ask before adding tooling or resolving any unapproved choice.

Draft artifacts are in ../pilot/contexts, vocabulary, schemas and shapes. All four parsed as JSON in PowerShell. RDF expansion, cross-catalog duplicate detection and positive/negative conformance runs are pending. Next action: contributor selects the offline validation stack before tooling is added.
