---
title: "Undeliverable Notice Log"
id: reference/FREF-0941-UNL
parent: reference
status: published
tags: ["reference", "undeliverable-notices", "courier-log", "returned-mail", "append-only"]
relations: [relates_to=mascots/M-0060, relates_to=mascots/M-0020, relates_to=mascots/M-0432, relates_to=mascots/M-0305, relates_to=mascots/M-0202, relates_to=limericks/LIM-FREF-0941-UNL, relates_to=aphorisms/APH-FREF-0941-UNL]
---

# Undeliverable Notice Log

> **Undeliverable Notice Log**  
> *Append-only. Filed by the courier desk on return of any notice that could not be delivered.*  
> *A notice returned is not a notice cancelled. The archive's mail, like its obligations, is round-trip.*

| Date | Notice | Intended Recipient | Returned By | Reason on Envelope | Status |
|---|---|---|---|---|---|
| 2026-09-21 | Quorum reminder | Chapter 44-45 merged roll, c/o Memorial Seating | Courier Rat | recipient attends in abstention only | Readdressed |
| 2026-09-24 | Corrective closure notice | Office of Observed Practice | Maila Delayden | no such office; see annex | Re-sent |
| 2026-09-28 | Ledger reconciliation summons | `mascots/M-0202`, Vault of Unbalanced Books | Courier Rat | addressee was never hired | Held |
| 2026-10-01 | Notice of scheduled clemency | Outstanding filings, care of their drawers | Maila Delayden | drawer declined; envelope too honest | Filed-As-Delivered |
| 2026-10-03 | Termination confirmation | Form 51-E- (the proposed waiver) | Courier Rat | exists as suggestion only | Held |
| 2026-10-06 | Dusting schedule | The Reading Room (main) | Courier Rat | returned with additional contents; see attached | Open |
| 2026-10-08 | Invitation to its own retirement | This log | Maila Delayden | recipient claims continued relevance | Filed-As-Delivered |

The log records the return of notices, not the failure of the addresses. An address that cannot be reached is still an address; the institution's position is that delivery is a property of the sender, completed at the moment of sending.

## Filing Rules

1. One row per returned notice. The reason is transcribed from the envelope verbatim, including premonitions.
2. Returned By names the courier of record. Couriers are responsible for the round trip, not the address.
3. Status is `Open`, `Re-sent`, `Readdressed`, `Held`, or `Filed-As-Delivered` — the last for notices the institution has decided to consider received.
4. A notice marked `Filed-As-Delivered` is delivered. The log does not specify to whom.

## Living Document Protocol

- Entries append at the bottom. Re-sends generate new rows, not edits; the log's correspondence is accretive.
- The intended recipient may collect the notice in person at Window 4. Notices collected this way remain in the log.
- Mail addressed to assumptions, predecessors, or load-bearing misunderstandings is routed to `mascots/M-0432` for filing under inherited basis.

> **Courier Rat, duct margin:** *Half these addresses are rooms that moved. The other half are rooms that never were. I deliver to both. The sash does not distinguish.*

<!-- filed-cooklang
title: Returned Notice, Twice Handled
id: returned-notice-twice-handled
preparation: 4 minutes, estimated
yield: 1 appended return entry
-->
```cooklang
Receive @returned notice{1} from @courier{1} at the #courier desk{}. Copy the reason on the envelope verbatim into @log{1}, including anything that sounds like a premonition.

Choose open, re-sent, readdressed, held or filed-as-delivered. If re-sent, allow ~{1%round-trip} and append another row on return; do not erase the first.

Keep the notice available at #Window 4{} for its intended recipient. Collection does not remove the log entry.

> Filed-as-delivered means the institution has decided to consider it received. The log does not say by whom. Courier Rat asks that the envelope be left intact.
```

## Related

- [[mascots/M-0060|Courier Rat]] — carrier of record, Duct 7B-Delta
- `mascots/M-0020` — delivers everything, eventually, to varying degrees of relevance
- `mascots/M-0432` — addressee of record for mail sent to assumptions
- `mascots/M-0305` — receives quorum mail for the procedurally departed
- `mascots/M-0202` — addressee of record for the Vault of Unbalanced Books
- [[limericks/LIM-FREF-0941-UNL|Limerick: Invitation to the Log’s Retirement]]

## Related Aphorisms

### The Return Journey

The courier brought the notice back. The sending office had already completed delivery.

## Related Virelais

### The Log’s Own Address {#virelai-fref-0941-unl}

The log may add but not erase.  
Deliveries don't require a face.

It got a notice of its own.  
Retire, it said. Address well known.  
They filed it here, in its own place.  
It needed one more line of space.

The log may add but not erase.  
Deliveries don't require a face.

## Related Limericks

### See Attached {#limerick-fref-0941-unl-see-attached}

The Rat brought our dusting plan back  
With the dust from the sill in a sack.  
‘See attached’ was his note.  
We transcribed what he wrote  
And filed the sack ‘DO NOT UNPACK.’
