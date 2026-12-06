# Agent B — Measurement and Craft (raw return)

**Agent ID:** 14b867ec
**Status:** completed; read-only.

## Sources read

`rules.md`, `docs/lorewriting.md`, LLG-0945 (Controlled Deficiency), LLG-0946 (Sanatorium Quilt), LLG-0947 (Bellwood Plaque), LLG-0948 (Acknowledgment Card), LLG-0949 (Residue Certified), LLG-0950 (Continuous Tea), LLG-0942 (Midvale), LLG-0943 (West Door), LLG-0944 (Empty Chapel), LLG-0941 (Vest Quorum), LLG-0390-KCL, FREF-0949-CDR, FREF-0630-CWLV, FREF-0938-HCR, FREF-0937-SWM, FREF-0936-FKV, FREF-0650-PBC.

Domain: **county weights & measures / retail fuel dispenser inspection** — real instruments (5-gallon neck-graduated test measure, sight glass, drain time, ±6 in³ maintenance tolerance per NIST HB 44, red condemn tags, wire-and-lead seals, reinspection fees).

---

## (1) Three collisions

**A. Tolerance band × Form CD-4 (`content/reference/fref-0949-cdr.md`, lines 71–77).** FREF-0949's filing note: "The form measures whether maintenance can be shown as correction. It does not measure whether maintenance occurred." A ±6 in³ tolerance has the same shape: it measures whether error can be shown as compliance, not what was delivered. A pump at −5.9 in³ and a pump at −0.1 in³ produce the same seal. In Gantry Lane the cadence of correction was the artifact; here the direction of the error is the artifact, and the form cannot see direction.

**B. Within-tolerance aggregation × LLG-0948's arithmetic (`content/lorelog/LLG-0948-ACKNOWLEDGMENT-CARD.md`, lines 49–51, 80).** At Hallow Baths, eleven cards from one household became "eleven households supported." Weights & measures has the inverse: nine dispensers each legally shorting ~0.6% aggregate to roughly eleven thousand dollars a year retained from county consumers — and because each event is individually compliant, the annual report records 91.7% of devices accurate and zero consumer harm. Vest Quorum's dedup (LLG-0941, line 27: "400 identical responses stored as one") is the cousin: the sum of legal errors is an aggregate nobody's form is built to hold.

**C. Honest observation, wrong channel × LLG-0950's source field (`content/lorelog/LLG-0950-URN.md`, lines 22–26) and FREF-0936-FKV (line 31).** Pell's green lamp was a real observation that did not test the element; Form 23-K's table "does not record whether the kit has ever been needed." The sealer's prover reading is a real, correct, calibrated observation. It certifies the dispenser. It does not certify the exchange — and the only dispenser whose reading indicated generosity is the one that gets condemned.

---

## (2) The artifact (draft lorelog)

```markdown
# Within Tolerance at Farr's Crossroads Store

**Case Number:** LLG-0951-FARR-TOLERANCE

**Tradition field:** County Weights & Measures / Retail Fuel Device Inspection

**Misfiled under:** Consumer Protection, Enforcement Actions.

**Log sources:** Annual device test report, prover run sheets, condemnation tag stub, reinspection invoice, jobber work order, county compliance summary, Mrs. Farr's fuel ledger in pencil.

## Incident Record

The county sealer, R. Ost, tested twelve retail dispensers on 14 October using the office's five-gallon stainless test measure, serial PM-014, calibration current to March. Ambient 54°F. Product temperature 56°F. The measure was wetted, filled at low flow, and drained thirty seconds plus ten, per procedure.

Eleven devices passed. One did not.

Pump 3 at Farr's Crossroads Store, a 1971 Wayne on the outside island, indicated 5.000 gallons and delivered 5.039. The sight glass stood nine cubic inches over the neck graduation. Maintenance tolerance is six cubic inches in either direction. The pump was giving away what it could not keep.

Ost retested twice. Readings: +9.2 in³, +8.7 in³, +9.0 in³. Repeatable. He hung the red tag, sealed the nozzle with wire and lead seal 4471, and issued the out-of-order notice. Farr's is the only fuel within thirty-one miles. The next pump belongs to the Fillwell at the county seat.

## Direction of Error

The eleven passing devices are listed in the annual summary as "within tolerance." The run sheets record direction.

|| Device | Indication | Delivered | Error |
|---|---|---|---|---|
|| Fillwell #1 | 5.000 | 4.975 | −5.8 in³ |
|| Fillwell #2 | 5.000 | 4.974 | −6.0 in³ |
|| Fillwell #4 | 5.000 | 4.976 | −5.5 in³ |
|| Marrow Mart A | 5.000 | 4.975 | −5.7 in³ |
|| Marrow Mart B | 5.000 | 4.977 | −5.3 in³ |
|| Co-op diesel | 5.000 | 4.978 | −5.1 in³ |
|| Farr's Pump 3 | 5.000 | 5.039 | +9.0 in³ — FAIL |

Every passing device erred in the merchant's favor. None erred in the customer's. The tolerance is symmetrical. The measurements were not.

The Fillwell's service contractor calibrates to −0.5 percent as a matter of standing instruction, because the specification does not instruct otherwise. The contractor is paid per calibration. He was also the jobber called to Farr's.

## The Store

Mrs. E. Farr took over the store in 2019. Pump 3 was set by her husband after a 1994 dispute in which a customer accused the store of short measure; he adjusted it to what he described to the sealer's predecessor as "a thumb on the honest side." The setting had never been touched since.

The margin on fuel is five cents a gallon. Over the ledger's last twelve months — 41,200 gallons — Pump 3 gave away about three hundred and twenty dollars the store did not have to give. Mrs. Farr knew the number within a dollar. She had left it because her husband had left it.

The red tag stayed up six days. The jobber's invoice was $140.00 for the service call and $38.00 for parts that did not require replacement but had been included. The county reinspection fee was $85.00. Fuel revenue lost while the island was closed is not in the ledger because the ledger records sales.

Pump 3 was recalibrated to −5.9 in³, resealed with seal 4472, and returned to service within tolerance. It now retains money in the same direction as every other pump in the county.

## The Summary

The annual compliance report to the Board records:

- Devices tested: 12
- Devices within tolerance: 11 (91.7%)
- Devices condemned: 1
- Devices returned to compliance: 1
- Estimated consumer exposure: nil; all operating devices sealed

The report does not carry an aggregate-error line; no field exists for it. Nine of twelve devices delivered less than indicated. The retained difference across county throughput is estimated by the sealer's own arithmetic at $11,000 to $13,000 per year, all of it legal. The arithmetic appears in the run-sheet margin. Margins are not summarized.

Ost attached a remark to the Farr's sheet: *Direction of error is informative.* The remark did not print in the Board copy. Remarks are not transmissible fields.

## Reinspection

At reinspection, Pump 3 read −5.8 in³ on the first pull. Ost recorded it, sealed it, and took the fee. Mrs. Farr paid him out of the register in two checks and a fifty, and asked whether the pump was fixed.

He told her it was accurate.

## Reviewer Notes

- Every measurement in this record is honest. The prover is calibrated, the drain time observed, the readings repeatable, the tags properly hung.
- The tolerance certifies the dispenser. It does not certify the exchange. The only device whose exchange favored the customer is the only device this office has ever condemned at that address.
- The condemned device cost its owner $263 in fees and six days of fuel trade. The compliant devices cost the county's motorists approximately five hundred times that, annually, at a rate no instrument in this office is tasked to total.
- Mrs. Farr's question was answered truthfully. The pump is fixed.

## Disposition

Pump 3: within tolerance.
Seal 4472 affixed.
Compliance rate, current year: 100%.

The store gives away less than it used to. This is recorded nowhere.
```

---

## (3) What it proves or breaks

It breaks the archive's own doctrine-of-record distinction — "the form measures what can be shown" (FREF-0949) — by supplying a case where the measurement is *perfect* and the institutional output is still unjust. Gantry Lane needed manufactured deficiencies because the instrument couldn't see competence; here the instrument sees everything — direction, magnitude, repeatability — and the *envelope of legality* is what produces the injustice. Tolerance doesn't hide error; it launders its direction. It also breaks the residue/certification pattern from LLG-0949: there, honest residue certified a false account; here honest measurement condemns the only honest actor. The seal certifies legality and consumers read it as fairness — a version of LLG-0950's green lamp that works.

## (4) Expected disagreement

Another reader will argue the ending undercuts the premise: tolerances exist *because* measurement has uncertainty, and a symmetrical band that ignores direction is defensible metrology, not institutional failure — the real fault is the contractor's standing instruction to aim for −0.5%, which is ordinary commercial sharpening, and condemning the generous pump was correct because an overdelivering pump is also miscalibrated (it costs the merchant and indicates drift). In that reading the artifact proves "the system worked; Mrs. Farr's sentiment was the anomaly." I think the record survives this: the asymmetry of *outcome* across twelve devices is in the same honest run sheets, and the county's "consumer exposure: nil" is the lie no instrument was tasked to check — but the counter-reading is strong and shouldn't be waved away.

## (5) Most fridge-worthy line

**"He told her it was accurate."** — the entire record's injustice compressed into a true sentence, and the only line where the honest measurement and the honest answer are the same wrong thing.