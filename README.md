# Civil Digital Defense Commons

**Open knowledge for everyday digital self-defense.**

Civil Digital Defense Commons (CDDC) is a community project to help people
understand what they need to protect, what could go wrong, and what they can
do about it. We want anyone to be able to use, translate, check, and improve
that knowledge, independently of any particular website or application.

**Status: founding stage.** This repository contains the project's founding
documents. It does not yet publish a dataset or a stable vocabulary.

## What belongs here?

Consider someone who lends a friend an unlocked phone. The phone and email
account are **assets**. An inbox that opens without another check may be a
**weakness**. Someone using the inbox to reset another account's password is
a possible **risk scenario**. Requiring another check to open the inbox is one
possible **countermeasure**.

We want to describe these connections once so a community workshop, a
diagnostic tool, and a researcher can each use them in different ways.
CyberPapayas is the founding project and an intended first user.

## Design principles

**Start with the human experience, then model the domain.** Ask what
someone needs to understand, how they would describe it, and what decision
the answer supports. Choose the smallest model that answers that question.

**Model what is necessary, not everything that is possible.** Before adding a
catalog or a relationship, identify a real question it helps someone answer.

| If it describes… | Represent it as… | Example |
|---|---|---|
| A reusable concept with its own identity | Entity | A countermeasure |
| A characteristic of one entity | Attribute | Equipment needed to carry it out |
| An explicit connection between entities | Relationship | A measure mitigates a weakness |
| A person's preferences or available resources | Application filter | Available time, budget, or technical experience |
| A person's judgment about a situation | Assessment | Perceived severity |
| A conclusion derived from other facts | Inference | A candidate measure for a related scenario |

Keep the graph small enough for contributors to review. Record a relationship
once and compute reverse lookups. Split recommendations when their requirements,
protection, or verification steps differ enough to change someone's choice.
See the [authentication example](proposals/domain-model.md#choosing-a-countermeasure).

## Get involved

- [Pick up where we left off](HANDOFF.md). Work items live in [.beans/](.beans/)
  as Markdown files. Use [Beans](https://github.com/hmans/beans) to manage
  them from the repository root, or read them in any text editor.
- [Share a suggestion, correction, or translation](CONTRIBUTING.md). You can
  participate in your own language without writing code.
- [Read the charter](CHARTER.md) for our purpose and commitments.
- [See how decisions are made](GOVERNANCE.md), including how meetings feed
  into the public record.
- [Explore the proposed domain model](proposals/domain-model.md), including
  a relationship diagram and examples of deliberate and accidental harm.
- [Read the architecture](ARCHITECTURE.md) for the data contract and
  boundaries between the knowledge base and its consumers.
- [Follow the roadmap](ROADMAP.md) for the proposed catalogs and milestones.
- [Read the repository instructions](AGENTS.md) if you use a coding agent.

English is the reference language for specifications and identifiers.
Knowledge can originate in any language. We welcome translations and keep
the original sources visible.

## Reuse and credit

The [CyberPapayas archive](archive/cyberpapayas/README.md) preserves external
source files under their original terms, outside the dedication below.

We dedicate our original contributions to this repository under
[CC0 1.0 Universal](LICENSE). You may copy, adapt, redistribute, and use
them commercially without asking permission or providing attribution.
CC0 does not grant rights over third-party material, trademarks, or patents.

Credit is welcome, never a condition of reuse. A suggested citation is:

> Civil Digital Defense Commons contributors. *Knowledge*. [version or commit].
> https://github.com/Civil-Digital-Defense-Commons/knowledge

Replace the brackets with the revision you used. When adapting
the material, telling readers what changed helps them check your work.
