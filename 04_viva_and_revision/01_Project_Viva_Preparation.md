# CaterPro — Project Viva Preparation Guide

**Document ID:** `CATERPRO-VIVA-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0  
**Date:** 2026-12-04  
**Method:** Day 30 4-Part Viva Pattern (**1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / State Trade-off or Limitation**)

---

## How to Use This Guide
Every question below progresses from **Tier A (Foundational Definitions)** → **Tier B (Project Execution & Calculations)** → **Tier C (Tough External Examiner Stress-Tests & Follow-Ups)**. Practice delivering answers in 60–90 seconds using the 4-part structure.

---

## Tier A — Foundational Project & Requirements Questions

### Q1. Summarise your CaterPro project and the exact business problems it solves.
- **Model Answer:** CaterPro is a proposed internal Quotation and Booking Management System for a catering company handling ~600 events/year. It solves four concrete failures from the existing manual process: (1) sales staff copying outdated prices in Word files across 18% of quotations (`₹9,72,000/yr` estimated loss), (2) paper-diary bookings causing two double-bookings of the company's sole Large Kitchen Team last year, (3) untracked advance deposits, and (4) manual/inconsistent event preparation checklists.
- **Likely Follow-Up:** *Why didn't you build a live website?* → Because `AGENTS.md` §3 and Case Study 130 define this as an engineering documentation, UML, scheduling, QA, and project management assignment (`DEC-01`); building an unrequested app would compromise engineering depth or invite fake execution metrics.

### Q2. Why did you write exactly 11 Functional Requirements and 6 Non-Functional Requirements?
- **Model Answer:** Functional requirements define *what* the system must do (`FR-01`–`FR-11`: Master Data, Quote Calc, Snapshot/PDF, Capacity Check, Atomic Booking, State Transitions, Advance Payments, Checklists, RBAC/Audit, Calendar Views, Alerts). Non-functional requirements define *how well* it must operate (`NFR-01`–`NFR-06`: Price Accuracy, Availability, Usability, Response Performance, Concurrency Integrity, Security/Audit). The exact counts (`11 FRs`, `6 NFRs`) are explicitly mandated by Case Study 130 (`SWE PS 1.png`).
- **Likely Follow-Up:** *Give an example of a bad NFR vs. your CaterPro NFR.* → Writing *"The system shall be fast"* is untestable (`SWE PS 2.png`). Instead, `NFR-04` states: *95th percentile server response time ≤ 2.0 seconds under 20 concurrent internal staff sessions*, verified by load test `TC-NFR04-01`.

### Q3. How did you apply MoSCoW prioritisation, and why is `FR-08` (Event Checklist) `Should Have` instead of `Must Have`?
- **Model Answer:** MoSCoW classifies scope into *Must*, *Should*, *Could*, and *Won't Have This Time* (`Day 12 §7`). `FR-01`–`FR-07` & `FR-09` are **Must Have** because without them the company still leaks `₹9.72L/yr` and double-books the Large Team. `FR-08` (Checklists) and `FR-10` (Schedule Dashboard) are **Should Have** because they add huge operational value explicitly requested by the Owner, yet manual paper checklists could temporarily serve as a fallback without corrupting pricing or capacity locks. `FR-EXT-01` (Customer Portal) is **Won't Have This Time** (`DEC-02`).

### Q4. You reconciled IEEE 830 with College Notes Day 13 in your SRS. Why?
- **Model Answer:** `SWE PS 2.png` requires an *"IEEE 830-style SRS"*, whereas Day 13 teaches a practical 10-section *Common SRS Structure* without citing IEEE 830 explicitly. Following `AGENTS.md` §2 source hierarchy, Appendix A of our SRS maps IEEE 830 sections (`1. Intro`, `2. Overall Description`, `3. Specific Requirements`) 1-to-1 with all 10 Day 13 sections so both standards are 100% satisfied.

---

## Tier B — Design, UML, Cohesion & Coupling Questions

### Q5. Explain how you kept Quotation and Capacity Scheduling loosely coupled while keeping each module cohesive.
- **Model Answer:**
  1. **Define:** *Cohesion* (`Day 15`) measures how tightly a module's internal responsibilities belong together (*Functional Cohesion* = best). *Coupling* measures inter-module dependency (*Data/Message Coupling* = lowest/best; *Content/Common/Stamp* = avoid).
  2. **Apply to CaterPro:** `QuotationService` exclusively handles quoting (`Quotation`, `QuotationLineItem` — Functional Cohesion). `CapacityService` exclusively handles team tiers and atomic locks (`KitchenTeam`, `CapacityAllocation`). `QuotationService` never queries `CapacityAllocation` tables or locks teams directly; instead it calls a single narrow interface `ICapacityQuery.checkAdvisoryAvailability(eventDate, guestCount)`, passing only two primitives (`Data Coupling`) and receiving a read-only `AvailabilityStatusDTO`.
  3. **Justify:** If the company buys a second Large Kitchen Team next year, `CapacityService` changes internally with **zero code edits** inside `QuotationService`.
- **Likely Follow-Up:** *What happens if you instead locked capacity when creating a quotation?* → Every exploratory customer inquiry would falsely block real weddings from booking, causing artificial unavailability!

### Q6. Walk through what happens when two Sales Staff click "Confirm Booking" for 250-guest weddings on the exact same date at the exact same millisecond.
- **Model Answer:** As shown in `04_sequence_confirm_booking` (`NFR-05`, `TC-NFR05-01`), both threads pass the `≥25%` advance check and enter `CapacityService.validateRulesAndAllocate()`. Because locking is enforced inside an **ACID relational database transaction lock** on `(teamId='LARGE-1', eventDate)`—*not* just by disabling a UI button (`Day 28 p. 2`)—Thread 1 acquires the lock, inserts `CapacityAllocation(LOCKED)`, transitions to `Confirmed`, and auto-generates `EventChecklist`; Thread 2 hits the constraint/lock wait, triggers `CapacityConflictException`, rolls back safely, and prompts the second salesperson with alternate dates.

### Q7. In your Class Diagram, why is `Quotation *-- QuotationLineItem` a Composition (filled diamond) while `MenuPackage o-- MenuItem` is an Aggregation (hollow diamond)?
- **Model Answer:** *Composition* (`*--`) means child lifecycles depend strictly on the parent (`Day 17 §2.5`): a `QuotationLineItem` stores a frozen `unitPriceSnapshot` belonging solely to one `Quotation`—if that quote is deleted, its line items disappear too. *Aggregation* (`o--`) represents shared whole–part membership: deleting a `"Diwali Corporate Combo"` `MenuPackage` must **not** delete underlying catalog dishes (`MenuItem`) used by other packages.

### Q8. How did you verify consistency across your UML diagrams?
- **Model Answer:** Using Cross-Artefact Matrix (`02_UML_and_Design_Package.md` §9): (1) Actors (`Owner / Manager`, `Sales Staff`, `Kitchen Team Lead`) match SRS §2.3 & Activity swimlanes; (2) every method called in both Sequence Diagrams (`fetchActivePrice`, `checkAdvisoryAvailability`, `validateRulesAndAllocate`, `verifyMinimumAdvance`, `createChecklistForBooking`) exists with exact parameters in the Class Diagram; (3) booking states (`Quoted`, `Provisional`, `Confirmed`, `InPreparation`, `Completed`, `Cancelled`, `Expired`) agree across State Machine, Activity Diagram, and Decision Table (`DT-R1`–`DT-R8`).

---

## Tier C — Scheduling, Financial Estimation, QA, Risk & Hard Examiner Challenges

### Q9. Why does CaterPro take 32 working days instead of 55 days, and why are there TWO critical paths?
- **Model Answer:** Summing all 8 tasks yields `55 effort-days`, but after `Requirements (A = 5d)`, Branch 1 (`B: 8d → C: 10d = 18d`) and Branch 2 (`D: 12d → E: 6d = 18d`) execute in parallel (`ASM-09`), followed by `G (6d)` and `H (3d)`.
  - Path 1: `A(5) → B(8) → C(10) → G(6) → H(3)` = **32 days** (**CP-1**, showing Master Data as critical!).
  - Path 2: `A(5) → D(12) → E(6) → G(6) → H(3)` = **32 days** (**CP-2**, Booking & Payment!).
  - Path 3: `A(5) → D(12) → F(5) → G(6) → H(3)` = **31 days** (`Event checklist F` has `Total Float = 1 day`, `Free Float = 1 day`).
- **Tough Examiner Follow-Up:** *If I assign an extra developer to finish `Event Checklist (F)` in 2 days instead of 5 days, will the project finish in 29 days?* → **No!** `F` is non-critical (`TF = 1d`). `Testing (G)` still cannot start until Day 23 because both critical branches `C` and `E` finish at Day 23. Even worse, crashing `C` alone wouldn't shorten the project unless `E` is *also* shortened, because CP-2 is tied at 32 days!

### Q10. Why did you defer the Customer Portal (+25 dev days) instead of building it in Release 1?
- **Model Answer:** Per `DEC-02` and `04_Business_Case_and_Scope_Decision.md`: (1) Business pain (`₹9.72L/yr` stale pricing & Large Team double-bookings) is purely internal; (2) adding `+25` dev days balloons the 32-day schedule by ~78% (`57+` working days), delaying capture of `₹81,000/month` in avoidable errors; (3) exposing unverified master data online amplifies reputational and PII/security risks; (4) staff explicitly requested internal stabilization first. It sits cleanly in Release 2 via our API Gateway seam, owned by the **Catering Company Owner**.

### Q11. Show your annual quotation loss calculation and defend why `₹9,72,000` is an estimate, not a guaranteed saving.
- **Model Answer:** $600\text{ events} \times 18\% = 108\text{ affected quotes} \times ₹9,000 = \mathbf{₹9,72,000/\text{year}}$. It is strictly an **estimate** because: (1) `"about 600"` is approximate; (2) `18%` is last year's historical error rate; (3) `₹9,000` is an average masking skew between corporate lunches and large weddings; (4) quote-to-event conversion isn't strictly 1:1; and (5) CaterPro eliminates stale lookup *only if* staff actually use it (`R-02`) and Owner updates master prices promptly (`R-04`). We also deliberately did **not** invent project development costs or fake ROI% (`AGENTS.md` §5.D).

### Q12. How do your BVA and Decision Table catch kitchen double-booking errors, and where did your numbers (`20`, `150`, `1,000`, `3–365`, `25%`) come from?
- **Model Answer:** `SWE PS 1.png` states there is *only one Large Kitchen Team* and requires guest-count/date BVA and a kitchen-capacity Decision Table without giving numeric limits. Following `AGENTS.md` §9 (*never disguise assumptions as case-study facts*), we documented exact thresholds in `ASSUMPTIONS_REGISTER.md` (`ASM-02`–`ASM-04`): `20–149` (2 Standard Teams), `150–1,000` (1 Large Team), `3–365d` lead time, and `≥25%` advance. BVA tests `19, 20, 21`, `149, 150, 151`, `999, 1000, 1001`, while `DT-R8` explicitly verifies blocking a second Large Team booking on the same date.
- **Tough Examiner Follow-Up:** *What if the client changes the Large Team threshold from 150 to 200 guests?* → Only the configuration parameter and BVA boundary (`199, 200, 201`) inside `CapacityService` update—`QuotationService` remains untouched due to loose coupling (`ICapacityQuery`).

### Q13. Explain your Defect Density (`2.25/KLOC`) and DRE (`90.0%`) figures. Did you actually execute these tests?
- **Model Answer:** **No — and we state that transparently (`AGENTS.md` §5.E).** Because CaterPro has no implemented codebase (`DEC-01`), fabricating live test execution would violate academic integrity. Instead, `05_Test_Plan_and_Evidence.md` §9 uses an explicitly labeled **Illustrative Simulation Dataset** (`18` pre-release defects caught + `2` escaped post-release = `20` total) over an **Illustrative `8.0 KLOC` Benchmark** (`ASM-08`): $\text{Defect Density}_{\text{pre}} = 18 / 8.0 = \mathbf{2.25/\text{KLOC}}$, and $\text{DRE} = 18 / (18 + 2) \times 100\% = \mathbf{90.0\%}$.

### Q14. Explain the difference between your Risk Register and Issue Log, and walk through one Top-3 RMMM plan.
- **Model Answer:** A **Risk** is an uncertain future event (`P × I` scored `1–25`), whereas an **Issue** has already occurred (`ISS-01`–`ISS-04`, like last year's two double-bookings and Day 2 Portal conflict). Our Top-3 RMMM plans target `R-01` Master-Data Delays (`4×5=20`), `R-02` Staff Resistance (`4×4=16`), and `R-03` Capacity/Concurrency Bugs (`3×5=15`). For `R-01` (which sits on CP-1): *Mitigation* starts menu collection during Day 2 of `A` and freezes 80% by Day 9; *Monitoring* triggers a red flag if `<50%` verified by Day 8; *Management/Contingency* launches `M1` on Day 13 with top-20 verified packages so `Quotation (C)` never stalls.

### Q15. Looking back critically, what is the biggest limitation or weakness of your Release 1 design that you would improve in Release 2?
- **Model Answer:** Two honest areas (`08_Limitations_Alternatives_and_Design_Tradeoffs.md`): (1) `PaymentRecord` relies on manual Sales Staff entry of bank references rather than automated UPI/gateway webhook verification, creating minor reconciliation overhead (`DEF-14` pattern); and (2) `2` Standard Teams + `1` Large Team assumes static daily team capacity without modeling cross-team splitting (e.g., whether 1 Large Team can split into 2 Standard Teams on slow wedding days). Addressing automated payment reconciliation and dynamic team-splitting rules alongside the Release 2 Customer Portal (`+25` dev days) would be my top next-release priority.
