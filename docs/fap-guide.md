# FAP application guide

One maintainer, one reading, one decision. This guide is the whole review process. Leave an application unopened if you do not wish to decide: there is no response clock and no queue.

## Decide in three steps

1. **Read the application.** Use the citation name (pseudonyms are fine), the public evidence, the contribution account, and any optional continuity context. Open enough evidence to establish that the account is accurate and the contribution is real. One judgment is sufficient; do not seek corroborating reviewers.
2. **Reply with the decision.** Accept at a tier with a short reason, or decline with a short reason using the wording below. A conflict needs no panel: decline to decide or leave the application untouched. A declined applicant may ask once for clarification or apply again with materially new evidence; neither creates a tracked appeal.
3. **If accepted, add one roster line.** Enter the citation name, tier, appointment year, and application link on the charter roster. That is the only acceptance work. The ambassador handles onboarding through the [public self-service onboarding document](https://github.com/drawmeanelephant/filed.fyi/blob/main/docs/fap-onboarding.md); no welcome call, assignment, check-in, or follow-up is required.

## Criteria

These are considerations, not scores. There are no points, thresholds, quotas, or reviewer rubrics.

- **Archival care:** Is the work accurate, careful, and respectful of the archive's voice and structure?
- **Usefulness:** Does it help people find, understand, trust, or maintain the work?
- **Judgment:** Does the applicant make sound choices about what to preserve, correct, explain, or leave alone?
- **Stewardship:** Does the contribution help others rather than merely draw attention to the applicant?
- **Continuity:** Is there useful contribution over time, or a clear basis for the requested tier's duration and reach?

A small contribution can merit Fellow. Recognition is not a reward for volume, popularity, employment, seniority, or promised future labor.

## Tier distinctions

| Tier | Choose it when the evidence shows |
|---|---|
| **Fellow** | Careful, useful contribution to the archive or its readers. |
| **Senior Fellow** | Sustained contribution, including helping others use, understand, or maintain the work. |
| **Distinguished Fellow** | Exceptional, enduring contribution whose value extends across collections or communities of readers. |

All tiers confer identical access, permissions, support, benefits, and obligations: none beyond truthful affiliation. A tier is a citation, not authority. If uncertain between tiers, choose the lower one and say why in one sentence.

## Decision wording

**Accept as Fellow / Senior Fellow / Distinguished Fellow:**

> Appointed **[tier]**, with thanks. The public evidence shows [one specific contribution and its value]. Your citation will read **[citation name] — [tier], appointed [YYYY]**. Tiers are honorific; all have the same access and no assigned duties. The [public onboarding document](https://github.com/drawmeanelephant/filed.fyi/blob/main/docs/fap-onboarding.md) explains the certificate, marks, affiliation wording, and withdrawal or emeritus status. No renewal or activity confirmation is required.

**Decline:**

> Thank you for applying. On the present evidence, I cannot make an appointment at this time. The application does not yet show [brief factual reason tied to the criteria, such as insufficient verifiable evidence of the described contribution]. You may ask once for clarification or apply again with materially new public evidence. No waitlist entry or further review is pending.

Keep the reason factual and specific. Do not promise future acceptance, assign work, or invent a score.

## Roster entry

Make exactly one edit to the current roster in `content/reference/fref-0955-fap.md`:

```markdown
- [citation name] — [Fellow | Senior Fellow | Distinguished Fellow], appointed [YYYY]. [Application](ISSUE_URL)
```

Replace every placeholder with the public application's details. While the current roster is empty, replace `No appointments entered.` with the first line. Preserve the pseudonym exactly; add no legal name, contact details, evidence inventory, or notes field. Do not maintain an application index, spreadsheet, calendar, or tracking database.

## Withdrawal, emeritus, and removal

- **Withdrawal:** Make one roster edit and no exit interview or confirmation cycle. In the same withdrawal message, the ambassador chooses either:
  - **Preservation:** If they ask to preserve the historical citation, move the current line to the emeritus roll, preserving tier and appointment year, with `withdrawn [YYYY]`.
  - **Omission:** If they ask for omission, remove the current line and leave no emeritus entry or further notation.
- **Emeritus:** Emeritus status records past affiliation only. It confers no current honorific, mark, or privilege, and creates no duty to return or participate. An entry may be added only when requested, using the ratified form below; the empty-roll text is `No emeritus entries.`:

  ```markdown
  - [citation name] — [Fellow | Senior Fellow | Distinguished Fellow], appointed [YYYY]; withdrawn [YYYY].
  ```

- **Removal:** Remove an entry only for a documented conduct or accuracy reason. State the factual basis in the issue or another existing public record and, where practical, allow one chance to respond. A removed entry may be preserved on the emeritus roll when the historical citation remains accurate, using the same format with a factual `removed [YYYY]` note instead of `withdrawn [YYYY]`. No committee, hearing, appeal board, or recurring audit.

## No recurring work

There are no renewals, annual confirmations, response deadlines, activity quotas, events, reports, check-ins, content assignments, community-management duties, or scheduled roster audits. The Registry of the Open Margin, the Clerk of the Unpaid Seal, and similar offices are literary material only. They are not staffed, have no queue, and assign no work. The maintainer may decide an application when desired and nothing else.
