# CaterPro — UML & Software Design Package

**Document ID:** `CATERPRO-DESIGN-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0  
**Date:** 2026-12-04  
**Primary Sources:** `SWE PS 1.png`, `SWE PS 2.png`, `AGENTS.md` §5.B, College Notes Days 15–17 (Modularity, Cohesion, Coupling, Architecture, UML)

---

## Table of Contents

1. [Proposed System Architecture (`DEC-06`)](#1-proposed-system-architecture-dec-06)
2. [Use-Case Diagram & Element Analysis](#2-use-case-diagram--element-analysis)
3. [Domain & Service Class Diagram](#3-domain--service-class-diagram)
4. [Sequence Diagram 1 — Create & Issue a Quotation](#4-sequence-diagram-1--create--issue-a-quotation)
5. [Sequence Diagram 2 — Confirm a Booking](#5-sequence-diagram-2--confirm-a-booking)
6. [Activity Diagram — End-to-End Quotation & Booking Workflow](#6-activity-diagram--end-to-end-quotation--booking-workflow)
7. [Booking Lifecycle State-Machine Diagram](#7-booking-lifecycle-state-machine-diagram)
8. [Cohesion & Coupling Justification (Quotation vs. Capacity Scheduling)](#8-cohesion--coupling-justification-quotation-vs-capacity-scheduling)
9. [Cross-Artefact Consistency Verification Matrix](#9-cross-artefact-consistency-verification-matrix)

---

## 1. Proposed System Architecture (`DEC-06`)

CaterPro Release 1 adopts a **Modular Layered Client–Server Web Architecture** (per College Notes Day 16 §3.1–3.2, pp. 2–3), balancing separation of concerns, testability, and server-side security without premature microservices complexity (Day 16 §8, p. 5).

![CaterPro Layered Client-Server Architecture](diagrams/07_architecture_layered_caterpro.svg)

*Figure 1: Layered Client–Server Component Architecture ([07_architecture_layered_caterpro.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/07_architecture_layered_caterpro.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/07_architecture_layered_caterpro.png))*

### Architectural Layers & Responsibilities
1. **Presentation Layer (Client Browser UI):** Role-specific browser views (`Owner / Admin Console`, `Sales Quotation & Booking UI`, `Kitchen Schedule & Checklist UI`). Performs input hygiene only; never trusted for final capacity locking or RBAC (`NFR-05`, `NFR-06`).
2. **Application & API Gateway Layer:** Authenticates sessions via `RBAC Auth & Audit Filter`, routes HTTP/JSON commands to controllers, and guarantees every mutation passes role checks before reaching domain services.
3. **Domain Services Layer (5 Cohesive Modules + Cross-Cutting Security):** `MasterData`, `Quotation`, `Booking & Capacity`, `Payment`, and `Checklist` collaborate strictly through narrow service interfaces (`IPriceLookup`, `ICapacityQuery`).
4. **Persistence & Infrastructure Layer:** Single ACID relational database enforcing row-level/serializable locks on `(teamId, eventDate)` plus PDF export and alert dispatchers.
5. **Release 2 Extension Seam:** The deferred `Online Customer Portal` (`DEC-02`) connects cleanly as a new future client consumer of `API Gateway` without re-architecting core Quotation or Capacity domain rules.

---

## 2. Use-Case Diagram & Element Analysis

![CaterPro Use Case Diagram](diagrams/01_use_case_caterpro.svg)

*Figure 2: CaterPro Release 1 Use-Case Diagram ([01_use_case_caterpro.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/01_use_case_caterpro.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/01_use_case_caterpro.png))*

### Key Elements & Relationships
- **System Boundary (`CaterPro Release 1 — Internal Quotation & Booking System`):** Strictly encloses internal Release 1 goals (`UC-01` through `UC-11`), visually separating deferred Release 2 self-service (`UC-EXT-01`).
- **Actors (Exact Match to SRS §2.3):**
  - `Owner / Manager`: Executes `UC-01` (Master Data), `UC-09` (Audit Trail/Alerts), `UC-10` (Discount/Capacity Overrides), `UC-11` (Schedule & Payment Views).
  - `Sales Staff`: Executes `UC-02` (Create Quotation), `UC-03` (Issue & Export PDF), `UC-04` (Availability Check), `UC-05` (Create/Confirm Booking), `UC-06` (Reschedule/Cancel), `UC-07` (Record Payments), `UC-11` (Calendar).
  - `Kitchen Team Lead`: Executes `UC-04` (Capacity Check), `UC-08` (Event Checklists), `UC-11` (Kitchen Schedule).
  - `PDF & Notification Engine <<System>>`: Secondary actor invoked by `UC-03` and `UC-09`.
  - `Customer`: Explicitly marked outside Release 1 direct boundary as indirect stakeholder (`DEC-02`).
- **`<<include>>` vs. `<<extend>>` Discipline (Day 17 §4, p. 2):**
  - `UC-02 ..> UC-04 <<include>>`: Creating a quotation always runs an advisory availability check.
  - `UC-05 ..> UC-04 <<include>>` and `UC-05 ..> UC-07 <<include>>`: Confirming a booking mandates strict team lock and `≥ 25%` advance verification.
  - `UC-05 ..> UC-08 <<include>>`: Booking confirmation automatically generates the event checklist.
  - `UC-10 ..> UC-02 <<extend>>`: Owner price override occurs conditionally only when a non-standard discount is requested.

---

## 3. Domain & Service Class Diagram

![CaterPro Class Diagram](diagrams/02_class_diagram_caterpro.svg)

*Figure 3: CaterPro Domain & Service Class Diagram ([02_class_diagram_caterpro.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/02_class_diagram_caterpro.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/02_class_diagram_caterpro.png))*

### Module & Class Breakdown
1. **MasterData Module:** `MenuPackage` aggregates (`0..*` to `1..*`) `MenuItem`; `MenuItem` (`1`) links to versioned `PriceSchedule` (`1..*`); `MasterDataService` implements `IPriceLookup`.
2. **Quotation Module:** `Customer` (`1`) receives `Quotation` (`0..*`); `Quotation` (`1`) **composes** (`*--`) `QuotationLineItem` (`1..*`) containing `unitPriceSnapshot` so line items cannot exist independently and remain immune to future master-price changes (`NFR-01`).
3. **Booking & Capacity Module:** `KitchenTeam` (`1`) schedules `CapacityAllocation` (`0..*`); `EventBooking` (`1`) reserves `CapacityAllocation` (`0..1`) and optionally references originating `Quotation` (`0..1`). `CapacityService` implements `ICapacityQuery` and isolates locking mechanics inside `validateRulesAndAllocate()`.
4. **Payment Module:** `EventBooking` (`1`) **composes** (`*--`) `PaymentRecord` (`0..*`); `PaymentRecord.verifyMinimumAdvance(totalAmount)` enforces the `≥ 25%` rule (`ASM-04`).
5. **Checklist Module:** `EventBooking` (`1`) **composes** (`*--`) `EventChecklist` (`0..1`), which in turn **composes** (`1..*`) `ChecklistItem` (`FR-08`).
6. **Security & Audit Module:** `StaffUser` (`1`) triggers append-only `AuditLog` (`0..*`).

---

## 4. Sequence Diagram 1 — Create & Issue a Quotation

![Sequence Diagram Create Quotation](diagrams/03_sequence_create_quotation.svg)

*Figure 4: Sequence Diagram — Create & Issue Quotation ([03_sequence_create_quotation.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/03_sequence_create_quotation.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/03_sequence_create_quotation.png))*

### Behavioral Walkthrough & Design Rationale
1. **Validation First (`alt` Guard):** `QuotationService.createQuotation()` runs `validateGuestAndDateBounds()` immediately. Invalid guest counts (`< 20` or `> 1,000`) or invalid event dates (`< 3` or `> 365` days) return inline errors before any pricing or DB query executes (`NFR-03`).
2. **Loosely Coupled Advisory Check:** `QuotationService` calls `ICapacityQuery.checkAdvisoryAvailability(eventDate, guestCount)`. Crucially, **no lock is acquired** during quoting—multiple sales staff can quote tentative customers for the same date without falsely blocking kitchen capacity.
3. **Zero Stale Pricing (`loop`):** For every selected dish/package, `QuotationService` invokes `IPriceLookup.fetchActivePrice(itemId, eventDate)` and passes `activeUnitPrice` into `Quotation.addLineItem()`.
4. **Snapshot Freezing (`opt`):** When `Sales Staff` calls `issueAndExport()`, `Quotation.issueQuote()` freezes `unitPriceSnapshot`, sets 7-day `validUntil`, invokes `exportPDF()`, and records `AuditLog.record()`.

---

## 5. Sequence Diagram 2 — Confirm a Booking

![Sequence Diagram Confirm Booking](diagrams/04_sequence_confirm_booking.svg)

*Figure 5: Sequence Diagram — Confirm a Booking ([04_sequence_confirm_booking.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/04_sequence_confirm_booking.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/04_sequence_confirm_booking.png))*

### Behavioral Walkthrough & Double-Booking Prevention
1. **Advance Payment Gate (Outer `alt`):** `BookingService.confirmBooking()` invokes `PaymentService.recordPayment()` and verifies `PaymentRecord.verifyMinimumAdvance(totalAmount)`. If `< 25%`, confirmation is rejected cleanly and the booking remains `PROVISIONAL`.
2. **Atomic Kitchen Capacity Lock (Inner `alt`):** Once advance `≥ 25%` passes, `CapacityService.validateRulesAndAllocate()` runs inside an **ACID relational database transaction lock** on `(teamId, eventDate)`:
   - Checks `KitchenTeam.supportsGuestCount(guestCount)` (`LARGE` for `150–1,000`, `STANDARD` for `20–149`).
   - If the required team (such as the sole Large Kitchen Team) is already `LOCKED`, throws `CapacityConflictException`, rolls back confirmation, and displays alternate dates (`NFR-05`).
   - If available, creates `CapacityAllocation(LOCKED)`, transitions `EventBooking.confirmBooking()` (`PROVISIONAL → CONFIRMED`), triggers `ChecklistService.createChecklistForBooking()` (`FR-08`), and logs `AuditLog.record()`.

---

## 6. Activity Diagram — End-to-End Quotation & Booking Workflow

![Activity Diagram Quotation and Booking](diagrams/05_activity_quotation_booking.svg)

*Figure 6: Swimlane Activity Diagram — End-to-End Workflow ([05_activity_quotation_booking.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/05_activity_quotation_booking.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/05_activity_quotation_booking.png))*

### Workflow Highlights
- **Four Swimlanes:** Clearly separates human responsibilities (`Sales Staff`, `Owner / Manager`, `Kitchen Team Lead`) from automated validations (`CaterPro System`).
- **Labeled Decision Guards:** Every decision diamond carries explicit mutually exclusive guards (`[no]` / `[yes]`, `[no / expired]`, `[no - team conflict]`) per Day 17 §7 (pp. 3–4).
- **Concurrency Fork/Join:** Upon confirmation, `Record PaymentRecord`, `Auto-generate EventChecklist`, and `Write immutable AuditLog` execute cleanly in a `fork` block before handing off to `Kitchen Team Lead`.

---

## 7. Booking Lifecycle State-Machine Diagram

![Booking State Machine Diagram](diagrams/06_state_booking_lifecycle.svg)

*Figure 7: Booking Lifecycle State-Machine Diagram ([06_state_booking_lifecycle.puml](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/06_state_booking_lifecycle.puml) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/06_state_booking_lifecycle.png))*

### State Invariants & Capacity Semantics
| State | Capacity Allocation Held? | Permitted Transitions Out | Guard / Action |
|---|---|---|---|
| **`Quoted`** | None (advisory check only) | `→ Provisional`, `→ Expired`, `→ Cancelled` | Freezes `unitPriceSnapshot`; 7-day `validUntil`. |
| **`Provisional`** | `HELD` (48h temporary hold) | `→ Confirmed`, `→ Expired`, `→ Cancelled` | Expires after 48h without `≥ 25%` advance; releases hold. |
| **`Confirmed`** | `LOCKED` (strict team lock) | `→ InPreparation`, `→ Cancelled` | Cancellation invokes `releaseAllocation()` and logs `AuditLog`. |
| **`InPreparation`** | `LOCKED` | `→ Completed`, `→ Cancelled` (Owner auth) | Kitchen Team Lead executes `EventChecklist` tasks. |
| **`Completed` / `Expired` / `Cancelled`** | `RELEASED` / None | Final States (`[*]`) | Preserves immutable audit, payment, and historical records. |

---

## 8. Cohesion & Coupling Justification (Quotation vs. Capacity Scheduling)

Per `SWE PS 1.png` Objectives and College Notes Day 15 (§10–13, pp. 4–6), modular quality is evaluated using the **7-level Cohesion** and **7-level Coupling** hierarchies:

### 8.1 Why Each Module Achieves High (Functional) Cohesion
- **Quotation Module (`Functional Cohesion` — Highest Level):** Every element (`Quotation`, `QuotationLineItem`, `QuotationService`) focuses solely on building, price-locking, totaling, and exporting customer menu quotations. It does **not** manage kitchen shift assignments, track bank deposit references, or mutate preparation checklists.
- **Booking & Capacity Module (`Functional Cohesion`):** `CapacityService` deals strictly with kitchen-tier matching (`Large` vs. `Standard`), date-bounds enforcement, and atomic slot locking (`CapacityAllocation`), while `BookingService` strictly coordinates event lifecycle transitions.
- **Payment & Checklist Modules (`Functional Cohesion`):** Payment validation (`≥ 25%` advance, receipt uniqueness) lives exclusively inside `PaymentService`/`PaymentRecord`, and preparation task workflows live exclusively inside `ChecklistService`/`EventChecklist`. We avoided Day 15's classic anti-pattern of a monolithic `"EventManager"` class (`Coincidental` or `Procedural` cohesion).

### 8.2 How Quotation and Capacity Scheduling Are Loosely Coupled
If `Quotation` directly queried `CapacityAllocation` tables, checked `KitchenTeam` internals, or created locks during quoting (Common, Content, or Stamp coupling — Day 15 §11), any change to kitchen staffing rules (e.g., hiring a second Large Kitchen Team later) would break quotation code, and drafting tentative quotes would block real bookings.

Instead, CaterPro achieves **Data / Message Coupling (Lowest/Best Coupling)**:
1. **Interface Segregation (`ICapacityQuery`):** `QuotationService` interacts with `Booking & Capacity` *exclusively* through a single read-only interface method: `checkAdvisoryAvailability(eventDate: Date, guestCount: Integer): AvailabilityStatusDTO`.
2. **Minimal Primitive/DTO Exchange (Data Coupling — Level 6):** Only `eventDate` and `guestCount` pass in (no full `EventBooking` or `KitchenTeam` entities—avoiding **Stamp Coupling**), and only a lightweight status DTO (`isAvailable`, `requiredTeamTier`, `warningNote`) returns.
3. **Zero Shared Mutable State:** `QuotationService` holds **no** reference to `CapacityAllocation` or `KitchenTeam` and **never** acquires locks; strict locking belongs strictly to `CapacityService.validateRulesAndAllocate()` when `BookingService` confirms an event.
4. **Independent Evolution:** Adding a third `Standard Team` or changing wedding prep-bay constraints in `CapacityService` requires **zero code changes** inside `QuotationService` or `MasterDataService`.

---

## 9. Cross-Artefact Consistency Verification Matrix

| Verification Check (`AGENTS.md` §5.B) | Verification Result | Cross-Check Evidence |
|---|---|---|
| Actors match SRS User Classes | **Verified (100%)** | `Owner / Manager`, `Sales Staff`, `Kitchen Team Lead` identical in SRS §2.3, Use Case Diagram, and Activity Swimlanes; `Customer` consistently marked deferred (`DEC-02`). |
| Sequence Diagram classes exist in Class Diagram | **Verified (100%)** | `QuotationService`, `IPriceLookup`, `ICapacityQuery`, `Quotation`, `QuotationLineItem`, `BookingService`, `CapacityService`, `KitchenTeam`, `CapacityAllocation`, `PaymentService`, `PaymentRecord`, `EventBooking`, `ChecklistService`, `AuditLog` all defined in Class Diagram. |
| Every Sequence message matches Class Operations | **Verified (100%)** | `fetchActivePrice()`, `checkAdvisoryAvailability()`, `addLineItem()`, `computeLineTotal()`, `calculateTotals()`, `issueQuote()`, `exportPDF()`, `record()`, `getRemainingBalance()`, `recordPayment()`, `verifyMinimumAdvance()`, `validateRulesAndAllocate()`, `supportsGuestCount()`, `lock()`, `confirmBooking()`, `createChecklistForBooking()` all match exact signatures. |
| State Machine agrees with Activity, SRS & Decision Table | **Verified (100%)** | `Quoted`, `Provisional`, `Confirmed`, `InPreparation`, `Completed`, `Cancelled`, `Expired` and guards (`20–1000` guests, `3–365` days, `>=25%` advance, team lock/release) match SRS §3.4 and Test Plan Decision Table (`DT-R1`–`DT-R8`). |
