# Run the MVP 1 contract checks

The [reviewed contract](../ARCHITECTURE.md#reviewed-mvp-1-conventions)
defines the pilot. Run the following from the repository root in PowerShell
with CPython 3.14 (verified with 3.14.5).

## Prepare an isolated environment

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r pilot/requirements.txt
```

Installation needs access to the package index or a local mirror.
The [requirements file](../pilot/requirements.txt) pins direct and
transitive dependencies. Installation and validation use the project
interpreter without shell activation.

## Validate offline

```powershell
.\.venv\Scripts\python.exe pilot/validate.py
```

The command also checks the [draft catalogs](../pilot/catalogs/README.md)
against the archive in a separate graph. It exits zero when all tests pass.
It loads [fictional fixtures](../pilot/fixtures/) from disk, validates
compact records and checks IDs across files before RDF expansion. The
validator resolves the approved relative context against each file and
supplies its local contents to RDFLib. pySHACL checks the combined
graph with inference disabled. The runner blocks socket connections and
DNS lookups throughout the suite.

The schema uses the custom property-name format `bcp47`. The Python
format checker uses a bundled snapshot of the IANA Language Subtag
Registry (File-Date 2026-11-30) and the registered extension singletons
`t` and `u`. It checks tag validity at the BCP 47 level. Interpretation
of extension-specific preferences belongs to the consumer.
[Registry source](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry)
and [IANA registry licensing](https://www.iana.org/help/licensing-terms).
