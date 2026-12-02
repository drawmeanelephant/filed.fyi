---
title: "Splint Doctrine"
id: reference/FREF-0894-SPLT
parent: reference
status: published
tags: ["reference", "splint-doctrine", "workaround-lifecycle", "inherited-workaround", "vertebra", "load-bearing", "doctrine-formation", "biological-vector"]
relations: [relates_to=reference/FREF-0890-BVEC, relates_to=reference/FREF-0892-EFOS, relates_to=reference/FREF-0896-EMEM, relates_to=reference/FREF-0840-RWRR, relates_to=reference/FREF-0815-MAP, relates_to=reference/FREF-0920-RAB, relates_to=lorelog/LLG-0414-WAD, relates_to=mascots/M-0435]
---

# Splint Doctrine

## Purpose

This document defines the **Splint Doctrine**: the lifecycle model for how a temporary workaround becomes institutional doctrine — from emergency splint to load-bearing vertebra.

The term "Inherited Workaround Doctrine" names the **middle stage** of this lifecycle: the moment a workaround, repeated after its authorizing condition disappears, becomes assumed requirement. This entry stages the full arc: **Accommodation → Local Knowledge → Assumed Requirement → Compliance Surface → Load-Bearing Vertebra.**

---

## Foundational Rule

A workaround enters the Splint Doctrine lifecycle when:

1. it is introduced as a *temporary* accommodation for a specific failure,
2. the failure ends (or is said to end),
3. the accommodation persists,
4. a successor vector or system adopts it without knowing the failure,
5. the accommodation acquires governance surface (documentation, training, validation, policy).

The doctrine does not judge the workaround. It stages its sedimentation.

---

## The Lifecycle Stages

### Stage 0: Accommodation (The Splint)
**Duration:** Crisis hours to weeks.
**Vector mode:** Distress Vector / Query Vector.
**Characteristics:**
- Explicitly temporary.
- Authorizing condition visible and named.
- Bypass, manual step, phone call, script, exception path.
- No documentation beyond incident channel.
- *Example:* "Call vendor emergency line during gateway outage."

### Stage 1: Local Knowledge (LCGU Territory)
**Duration:** Weeks to months.
**Vector mode:** Relay Vector / Habit Vector (Gen 1).
**Characteristics:**
- Known workaround, shared orally.
- "We do this because of the [incident]."
- Not in official docs; in team wiki, onboarding chat, sticky notes.
- Local authority visible — the team that invented it still owns it.
- **FREF-0920-RAB classification:** LCGU — Local Canonical Governance Unit. Binding in one setting, unrecognized elsewhere.
- *Example:* "Everyone on the payments team knows to call the vendor. It's in the shared Notion page."

### Stage 2: Assumed Requirement (The Inherited Workaround Doctrine)
**Duration:** Months to years.
**Vector mode:** Habit Vector (Gen 2–3).
**Characteristics:**
- Successor vectors (new hires, new teams) learn the workaround *first*.
- The workaround is encountered before the original process.
- "That's just how the process works."
- Authorizing condition forgotten or mythic.
- **FREF-0920-RAB classification:** The Inherited Workaround Doctrine proper — "repeated after its authorizing condition disappears."
- *Example:* 2022 hire learns Step 4.7 on day one. Never heard of the 2019 outage.

### Stage 3: Compliance Surface (Compliance Skin)
**Duration:** Years.
**Vector mode:** Compliance Vector / Habit Vector (Gen 3–4).
**Characteristics:**
- Workaround acquires its own documentation, training module, validation rule.
- The workaround is *taught* as procedure.
- Clean forms, clear wording, calm visual closure over unresolved dependency.
- **FREF-0840-RWRR Class 4:** Compliance Skin — "A correction surface preserves prior accommodation patterns while presenting a resolved appearance."
- *Example:* Step 4.7 has a Confluence page, a Loom training video, a test in the onboarding quiz.

### Stage 4: Load-Bearing Vertebra (Exception Load-Bearing)
**Duration:** Indefinite.
**Vector mode:** All vectors — the vertebra is now structural.
**Characteristics:**
- Removal causes measurable operational pain.
- Downstream systems depend on the workaround's emission shape.
- The workaround carries routine volume, not exception volume.
- **FREF-0840-RWRR Class 2:** Exception Load-Bearing — "A temporary accommodation becomes necessary infrastructure."
- **M-0435 Driftlocked Policy Box:** "A workaround repeated ten thousand times is foundational architecture."
- *Example:* Removing Step 4.7 breaks the reconciliation job. The vertebra is fused.

### Stage 5: Original Ritual (Ceremonial Fossil)
**Duration:** Decades.
**Vector mode:** Ritual Vector (ceremonial emission).
**Characteristics:**
- Workaround so old it is performed ceremonially.
- Defended as tradition, "best practice," "governance maturity."
- Compliance burden exceeds cost of original defect.
- Provenance entirely mythic or lost.
- *Example:* The triple-signature requirement from a 1998 regulator. The regulator gone; the signatures remain.

---

## The Worked Example (Threaded Through the Clump)

> **MPC-2019 through the Splint Stages**
>
> - **Stage 0 (Feb 2019):** "Call the emergency line!" — Accommodation for gateway outage.
> - **Stage 1 (Mar–Dec 2019):** Payments team wiki: "Vendor call workaround (temp)." — Local Knowledge.
> - **Stage 2 (2020–2021):** New hires learn "Step 4: Call vendor" before learning the API. — Assumed Requirement / Inherited Workaround Doctrine.
> - **Stage 3 (2022):** Confluence page "Vendor Confirmation Protocol v2.1." Loom video. Onboarding quiz question. — Compliance Surface.
> - **Stage 4 (2023):** Reconciliation job fails without "vendor_confirmed=true" field. — Load-Bearing Vertebra.
> - **Stage 5 (2034?):** "The Vendor Call is our governance maturity signal." — Original Ritual.

---

## Boundary Note

**This entry owns the *lifecycle staging*.** It does not own:
- The individual fossil record (→ **FREF-0892-EFOS** Emission Fossil)
- The provenance decay mechanism (→ **FREF-0896-EMEM** Emission Memory)
- The absent population (→ **FREF-0898-SKIP** The Skipped Vector)
- The successor-layer structural condition (→ **FREF-0840-RWRR** Replacement Without Release)
- The retirement classification (→ **FREF-0815-MAP** Managed Absence Protocol: CAAR/LCGU/AAOA)

**Inherited Workaround Doctrine** is the name for **Stage 2** specifically — the pivot where local knowledge becomes assumed requirement. It is a *stage name*, not a competing trunk. The full lifecycle is **Splint Doctrine**.

---

## Cross-Seam Metaphors

| This Entry | FREF-0890-BVEC | FREF-0892-EFOS | FREF-0896-EMEM | FREF-0840-RWRR |
|---|---|---|---|---|
| **Splint** | The vector's improvised emission | The fossilized emission trace | The forgetting that enables Stage 2→3 | The accommodation that never releases |
| **Vertebra** | The managed access spine's segment | The calcified fossil in the spine | The memory loss that fuses the vertebra | The exception that became infrastructure |
| **Drift** | Habit Vector emission | Oral → Lost provenance | Provenance decay across generations | Residual Enforcement Drift / Exception Provenance Loss |

---

## Related Aphorisms

### Splint Doctrine {#splint-doctrine-aphorisms}

A splint applied long enough fuses to the bone. The bone forgets it was ever broken. The splint becomes the bone.

The workaround retired by becoming the floor. — *LLG-0414-WAD*

First it is an accommodation. Then it is local knowledge. Then a successor assumes it was always required. — *FREF-0920-RAB*

We do not fix the broken process. We merely lock the improvised debris into the manual and call it procedure. — *M-0435*

The replacement arrived with the old reflexes preinstalled. — *LLG-0414-WAD*

A workaround repeated ten times is an anomaly; repeated ten thousand times, it is foundational architecture. — *M-0435*

---

## Related Haikus

### Splint Doctrine {#splint-doctrine-haikus}

Splint becomes the bone  
No one remembers the break  
Procedure remains  

---

Temporary fix  
Now the only way we work  
Drift locked in place  

---

New hires learn the hack  
Veterans forgot the crisis  
Process eats its young  

---

## Related Limericks

### Splint Doctrine {#splint-doctrine-limericks}

A splint was applied to the crack,  
But the doctors never came back.  
The bone healed around,  
The metal they'd found,  
And the splint is the spine of the back.  

---

The workaround lived on the floor,  
Till it wasn't a workaround more.  
It put on a suit,  
Got a title to boot,  
And now it shows up in the lore.