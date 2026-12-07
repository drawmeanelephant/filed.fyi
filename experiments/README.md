# Experiments

`experiments/` is a bounded workbench for material that is not archive canon. It is not a scratch directory, a second intake queue, or a place to keep every intermediate artifact produced while thinking.

Two kinds of material belong here:

1. **Publication-support artifacts** — editable sources for interactive pieces published through `themes/cantilever/hosting/experiments/` and linked from canonical records.
2. **Bounded exchanges** — research, drafts, reviews, and intake decisions retained because they explain why particular canon was or was not filed.

## Lifecycle rules

Every experiment directory must have a README with:

- the date opened;
- a status: `active`, `completed`, `published`, or `abandoned`;
- the question or artifact purpose;
- the outcome once known.

Before an exchange is treated as complete:

- record what was intaken, rejected, or left unresolved;
- link the maintenance docket or canonical records when intake occurred;
- stop describing the exchange as live.

Do not commit raw agent returns merely because they exist. Keep them when they are cited as exchange evidence or are needed to audit an intake decision. Otherwise write the decision down and leave the raw material out of the repository.

Do not revise a completed exchange as though it were still live. If a rejected candidate is revived, open a new experiment or perform normal archive maintenance.

## Current inventory

| Directory | Status | Outcome / present use |
|---|---|---|
| `west-door/` | published | Editable Decker source for the playable companion linked from `content/lorelog/LLG-0943-WEST-DOOR-KEEPER.md`. |
| `key-custody/` | published | Editable Decker source for the interactive Form 7-K linked from `content/reference/fref-0947-kcl.md`. |
| `seal-register/` | published | Editable Decker source for the interactive Form 17-B linked from `content/reference/fref-0946-seal.md`. |
| `institutional-seams/` | completed | Exchange evidence for maintenance `0.1.00311.institutional-seams-intake`; fifteen greenfield records were filed. Drafts, reviews, and fridge candidates are evidence, not active workspaces. |
| `concept-collisions-six-agents/` | completed | Exchange evidence for maintenance `0.1.00313.collision-intake`; two lorelog records and two limerick companions were filed. Farr's Crossroads remains unresolved but inactive. |

The published HTML exports live under `themes/cantilever/hosting/experiments/` because that directory is the static publication surface. Their presence alone does not make anything under `experiments/` canon.
