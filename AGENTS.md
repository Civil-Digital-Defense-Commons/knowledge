# Working in CDDC Knowledge

## Scope before execution

- Read [ARCHITECTURE.md](ARCHITECTURE.md) before pilot or catalog work.
  Respect its review gates even when a task is ready. A request to resume
  is not approval of a pending decision.
- Work in this repository only. No consumer UI, prototypes, local web
  servers, or deployment here. Use JSON-LD for data and Markdown only in
  `proposals/`. Ask before changing the contract or crossing repositories.
- Stop at a review gate, state the open question, and wait. Do not mark
  the task complete to unlock dependent work. Before completion record
  deliverables, checks run, results and any required approval in Beans.

- Search for the relevant terms or IDs first. Read only the sections needed
  for the change. Reuse context already available unless the file changed.
- Use English for canonical technical terms and specifications. Preserve
  original languages, translations, accents, and source references. Respond
  to contributors in their preferred language when possible.
- Keep changes focused. Preserve unrelated work. Do not commit, push, publish,
  create releases, or change repository settings without an explicit request.
- Treat governance, licensing, identifier changes, and new catalogs as
  proposals until reviewed. Never claim community approval or human review
  without a recorded decision.
- Verify rights and provenance before importing data. The repository's CC0
  dedication does not automatically cover external contributions or sources.
  Do not assume permission to copy from another repository.
- Never include personal diagnostic answers, secrets, or identifying incident
  details. Use fictional examples. Do not invent sources or contributors.
- Preserve stable identifiers and existing relationships. Do not silently
  renumber, reuse, or infer links. Separate proposed mappings from verified data.
- Keep knowledge independent of a particular application. Prefer open formats
  and reproducible validation. Do not introduce dependencies for prose edits.
- For documentation, check relative links, terminology, and the diff. For data
  changes, run available schema and graph checks and report missing validation.
  This founding repository has no build or test command yet.

## Session continuity

- OpenCode agents can use MemSearch for background on proposals. From the
  repository root, refresh with `memsearch index proposals --provider onnx`
  and find passages with `memsearch search "query" --provider onnx`.
  Read the cited source
  and check Beans for current status and review decisions.

- When resuming work, read [HANDOFF.md](HANDOFF.md), check `git status`,
  then `beans list -s in-progress`. If none apply, use `beans list --ready`.
  Read only relevant tasks with `beans show <id>` and follow their links.
  Without the CLI, read `.beans/` Markdown and check blockers manually.
- Use Beans for operational status and dependencies. Before starting a task,
  check ownership and blockers, then `beans update <id> -s in-progress`.
  On pause, replace the task's progress, checks, blockers, and next action
  rather than appending chat logs. Mark verified work `completed`.
- After meaningful progress, refresh `HANDOFF.md` for humans in English.
  Replace stale text; keep it under 40 lines. Include the date, current
  focus, one next action, and a relative link to the relevant bean.
  Link to decisions and criteria; do not copy task lists or personal data.
  Check links after moving or archiving tasks.

## Modular documentation and context

- Give each document one purpose. Split independently maintained topics
  into focused files. Use a short index for a group of related documents;
  link each module back to its parent. Avoid empty scaffolding.
- Start at the closest relevant section. Follow its dependencies recursively
  only when needed to interpret a term, constraint, or decision. Track visited
  file and heading pairs to avoid cycles and repeated reads. Stop when the
  task has enough context. Navigation links do not require traversal.
- Make references traceable: use descriptive relative links to the canonical
  file and heading, not line numbers or references to a previous chat.
  For external evidence, include the source and revision when available.
- Before moving, renaming, or deleting a file, heading, or ID, find incoming
  references. Update affected links in the same change and verify targets,
  including anchors and filename case. Flag unresolved or conflicting sources
  instead of inventing missing context.

## Markdown and decisions

- Optimize for plain text in Neovim and VS Code. Aim for 80 columns in
  prose. Preserve URLs, identifiers, and code that cannot wrap safely.
- Use tables for short comparisons only. If a row exceeds 100 columns or
  needs sentences, use headings, short lists, or **Label:** value pairs.
  Use numbered lists for sequences. Avoid decorative padding and HTML breaks.
- Update one source per topic. Elsewhere, link to the relevant heading:
  - `README.md`: overview and design principles; `CHARTER.md`: commitments.
  - `GOVERNANCE.md`: decision process; `CONTRIBUTING.md`: how to contribute.
  - `ROADMAP.md`: milestones, priorities, acceptance checklists.
  - `ARCHITECTURE.md`: repository boundaries, data contract, review gates.
  - `proposals/domain-model.md`: concepts, relationships, design decisions.
- Check decision status before proposing changes. Update the existing entry
  in place. Preserve formal CDIP history and link superseding decisions.
  Do not copy decisions into new summaries, checkpoints, or agent rules.
- In replies, report the change, checks, and open questions briefly. Link
  to the source instead of repeating it unless asked for a full review.

## Design principles

- Apply the [design principles](README.md#design-principles). State the
  user's question in everyday language and the reuse case before adding
  a catalog or relationship.
- Treat available time, budget, and technical experience as application filters,
  never as catalogs or CDX records. Distinguish a measure's prerequisites from
  a person's resources. Do not invent costs, durations, or skill ratings.
- Use CDX for circumstances that characterize a risk scenario. Connect context
  to assets through scenarios, not by importing questionnaire selection rules.
- Split countermeasures when prerequisites, protection, or verification differ.
  Preserve source identifiers and mark proposed mappings for review. Do not
  imply that alternatives are cumulative or offer equal protection.
