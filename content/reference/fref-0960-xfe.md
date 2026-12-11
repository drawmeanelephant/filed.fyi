---
title: "Series XFE Financing"
id: reference/FREF-0960-XFE
parent: reference
status: published
tags: ["reference", "capitalization", "financing", "workbook", "migration", "certification"]
relations: [relates_to=reference/FREF-0970-CAPWD, relates_to=reference/FREF-0980-FCOM, relates_to=reference/FREF-0820-IELS, relates_to=reference/FREF-0840-RWRR]
---

# Series XFE Financing

## Scope

Series XFE is the capitalization event required after the authoritative capitalization workbook has reached column XFD, the final column available in Excel.

The workbook contains 16,384 columns. Column XFD is occupied. The next event would require a column that the application does not provide. The institution has named the round after that missing column.

Subscription agreements have been executed. The investor funds are committed subject to closing conditions. No part of the commitment is revenue, cash on hand, or profit. It becomes equity only if the round closes.

## Blocking Certificate

The migration certificate used by the institution contains the following control:

> The successor capitalization system may be certified only after the final capitalization event in the authoritative workbook has been reconciled, initialled, and carried forward without omission.

The final capitalization event is Series XFE. It cannot be entered because no column remains. It cannot be carried forward because it has not been entered. The successor system cannot become authoritative because certification requires the authoritative workbook to be complete.

The capital is available in commitment form. The record is unavailable in application form.

## What Filled the Columns

The columns were not consumed by sixteen thousand independent funding rounds. Early rounds occupied one column each. Later rounds acquired tranches, conversion adjustments, option refreshes, warrant schedules, investor side letters, and annual ceremonial final closings. Each increment was recorded as a capitalization event because the workbook did not distinguish primary rounds from their administrative consequences.

Every event received a column. Every column reconciled to a document. The workbook became a complete record of capitalization and an incomplete description of capital.

## Boundary Tests

Series XFE is not insolvency. The institution can meet its present obligations from existing resources.

Series XFE is not illiquidity in the simple sense. Existing cash remains in bank accounts. Committed subscription funds are not available merely because investors have signed; they are not institutional cash before closing.

Series XFE is not valuation difficulty. The parties agree on the valuation. Agreement does not create a column.

Series XFE is not failed fundraising. The round has been obtained. The failure is that the institution can no longer admit the evidence of having obtained it.

## Required Entries

A Series XFE file must preserve:

| Field | Required entry |
|---|---|
| Authoritative workbook | filename, custodian, application version |
| Final occupied column | XFD and the event recorded there |
| Pending event | legal name, amount committed, closing conditions |
| Certification rule | text requiring entry before migration |
| Cash distinction | existing cash, committed capital, and revenue shown separately |
| Successor system | whether it can hold the event before certification |
| Waiver authority | who may amend the certificate, if anyone |

Minimum caution note:

> Capitalization event pending. Authoritative workbook at column capacity.

Minimum archive note:

> Migration blocked by recording requirement.

## Administrative Effect

The migration project remains operationally ready. Its test ledger balances. Its import routines pass. It remains unauthorized because the authority it would replace has not finished being correct.

This is a stricter form of [[reference/FREF-0840-RWRR|Replacement Without Release]]. The replacement does not merely inherit the old burden. The old record must certify its own insufficiency before the replacement may begin.

## Review Questions

1. Is the missing resource money, permission, or a column?
2. Which document made the workbook authoritative?
3. Who benefits from treating the certification rule as neutral?
4. Can the certificate be amended without pretending that Series XFE has already occurred?
5. If the migration proceeds without certification, which record becomes false first?

## Restricted Vocabulary

**Cash**
: money presently held or controlled by the institution. Signed subscription commitments are excluded until closing.

**Revenue**
: consideration earned through goods or services. Capital contributions are excluded.

**Final round**
: a round described as final. The description does not restrict further rounds.

**Migration complete**
: prohibited unless the certification control has been satisfied or formally amended.

## Related

- [[reference/FREF-0970-CAPWD|Inherited Capitalization Workbook]]
- [[reference/FREF-0980-FCOM|Financing Committee Delegated Authority]]
- [[reference/FREF-0820-IELS|Institutional Explanation Layer]]
- [[reference/FREF-0840-RWRR|Replacement Without Release]]

## Related Virelais

### One Final Entry {#virelai-fref-0960-xfe}

One final entry, then we’re through.  
The old book must approve the new.

The test book balances to the cent.  
The signed subscriptions have been sent.  
I ruled a column in pencil too.  
The book won’t take what the pencil drew.

One final entry, then we’re through.  
The old book must approve the new.

## Related Limericks

### Beyond the Last Column {#beyond-the-last-column}

The next round was ready to go.  
The old book must tell the new so.  
I wrote past the edge  
To initial the pledge.  
My initials are on the desk, though.  
