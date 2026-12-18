# Governance

**Interim process · Open for community review**

This document describes how to make and review decisions while the community
forms. It does not imply that a governing council or a vote has already taken
place.

## Who participates?

- **Contributors** propose changes, bring community experience, translate,
  research, and correct mistakes. No technical credential is required.
- **Reviewers** check evidence, language, safety, and technical consistency.
  Anyone may review a proposal. Explain relevant conflicts of interest.
- **Maintainers** have repository access to merge changes and prepare releases.
  They are responsible for applying this process and documenting decisions.
  Administrative access does not confer exclusive rights over the knowledge.

During the founding period, the repository administrators act as interim
maintainers. Record appointments, departures, and changes in authority
through public decisions, using the participants' chosen public identities.

## From a suggestion to a decision

1. Open an issue or pull request following [CONTRIBUTING.md](CONTRIBUTING.md).
   Link prior discussions and describe who could be affected.
2. Invite review from people affected by the change and people familiar with
   the topic. Summarize comments made in other languages when needed.
3. Resolve objections through discussion. Record remaining disagreements
   rather than treating silence as agreement.
4. A maintainer records **accepted**, **deferred**, or **declined**, the
   reasons, date, reviewers, and links to the change or follow-up. For
   substantial decisions, commit the summary to Git with the proposal.
5. Anyone may request reconsideration by linking the decision and explaining
   what was missed. Seek a different reviewer where possible.

## Level of review

| Change | Review before acceptance |
|---|---|
| Typo, formatting, or broken link with no change of meaning | A maintainer may merge directly. |
| Knowledge claim, relationship, recommendation, or translation | A reviewer other than the author checks the change and records the result. Unreviewed work stays visibly marked as draft. |
| New catalog, change of meaning, or incompatible data format | Use a public improvement proposal, allow at least 14 calendar days for comment, and obtain an independent review. |
| Charter, governance, licensing policy, or transfer of control | Use a public improvement proposal, allow at least 30 calendar days for comment, and obtain explicit agreement from at least two non-conflicted maintainers. |

These are minimum review periods, not automatic approval deadlines. If the
required reviewers are unavailable or a substantive objection remains
unresolved, defer the decision and document what would unblock it. A sole
maintainer may invite and appoint additional maintainers through a public
proposal with their consent and independent review. A sole maintainer cannot
change the licensing policy through this process.

## Civil Digital Improvement Proposals (CDIPs)

For a substantial change, discuss the scope in an issue first. A maintainer
assigns the next unused number. Submit `proposals/CDIP-NNNN.md` with:

- title, status, date, and discussion link;
- problem, affected communities, and proposed change;
- alternatives, evidence, risks, and compatibility with existing releases;
- review deadline, feedback, decision, rationale, and any dissent.

A new proposal may supersede an earlier one. Preserve the earlier decision
and link the two. No proposal can revoke CC0 for previously dedicated work.

## Gatherings, forums, and community conferences

Choose a facilitator and a note-taker. Explain what will become public before
collecting feedback. Publish a non-identifying summary in Git with the
question, options, arguments, disagreements, and suggested next steps.
Link it to the relevant issue or CDIP. People who could not attend must have
an opportunity to respond before a decision is made. Attendance is never a
condition for participation.

## Continuity and urgent corrections

Aim for at least two active maintainers with independent access. Before a
handover, document outstanding proposals, release procedures, and where to
find preserved copies. Transfer access securely; never put credentials in Git.
If the project becomes inactive, anyone may continue from a public copy.

A maintainer may immediately withdraw guidance that risks harm or restrict
access to exposed personal information. Record a safe explanation and request
independent follow-up review. Do not reproduce sensitive details in the log.
