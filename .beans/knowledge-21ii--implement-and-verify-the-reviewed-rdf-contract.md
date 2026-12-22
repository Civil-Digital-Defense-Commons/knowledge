---
# knowledge-21ii
title: Implement and verify the reviewed RDF contract
status: completed
type: task
priority: normal
tags:
    - mvp1
created_at: 2026-12-22T04:22:53Z
updated_at: 2026-12-22T04:46:37Z
blocked_by:
    - knowledge-9o3k
---

The contributor approved isolated Python with jsonschema, RDFLib and
pySHACL. Implemented the [reviewed contract](../ARCHITECTURE.md#reviewed-mvp-1-conventions)
and [offline validation procedure](../proposals/pilot-validation.md).
Tested the working tree based on 88bb576 with CPython 3.14.5.

Evidence: .\.venv\Scripts\python.exe pilot/validate.py exited 0
(16 tests). Four synthetic files exercise eight nodes and twelve directed
links. Independent invalid cases covered identifiers, language maps,
cardinality, graph types, duplicate records, references and context
resolution. Inference was disabled and the runner blocked network calls.
RDFLib emitted an internal ConjunctiveGraph deprecation warning.
The venv pip check reported no broken requirements.
Pause for implementation review before catalog population.
