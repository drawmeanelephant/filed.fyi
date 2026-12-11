---
title: "Foundling Record Intake"
id: reference/FREF-0943-FRI
parent: reference
status: published
tags: ["reference", "foundling-intake", "form-19-f", "orphan-records", "housekeeping"]
relations: [relates_to=mascots/M-0257, relates_to=mascots/M-0237, relates_to=mascots/M-0223, relates_to=lorelog/LLG-0329-OIR, relates_to=lorelog/LLG-0325-ORT, relates_to=haikus/HAI-FREF-0943-FRI, relates_to=limericks/LIM-FREF-0943-FRI]
---

# Foundling Record Intake

Form 19-F is completed for every record that arrives, or is discovered, without a verifiable parent. The form does not find parents. It describes the shape of the absence so the record may be fostered into a collection that will not ask.

Recent intake, abridged:

| ID | Item | Disposition |
|---|---|---|
| FND-0114 | Agenda for a meeting that precedes the committee's founding | Fostered |
| FND-0115 | Half a ledger, lower half | Adopted-by-Collection |
| FND-0116 | Certificate of completion, blank in every field | Awaiting-Parent |
| FND-0117 | Index card describing a second index card | Self-Declared-Orphan |
| FND-0118 | Map with legend but no territory | Awaiting-Parent |
| FND-0119 | Form 19-F, completed in advance for itself | Recursive |
| FND-0120 | Envelope containing only the address it was sent to | Fostered |
| FND-0121 | Verse fragment citing an aphorism that does not exist | Under-Review |

Controlled dispositions: `Fostered`, `Adopted-by-Collection`, `Awaiting-Parent`, `Self-Declared-Orphan`, `Under-Review`, `Recursive`.

The form records arrival, not abandonment. A foundling's lack of parent is a custody condition; the desk does not rule on whether the parent was lost, withheld, or never written.

## Form 19-F Fields

- **Foundling ID** — assigned at intake. The FND series does not reuse numbers, even for records that deserve it.
- **Description of item** — what the item is, in the clerk's hand. The item's own account is taken separately and filed as hearsay.
- **Parent claimed? Y/N** — if Y, the claimant is referred to paternity verification on Form 12-A, which the desk has been told is frozen. The referral is made anyway.
- **Last known shelf** — where the record insists it belongs. Insistence is noted, not honored.
- **Symmetry observed** — whether the record sits plausibly beside its neighbors; assessed per `mascots/M-0257`.
- **Disposition** — per the controlled vocabulary above.
- **Intake officer** — the clerk who found it. Finding is a form of parenting the archive declines to formalize.

## Filing Rules

1. One form per foundling. Bundles are separated at intake; they arrived together but must want parents individually.
2. `Self-Declared-Orphan` requires the record's signature. Records that cannot sign are signed for by the Placeholder Witness ([[mascots/M-0223]]).
3. A record that finds its parent is not removed from the series. It is given a second birthday.
4. Unclaimed foundlings approaching the retention threshold are processed per `lorelog/LLG-0325-ORT`, which certifies them as low-maintenance assets; see `lorelog/LLG-0329-OIR` for what that means.

## Living Document Protocol

- The FND series is append-only and interleaved with the collection it describes.
- Form 19-F is itself reviewed quarterly for parentage. Its parent has not been located.

> **Index Mourner, beside FND-0118:** *The map is complete. Every pointer resolves. The territory is wherever it went. I grieve the pointing, which was flawless.*

<!-- filed-cooklang
title: Foundling Under a Clean Cloth
id: foundling-under-a-clean-cloth
preparation: 8 minutes, estimated
yield: 1 described and provisionally placed foundling
-->
```cooklang
Separate @foundling record{1} from any bundle and place on a #clean intake desk{}. Give it @Form 19-F{1} and a fresh foundling number; do not reuse one.

Describe the item in the clerk's hand. Take its own account separately. Note the last shelf it claims and whether it sits plausibly beside its neighbors; neither fact establishes a parent.

Choose a permitted disposition and place the record with a collection that can care for it. Review parentage after ~{3%months} as a suggested interval; the form's own review is quarterly.

> If a parent is later found, keep the foundling entry and give the record a second birthday. The cloth is for dust, not concealment.
```

## Related

- [[mascots/M-0257|Orphan Symmetry]] — certifies the arrangement, not the abandonment
- `mascots/M-0237` — mourns the pointers that outlive the pointed-at
- `mascots/M-0223` — signature of convenience for the unsigned
- `lorelog/LLG-0329-OIR` — orphan reinterpretation doctrine
- `lorelog/LLG-0325-ORT` — retention threshold governing unclaimed foundlings
- [[haikus/HAI-FREF-0943-FRI|Haiku: Foundlings on a Clean Cloth]]
- [[limericks/LIM-FREF-0943-FRI|Both Birthdays]] — a companion limerick
