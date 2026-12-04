# CaterPro — Test Plan, Test Design & Illustrative QA Evidence Package

**Document ID:** `CATERPRO-QA-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0  
**Date:** 2026-12-04  
**Primary Sources:** `SWE PS 1.png`, `SWE PS 2.png`, `AGENTS.md` §5.E, College Notes Days 18–20 & Day 27

---

> [!IMPORTANT]
> **Documentation-First Honesty & Execution Scope (`AGENTS.md` §5.E):**  
> Per `DEC-01`, CaterPro is a software engineering design and planning package with **no live code implementation executed**. Accordingly, this package strictly separates:
> 1. **Designed Test Artefacts** (BVA, Equivalence Partitioning, Kitchen-Capacity Decision Table, State Tests, Functional/NFR Test Cases) — *fully specified and ready for execution*.
> 2. **Illustrative Sample Defect Data & QA Metrics** (`DEF-01`–`DEF-20`, `8.0 KLOC` benchmark, Defect Density, and DRE) — *explicitly labeled simulated planning figures demonstrating mathematical calculation without pretending live test runs occurred*.

---

## Table of Contents

1. [Testing Objectives, Scope & Strategy](#1-testing-objectives-scope--strategy)
2. [Test Environment Assumptions & Entry / Exit Criteria](#2-test-environment-assumptions--entry--exit-criteria)
3. [Equivalence Partitioning (EP)](#3-equivalence-partitioning-ep)
4. [Boundary Value Analysis (BVA) — Guest Count & Event Date](#4-boundary-value-analysis-bva--guest-count--event-date)
5. [Decision Table — Kitchen-Capacity Booking Rules](#5-decision-table--kitchen-capacity-booking-rules)
6. [State-Transition & Concurrency Test Scenarios](#6-state-transition--concurrency-test-scenarios)
7. [Complete Test Case Catalogue (FR-01–FR-11 & NFR-01–NFR-06)](#7-complete-test-case-catalogue-fr-01fr-11--nfr-01nfr-06)
8. [Requirements-to-Test Traceability Matrix](#8-requirements-to-test-traceability-matrix)
9. [Illustrative Defect Log, Defect Density & DRE Calculations](#9-illustrative-defect-log-defect-density--dre-calculations)

---

## 1. Testing Objectives, Scope & Strategy

### 1.1 Testing Objectives
1. Guarantee **100% pricing currency** (`NFR-01`): verify every quotation pulls active `PriceSchedule` rates while freezing issued quote snapshots.
2. Guarantee **zero Large Kitchen Team double-bookings** (`NFR-05`): catch off-by-one guest thresholds (`149` vs. `150`), capacity exhaustion (`2` Standard vs. `1` Large Team), and concurrent confirmation races.
3. Verify all **11 Functional Requirements**, **6 Measurable NFRs**, and **8 Kitchen-Capacity Decision Rules** before Activity H (Staff Training).

### 1.2 Scope & 4-Level Strategy (College Notes Day 18–19)
- **Static Verification (Days 1–23):** SRS checklists, UML cross-validation, peer code reviews, and Three Amigos BDD scenario reviews (Day 27).
- **Unit Testing:** Isolated checks of `PriceSchedule.getCurrentPrice()`, `PaymentRecord.verifyMinimumAdvance()`, `KitchenTeam.supportsGuestCount()`, and guest/date boundary validators.
- **Integration Testing:** `QuotationService → IPriceLookup / ICapacityQuery`, and transactional `BookingService → CapacityService + PaymentService + ChecklistService + AuditLog`.
- **System & NFR Testing:** Full black-box workflows (`BVA`, `EP`, `Decision Table`, `State-Transition`), RBAC negative tests (`NFR-06`), 20-session load tests (`NFR-04`), and 100-thread concurrency locks (`NFR-05`).
- **Acceptance Testing (UAT):** Representative Sales Staff, Kitchen Team Lead, and Owner executing timed task protocols (`NFR-03`: ≤3 min, ≥90% success).

---

## 2. Test Environment Assumptions & Entry / Exit Criteria

- **Staging Environment (`ASM-07`):** Dedicated internal client–server test instance backed by an ACID relational DB seeded with `1` Large Kitchen Team (`150–1,000`), `2` Standard Kitchen Teams (`20–149`), `30` active menu items/packages, and synthetic customer/staff test accounts (`OWNER`, `SALES`, `KITCHEN_LEAD`). Zero real customer PII used (Day 28 p. 3).
- **Entry Criteria to System Testing (`G`, Day 23):** Milestone `M1` (Master Data Ready) signed; Milestone `M2` (Modules `C, E, F`) merged with ≥80% unit branch coverage on capacity & pricing modules; zero Severity-1 build blockers.
- **Exit Criteria (`M3`, Day 29):** 100% of Priority-1 FR, BVA, Decision Table, and Concurrency (`NFR-05`) cases executed & passed; zero unresolved Critical/Major defects; UAT usability (`NFR-03`) ≥90% pass; regression suite clean.

---

## 3. Equivalence Partitioning (EP)

Following College Notes Day 19 §2 (pp. 1–2), each input domain is divided into valid and invalid equivalence classes (`ASM-02`, `ASM-03`, `ASM-04`):

*Table 3.1 — Equivalence Classes Across Core Input Domains*

| Input Field | Partition ID | Equivalence Class Description | Representative Value | Expected System Outcome |
|---|---|---|---|---|
| **Guest Count** (`ASM-02`) | `EP-G1` (Invalid Low) | Non-positive or below minimum (`≤ 19`) | `10` | Reject: *"Minimum 20 guests required"* |
| | `EP-G2` (Valid Standard) | Standard Team tier (`20–149`) | `85` | Accept; route to Standard Team (`max 2/day`) |
| | `EP-G3` (Valid Large) | Large Kitchen Team tier (`150–1,000`) | `400` | Accept; route to single Large Team (`max 1/day`) |
| | `EP-G4` (Invalid High) | Exceeds maximum catering capacity (`≥ 1,001`) | `1,500` | Reject: *"Maximum 1,000 guests supported"* |
| | `EP-G5` (Invalid Format) | Non-numeric / blank / fractional | `"two hundred"` or `120.5` | Reject: *"Enter a valid whole integer"* |
| **Event Date** (`ASM-03`) | `EP-D1` (Invalid Past/Near) | Past date, today, or `< 3` days lead (`≤ today+2`) | `today + 1 day` | Reject: *"Minimum 3-day booking lead time required"* |
| | `EP-D2` (Valid Window) | Within booking horizon (`today+3` to `today+365`) | `today + 45 days` | Accept; proceed to team capacity lookup |
| | `EP-D3` (Invalid Far) | Beyond 1-year catalog horizon (`≥ today+366`) | `today + 400 days` | Reject: *"Bookings limited to 365 days ahead"* |
| **Advance Deposit %** (`ASM-04`) | `EP-P1` (Invalid) | Zero or negative payment (`≤ 0`) | `-500` | Reject: *"Payment amount must be positive"* |
| | `EP-P2` (Below Confirm) | Partial payment `< 25%` of quoted total (`0.01%–24.99%`) | `15%` (`₹15,000` on `₹1,00,000`) | Log payment; block `Confirmed`; hold `Provisional` |
| | `EP-P3` (Valid Confirm) | Meets or exceeds threshold (`25%–100%`) | `30%` (`₹30,000` on `₹1,00,000`) | Allow `Confirmed` transition (if team free) |
| | `EP-P4` (Overpayment) | Exceeds remaining `balanceDue` (`> 100%`) | `110%` | Reject: *"Payment exceeds balance due"* |

---

## 4. Boundary Value Analysis (BVA) — Guest Count & Event Date

Following Day 19 §3 (p. 2), boundaries are tested **at, just below, and just above** every transition edge (`min-1, min, min+1` and `max-1, max, max+1`).

### 4.1 Guest Count BVA (`ASM-02`: Valid `[20–149]` Standard, `[150–1,000]` Large)

*Table 4.1 — Guest Count Boundary Value Test Cases*

| Test ID | Boundary Tested | Input `guestCount` | Expected Outcome & Team Routing | Linked Req |
|---|---|---:|---|---|
| `TC-BVA-G01` | Below Min (`20 - 1`) | **19** | **Reject:** validation error (`min 20 guests`) | `FR-04` |
| `TC-BVA-G02` | Exact Min (`20`) | **20** | **Accept:** assigns **Standard Team** | `FR-04` |
| `TC-BVA-G03` | Above Min (`20 + 1`) | **21** | **Accept:** assigns **Standard Team** | `FR-04` |
| `TC-BVA-G04` | Upper Standard Edge (`150 - 1`) | **149** | **Accept:** assigns **Standard Team** (does NOT consume Large Team!) | `FR-04` |
| `TC-BVA-G05` | Exact Large Threshold (`150`) | **150** | **Accept:** switches to **Large Kitchen Team** (`max 1/day`) | `FR-04` |
| `TC-BVA-G06` | Above Large Threshold (`150 + 1`) | **151** | **Accept:** assigns **Large Kitchen Team** | `FR-04` |
| `TC-BVA-G07` | Below Max (`1,000 - 1`) | **999** | **Accept:** assigns **Large Kitchen Team** | `FR-04` |
| `TC-BVA-G08` | Exact Max (`1,000`) | **1,000** | **Accept:** assigns **Large Kitchen Team** | `FR-04` |
| `TC-BVA-G09` | Above Max (`1,000 + 1`) | **1,001** | **Reject:** validation error (`exceeds max 1,000 guests`) | `FR-04` |

### 4.2 Event Date Lead-Time BVA (`ASM-03`: Valid `[today + 3]` to `[today + 365]`)

*Table 4.2 — Event Date Boundary Value Test Cases (Relative to Current System Date $T_0$)*

| Test ID | Boundary Tested | Input `eventDate` | Expected Outcome | Linked Req |
|---|---|---:|---|---|
| `TC-BVA-D01` | Just Below Min Lead (`+2d`) | **$T_0 + 2\text{ days}$** | **Reject:** *"Minimum 3 days lead time required"* (unless Owner emergency override `FR-11`) | `FR-04` |
| `TC-BVA-D02` | Exact Min Lead (`+3d`) | **$T_0 + 3\text{ days}$** | **Accept:** valid event date; check capacity | `FR-04` |
| `TC-BVA-D03` | Just Above Min Lead (`+4d`) | **$T_0 + 4\text{ days}$** | **Accept:** valid event date; check capacity | `FR-04` |
| `TC-BVA-D04` | Just Below Max Horizon (`+364d`) | **$T_0 + 364\text{ days}$** | **Accept:** valid event date; check capacity | `FR-04` |
| `TC-BVA-D05` | Exact Max Horizon (`+365d`) | **$T_0 + 365\text{ days}$** | **Accept:** valid event date; check capacity | `FR-04` |
| `TC-BVA-D06` | Just Above Max Horizon (`+366d`) | **$T_0 + 366\text{ days}$** | **Reject:** *"Cannot book beyond 365 days ahead"* | `FR-04` |

---

## 5. Decision Table — Kitchen-Capacity Booking Rules

Following Day 19 §4 (p. 2), this Decision Table captures all logical combinations governing booking acceptance, state assignment, and capacity locking (`FR-04`, `FR-05`, `FR-07`, `ASM-02`–`ASM-04`):

*Table 5.1 — Kitchen-Capacity Booking Decision Table (`DT-R1` through `DT-R8`)*

| Condition / Action | `DT-R1` | `DT-R2` | `DT-R3` | `DT-R4` | `DT-R5` | `DT-R6` | `DT-R7` | `DT-R8` |
|---|---|---|---|---|---|---|---|---|
| **C1: Guest Count Valid (`20–1,000`)?** | **No** | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| **C2: Date Lead Valid (`3–365d`)?** | — | **No** | Yes | Yes | Yes | Yes | Yes | Yes |
| **C3: Required Team Tier** | — | — | Std (`20–149`) | Std (`20–149`) | Std (`20–149`) | **Large (`150–1,000`)** | **Large (`150–1,000`)** | **Large (`150–1,000`)** |
| **C4: Matching Team Slot Free?** | — | — | **Yes** (≥1 of 2) | **Yes** (≥1 of 2) | **No** (2/2 busy) | **Yes** (1/1 free) | **Yes** (1/1 free) | **No** (1/1 busy) |
| **C5: Verified Advance `≥ 25%`?** | — | — | **No** (`<25%`) | **Yes** (`≥25%`) | — | **No** (`<25%`) | **Yes** (`≥25%`) | — |
| **A1: Booking Decision** | **Reject** | **Reject** | **`PROVISIONAL`** (48h) | **`CONFIRMED`** | **Reject** (Full) | **`PROVISIONAL`** (48h) | **`CONFIRMED`** | **Reject** (Full) |
| **A2: Capacity Allocation Action** | None | None | Hold 1 Std (`HELD`) | **Lock 1 Std** (`LOCKED`) | Suggest Alt Date | Hold Large (`HELD`) | **Lock Large** (`LOCKED`) | **Block Double-Book** |
| **A3: Auto-Generate Checklist (`FR-08`)?** | No | No | No | **Yes** | No | No | **Yes** | No |
| **Mapped Test Case ID** | `TC-DT-01` | `TC-DT-02` | `TC-DT-03` | `TC-DT-04` | `TC-DT-05` | `TC-DT-06` | `TC-DT-07` | `TC-DT-08` |

---

## 6. State-Transition & Concurrency Test Scenarios

*Table 6.1 — Booking Lifecycle State-Transition Tests (Day 19 §5, pp. 2–3)*

| Test ID | Starting State | Trigger / Action & Condition | Expected Resulting State & Capacity Side Effect |
|---|---|---|---|
| `TC-ST-01` | `Quoted` | `createProvisionalBooking()` [date & team free] | `Provisional` (`CapacityAllocation = HELD` for 48h) |
| `TC-ST-02` | `Quoted` | `validityWindowElapsed()` (`> 7 days`) | `Expired` (no lock held; conversion rejected) |
| `TC-ST-03` | `Provisional` | `confirmBooking(25% advance)` [team free] | `Confirmed` (`LOCKED` + `EventChecklist` generated) |
| `TC-ST-04` | `Provisional` | `cancelBooking()` or `48h timeout` | `Cancelled` / `Expired` (`CapacityAllocation = RELEASED`; free for new bookings) |
| `TC-ST-05` | `Confirmed` | `startPreparation()` → `completeEvent()` | `InPreparation` → `Completed` |
| `TC-ST-06` *(Neg)* | `Completed` / `Cancelled` | Attempt `confirmBooking()` or new payment | **Forbidden transition rejected** (state remains immutable) |

---

## 7. Complete Test Case Catalogue (FR-01–FR-11 & NFR-01–NFR-06)

*(Includes positive, negative, BVA, Decision Table, Security, Performance, and Concurrency cases; full sheet in [Test_Cases_and_Defect_Log.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/Test_Cases_and_Defect_Log.xlsx).)*

| Test ID | Linked Req | Type | Preconditions & Inputs | Expected Observable Result |
|---|---|---|---|---|
| `TC-FR01-01` | `FR-01` | Pos | Logged in as `OWNER`; create `"Royal Veg Thali"` at `₹650/plate` effective today | Item saved in `MenuItem` + `PriceSchedule`; `AuditLog` written |
| `TC-FR01-02` | `FR-01` | Neg | Logged in as `OWNER`; enter negative price `-100` | Rejected with inline validation error (`unitPrice > 0` required) |
| `TC-FR02-01` | `FR-02` | Pos | Logged in as `SALES`; select `"Royal Veg Thali"` (`₹650`), `200` guests | Quote auto-populates `₹650` (`₹1,30,000` subtotal + tax); base price field read-only |
| `TC-FR02-02` | `FR-02` | Neg | Attempt HTTP payload modifying `unitPrice` to `₹400` as `SALES` | Server ignores client unit price or rejects with `403/400`; fetches `₹650` from DB |
| `TC-FR03-01` | `FR-03` | Pos | Issue Quote (`₹650`), then `OWNER` updates plate price to `₹720` | Issued quote remains frozen at `₹650`; new draft quote picks up `₹720` |
| `TC-FR03-02` | `FR-03` | Pos | Click `Export PDF` on `ISSUED` quote | Generates readable PDF showing itemized snapshot, GST, total & 7-day `validUntil` |
| `TC-FR05-01` | `FR-05` | Pos | `PROVISIONAL` 300-guest booking (`₹2,00,000`); Large Team free; log `₹50,000` (`25%`) | Transitions to `CONFIRMED`; `CapacityAllocation = LOCKED` on Large Team |
| `TC-FR05-02` | `FR-05` | Neg | Large Team already `LOCKED` on `2027-02-14`; attempt confirm 2nd 250-guest booking | Rejected (`409 Conflict`): *"Large Kitchen Team already booked on 2027-02-14"* |
| `TC-FR07-01` | `FR-07` | Pos | Booking `total = ₹1,00,000`; pay `₹25,000` advance then `₹75,000` balance | First payment hits `25%` (`balanceDue = ₹75,000`); second clears `balanceDue = ₹0` |
| `TC-FR07-02` | `FR-07` | Neg | Booking `total = ₹1,00,000`; pay `₹24,999` (`24.999%`) & click Confirm | Payment saved, but `Confirmed` blocked (`< 25%` threshold); stays `Provisional` |
| `TC-FR07-03` | `FR-07` | Neg | Resubmit identical bank `referenceNo` via retry | Duplicate reference rejected (`idempotency / uniqueness` rule) |
| `TC-FR08-01` | `FR-08` | Pos | Confirm 250-guest wedding booking | `EventChecklist` auto-created with Large-tier prep items in `PENDING` state |
| `TC-FR08-02` | `FR-08` | Pos | `KITCHEN_LEAD` marks 3 of 6 `ChecklistItem` rows complete | Completion percentage updates to `50%` with user & timestamp recorded |
| `TC-FR09-01` | `FR-09` | Neg | `KITCHEN_LEAD` attempts to open Payment or Price Master edit route | Denied (`403 Forbidden`); no mutation permitted |
| `TC-FR09-02` | `FR-09` | Pos | Inspect `AuditLog` after price change + quote issue + booking cancel | All 3 entries present with actor, timestamp, entity ID & details |
| `TC-FR10-01` | `FR-10` | Pos | Open Event Calendar & Kitchen Schedule for `2027-02-14` | Shows Large Team: `Booked (0/1 free)` and Standard Teams: `2/2 free` |
| `TC-FR10-02` | `FR-10` | Pos | Filter Payment Dashboard by `balanceDue > 0` | Lists all confirmed upcoming bookings with pending balance amounts |
| `TC-FR11-01` | `FR-11` | Pos | `Provisional` hold reaches `49 hours` without `≥ 25%` advance | Alert raised and automated job expires hold, releasing capacity |
| `TC-FR11-02` | `FR-11` | Pos | `OWNER` approves 10% discretionary discount on draft quote | Applied cleanly; `AuditLog` captures `OWNER` override authorization |
| `TC-NFR01-01` | `NFR-01` | NFR | `OWNER` updates dish price; `SALES` creates draft quote `3 seconds` later | Draft quote shows updated master rate (`≤ 5s` propagation SLA met) |
| `VER-NFR02-01` | `NFR-02` | NFR | 30-day staging health probe telemetry (`08:00–22:00 IST`) | Recorded uptime `≥ 99.5%` excluding planned maintenance |
| `VER-NFR03-01` | `NFR-03` | NFR | 10 timed UAT staff trials (Quote → Capacity Check → Confirm) | `≥ 9/10` (`≥ 90%`) complete in `≤ 3 min` with `≤ 1` recoverable error |
| `TC-NFR04-01` | `NFR-04` | NFR | 20 concurrent simulated staff sessions hitting quote/capacity endpoints | `p95` response latency `≤ 2.0 seconds` |
| `TC-NFR05-01` | `NFR-05` | NFR | **100 concurrent threads** attempt to confirm conflicting `200-guest` bookings on the same date | **Exactly 1** succeeds (`201 Confirmed`), **99** rejected (`409 Conflict`); **0 double-bookings** |
| `TC-NFR06-01` | `NFR-06` | NFR | `SALES` attempts `PUT /api/master-prices` directly via API | `100%` rejected (`HTTP 403`) + security event logged |

---

## 8. Requirements-to-Test Traceability Matrix

| Req ID | Mapped Test Cases | Coverage Count |
|---|---|---:|
| `FR-01` | `TC-FR01-01`, `TC-FR01-02` | 2 |
| `FR-02` | `TC-FR02-01`, `TC-FR02-02`, `TC-NFR01-01` | 3 |
| `FR-03` | `TC-FR03-01`, `TC-FR03-02` | 2 |
| `FR-04` | `TC-BVA-G01..G09` (9), `TC-BVA-D01..D06` (6), `TC-DT-01..08` (8) | 23 |
| `FR-05` | `TC-FR05-01`, `TC-FR05-02`, `TC-NFR05-01` | 3 |
| `FR-06` | `TC-ST-01`..`TC-ST-06` | 6 |
| `FR-07` | `TC-FR07-01`, `TC-FR07-02`, `TC-FR07-03`, `TC-DT-03..07` | 8 |
| `FR-08` | `TC-FR08-01`, `TC-FR08-02` | 2 |
| `FR-09` | `TC-FR09-01`, `TC-FR09-02`, `TC-NFR06-01` | 3 |
| `FR-10` | `TC-FR10-01`, `TC-FR10-02` | 2 |
| `FR-11` | `TC-FR11-01`, `TC-FR11-02` | 2 |
| `NFR-01..06` | `TC-NFR01-01`, `VER-NFR02-01`, `VER-NFR03-01`, `TC-NFR04-01`, `TC-NFR05-01`, `TC-NFR06-01` | 6 |

---

## 9. Illustrative Defect Log, Defect Density & DRE Calculations

> [!WARNING]
> **STRICT DISCLOSURE (`AGENTS.md` §5.E):** The defect counts, module sizes (`8.0 KLOC`), and detection/escape records below are **ILLUSTRATIVE SIMULATION DATA ONLY** constructed to demonstrate Defect Density and Defect Removal Efficiency (DRE) calculations transparently. No actual software execution occurred.

### 9.1 Illustrative Size Denominator (`ASM-08`)
Per Day 20 §5.1 (p. 2) and §6 (p. 3), Defect Density uses **KLOC** (thousands of lines of code) as the denominator:
- **Illustrative Estimated Release 1 Codebase Size:** **`8.0 KLOC`** across the 5 core modules (`MasterData = 1.2 KLOC`, `Quotation = 1.8 KLOC`, `Booking & Capacity = 2.4 KLOC`, `Payment = 1.3 KLOC`, `Checklist = 1.3 KLOC`).

### 9.2 Summary of Illustrative Defect Log (`DEF-01`–`DEF-20`)
*(Complete 20-row itemized table with live formulas in [Test_Cases_and_Defect_Log.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/Test_Cases_and_Defect_Log.xlsx).)*

| Phase Bucket | Count | Defect IDs | Illustrative Examples |
|---|---:|---|---|
| **Pre-Release: Unit Testing** | 5 | `DEF-01`–`DEF-05` | `DEF-02`: `150` guests routed to Standard instead of Large Team (`TC-BVA-G05`); `DEF-05`: `24.9%` rounding accepted as `25%`. |
| **Pre-Release: Integration** | 5 | `DEF-06`–`DEF-10` | `DEF-06`: Concurrent confirms bypassed pre-check before lock (`TC-NFR05-01`); `DEF-08`: Issued quote mutated on price edit. |
| **Pre-Release: System Test** | 5 | `DEF-11`–`DEF-15` | `DEF-12`: GST rounding off by ₹1; `DEF-14`: Duplicate bank receipt ref accepted (`TC-FR07-03`). |
| **Pre-Release: UAT** | 3 | `DEF-16`–`DEF-18` | `DEF-16`: Tax label unclear to Sales (`VER-NFR03-01`); `DEF-17`: Kitchen print missed allergen column. |
| **Total Pre-Release ($E$)** | **18** | **`DEF-01`–`DEF-18`** | **All 18 illustratively fixed & retested prior to Go-Live.** |
| **Post-Release Escaped ($D$)** | **2** | **`DEF-19`–`DEF-20`** | `DEF-19`: >600-guest wedding missed extra chafing-dish checklist task; `DEF-20`: Alert timestamp fired in UTC instead of IST. |

### 9.3 Mathematical Metric Calculations

1. **Pre-Release Defect Density** *(Day 20 §6 Example A, p. 3)*:
   $$\text{Defect Density}_{\text{pre}} = \frac{\text{Pre-Release Defects }(E)}{\text{Illustrative Size (KLOC)}} = \frac{18}{8.0\text{ KLOC}} = \mathbf{2.25\text{ defects/KLOC}}$$

2. **Total Lifecycle Defect Density** *(Including Escaped Defects)*:
   $$\text{Defect Density}_{\text{total}} = \frac{E + D}{\text{Illustrative Size (KLOC)}} = \frac{18 + 2}{8.0\text{ KLOC}} = \frac{20}{8.0} = \mathbf{2.50\text{ defects/KLOC}}$$

3. **Defect Removal Efficiency (DRE)** *(Supplementary SE Standard Metric — Pressman)*:
   $$\text{DRE} = \frac{E}{E + D} \times 100\% = \frac{18}{18 + 2} \times 100\% = \frac{18}{20} \times 100\% = \mathbf{90.0\%}$$

### 9.4 Interpretation for Viva Defence
- A **90.0% illustrative DRE** reflects strong pre-release defect containment—especially catching critical pricing (`DEF-01`, `DEF-08`) and Large Kitchen Team concurrency/boundary (`DEF-02`, `DEF-06`) bugs before staff go-live.
- During real execution (`G`), `DEF-02` and `DEF-06` illustrate precisely *why* BVA (`149/150/151`) and concurrency tests (`NFR-05`) are non-negotiable exit criteria.
