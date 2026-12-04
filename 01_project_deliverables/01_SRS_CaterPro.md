# CaterPro — Software Requirements Specification (SRS)

**Document ID:** `CATERPRO-SRS-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0 (Baseline Approved for Design & Verification)  
**Date:** 2026-12-04  
**Standards Alignment:** IEEE Std 830-1998 Structure + College Notes Day 13 Common 10-Section SRS Cross-Map  
**Related Artefacts:** [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) | [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md) | [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md) | [RTM_CaterPro.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/RTM_CaterPro.xlsx)

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Overall Description](#2-overall-description)
3. [Specific Requirements](#3-specific-requirements)
   - [3.1 External Interface Requirements](#31-external-interface-requirements)
   - [3.2 Functional Requirements (Exactly 11 FRs)](#32-functional-requirements-exactly-11-frs)
   - [3.3 Non-Functional Requirements (Exactly 6 Measurable NFRs)](#33-non-functional-requirements-exactly-6-measurable-nfrs)
   - [3.4 Business Rules](#34-business-rules)
   - [3.5 Data Requirements](#35-data-requirements)
4. [MoSCoW Prioritisation & Customer Portal Scope Deferral](#4-moscow-prioritisation--customer-portal-scope-deferral)
5. [Elicitation Findings, Acceptance Criteria & Requirements Management](#5-elicitation-findings-acceptance-criteria--requirements-management)
6. [Appendix A: IEEE 830 to Day 13 Common SRS Cross-Map](#6-appendix-a-ieee-830-to-day-13-common-srs-cross-map)
7. [Appendix B: Requirements Traceability Matrix (RTM)](#7-appendix-b-requirements-traceability-matrix-rtm)

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) establishes the complete, unambiguous, testable baseline of functional, non-functional, interface, data, and business-rule requirements for **CaterPro (Release 1 — Internal System)**, a quotation, capacity-checked booking, advance payment tracking, and event-checklist management system for an event catering company handling approximately 600 events annually.

Intended audiences (per Day 13 §3, p. 2):
- **Catering Company Owner / Sponsor:** Validates business-goal alignment (`₹9,72,000/year` quotation-loss elimination, zero double-bookings, Customer Portal Release 2 boundary).
- **Sales Staff & Kitchen Team Lead:** Confirm daily quotation, scheduling, payment, and preparation workflows.
- **Software Architect & Developers:** Design modular components, interfaces, database locks, and UML artefacts.
- **QA / Test Engineers:** Derive Boundary Value Analysis (BVA), Equivalence Partitioning (EP), Decision Table, and non-functional verification suites.
- **Project Manager:** Maintain requirement baselines, change control, and traceability.

### 1.2 Scope (Release 1 In-Scope vs. Out-of-Scope)
**In-Scope (CaterPro Release 1 — 32 Working Days Baseline):**
1. Centralized Menu & Price Master Data management with effective-date versioning (`FR-01`).
2. Menu-based Quotation calculation pulling active master prices with snapshot locking and PDF export (`FR-02`, `FR-03`).
3. Real-time Event Date & Kitchen Team capacity availability validation (`FR-04`).
4. Provisional and Confirmed Event Booking management with server-side atomic locking preventing double-booking of the single Large Kitchen Team (`FR-05`, `FR-06`).
5. Advance deposit (`≥ 25%`) and balance payment tracking with receipt metadata (`FR-07`).
6. Event preparation checklist generation and task tracking (`FR-08`).
7. Role-Based Access Control (RBAC), immutable audit logs, operational schedule/payment views, and conflict/expiry alerts (`FR-09`, `FR-10`, `FR-11`).

**Explicitly Out-of-Scope for Release 1 (`DEC-02`):**
- **Online Customer Self-Service Portal (`FR-EXT-01`):** Estimated at **+25 additional development days**. Deferred to **Release 2** (`Won't Have This Time` in MoSCoW) because internal pricing and kitchen-capacity workflows must stabilize first, staff specifically requested internal reliability prior to public exposure, and external authentication/PII exposure would compromise the 32-day schedule.
- Accounting general-ledger replacement, third-party payment gateway settlement, and ingredient-level warehouse ERP inventory are excluded from Release 1.

### 1.3 Definitions, Acronyms, and Abbreviations
| Term | Definition |
|---|---|
| **Booking State** | Lifecycle status of a customer event: `Quoted`, `Provisional`, `Confirmed`, `InPreparation`, `Completed`, `Cancelled`, `Expired`. |
| **Large Kitchen Team** | The company's single specialized brigade required for large events (`150`–`1,000` guests per `ASM-02`). |
| **Standard Kitchen Team** | Two general catering teams handling corporate lunches/smaller functions (`20`–`149` guests per `ASM-02`). |
| **Price Snapshot** | Immutable copy of menu unit prices captured inside `QuotationLineItem` at quote issuance (`ISSUED`) so later master-price updates do not alter an active sent quote. |
| **MoSCoW** | Prioritisation scale: *Must Have*, *Should Have*, *Could Have*, *Won't Have This Time*. |
| **RTM** | Requirements Traceability Matrix linking requirements to design and test cases. |

### 1.4 References
- Case Study No. 130 Problem Statement: [SWE PS 1.png](file:///Users/danishshaikh1423/SWE%20Case%20Study/SWE%20PS%201.png), [SWE PS 2.png](file:///Users/danishshaikh1423/SWE%20Case%20Study/SWE%20PS%202.png).
- College Notes Module II (Days 9–14): RE Process, FR/NFR, Elicitation, Analysis/MoSCoW, SRS, Validation & Feasibility.
- Project Governance: [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md), [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md).

### 1.5 Overview
Section 2 describes product context, user classes, operating environment, constraints, and assumptions. Section 3 states external interfaces, exactly **11 functional requirements**, **6 measurable non-functional requirements**, business rules, and data rules. Sections 4–7 provide MoSCoW rationale, elicitation summary, IEEE 830-to-Day 13 mapping, and the RTM.

---

## 2. Overall Description

### 2.1 Product Perspective
CaterPro replaces a fragmented manual workflow consisting of **Microsoft Word quotation templates** (causing 18% outdated-price errors across 600 annual events), **scattered rate spreadsheets**, and a **physical booking diary** (causing two double-bookings of the single Large Kitchen Team last year). CaterPro operates as a proposed **Modular Layered Client–Server Web Application** (`DEC-06`, `ASM-07`) with a central ACID relational database enforcing server-side transactional locks.

### 2.2 Product Functions Summary
1. Authoritative Menu & Price Master Catalog (`MasterData` module).
2. Automated Menu-Based Quotation Builder & PDF Exporter (`Quotation` module).
3. Kitchen-Capacity Rule Engine & Event Booking Lifecycle Manager (`BookingCapacity` module).
4. Advance & Balance Payment Ledger (`Payment` module).
5. Event Preparation Checklist Coordinator (`Checklist` module).
6. RBAC Security, Audit Trail & Operational Views (`SecurityAudit` cross-cutting layer).

### 2.3 User Classes and Characteristics (Consistent with UML Actors)
| User Class / Actor | Technical Proficiency | Primary System Responsibilities | Release 1 Access |
|---|---|---|---|
| **Owner / Manager** (`OWNER`) | Moderate | Manages Menu & Price Master Data, approves price discounts or exceptional overrides, reviews revenue/audit/payment summaries. | Direct Authenticated Login |
| **Sales Staff** (`SALES`) | Moderate | Creates/manages customer records, generates and exports quotations, checks kitchen availability, creates bookings, logs advance/balance payments. | Direct Authenticated Login |
| **Kitchen Team Lead** (`KITCHEN_LEAD`) | Basic–Moderate | Views daily/monthly confirmed event schedule & team allocations, generates/assigns/completes event prep checklists, updates prep status. | Direct Authenticated Login |
| **Customer** *(Indirect Stakeholder)* | Varied | Submits event requests, receives exported PDF quotations, pays advances via Sales Staff. **Direct portal login deferred to Release 2 (`DEC-02`).** | Indirect (via Sales Staff in Rel 1) |

### 2.4 Operating Environment (`ASM-07`)
- **Client Tier:** Standard modern desktop/tablet web browsers (Chrome, Safari, Edge) on catering office terminals and kitchen tablets over internal office Wi-Fi / broadband.
- **Application Tier:** Server-side web API & domain engine enforcing RBAC authentication, business validation, and database transactions (never trusting browser-side button states for capacity locks, per Day 28 p. 2).
- **Data Tier:** ACID-compliant relational database supporting row-level/serializable locks on `(teamId, eventDate)`.

### 2.5 Design and Implementation Constraints
- **Fixed Schedule Baseline (`SWE PS 1.png`):** Release 1 must execute within the **32-working-day** CPM baseline; Customer Portal (`+25` dev days) cannot be absorbed into Release 1.
- **No Unlogged Price Overrides (`NFR-01`):** Base menu prices must come strictly from active `PriceSchedule` records.
- **Server-Side Concurrency Enforcement (`NFR-05`):** Double-booking protection must be enforced inside database transactions, not solely in UI validation.
- **Source Separation (`AGENTS.md` §9):** Business thresholds missing from `SWE PS 1.png` (`20–149` / `150–1,000` guest bands, `3–365` day lead window, `≥ 25%` advance threshold) are documented in [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md).

### 2.6 Assumptions and Dependencies
- Governed by `ASM-01` through `ASM-09` in [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md).
- **Critical Dependency (`SWE PS 1.png`):** Quotation Module development (`10 days`) cannot begin until Price and Menu Master Data (`8 days`) completes (`M1: Master Data Ready` at Day 13).

---

## 3. Specific Requirements

### 3.1 External Interface Requirements
- **User Interfaces:** Role-tailored browser screens: (a) Master Menu & Price Editor (`Owner`); (b) Quotation Builder with live advisory availability badge (`Sales`); (c) Booking Calendar & Payment Ledger (`Sales`/`Owner`); (d) Kitchen Schedule & Checklist Board (`Kitchen Lead`). Inline field validation messages clearly state corrective actions (Day 13 `NFR-USE-01`).
- **Software Interfaces:** Internal service interface contracts (`IPriceLookup`, `ICapacityQuery`) decoupling `Quotation` from `MasterData` and `BookingCapacity`; PDF rendering engine for downloadable customer quotations and payment receipts.
- **Hardware & Communications Interfaces:** HTTPS (`TLS 1.2+`) between client browser and server; standard local/network printer support for kitchen checklists and client quotes.

### 3.2 Functional Requirements (Exactly 11 FRs)

*Table 3.1 — CaterPro Release 1 Functional Requirements Catalogue (11 FRs)*

| Req ID | Title & Requirement Statement ("The system shall...") | Source | Priority |
|---|---|---|---|
| **`FR-01`** | **Menu and Price Master Data Management:** The system shall allow an authenticated `Owner / Manager` to create, update, activate, and deactivate `MenuItem`, `MenuPackage`, and `PriceSchedule` records with unit prices and `effectiveFrom`/`effectiveTo` dates, recording every change in `AuditLog`. | `SWE PS 1.png`; Owner Interview | **Must Have** |
| **`FR-02`** | **Menu-Based Quotation Calculation Using Active Master Prices:** The system shall allow `Sales Staff` to create a `Quotation` by selecting a `Customer`, `eventDate`, `guestCount`, and menu items/packages, automatically retrieving current unit prices from `PriceSchedule` via `IPriceLookup` and computing line totals, taxes, and grand total without permitting arbitrary manual base-price editing. | `SWE PS 1.png` (Word stale-price problem); Sales Interview | **Must Have** |
| **`FR-03`** | **Quotation Price-Snapshot Locking, Validity & PDF Export:** When `Sales Staff` transitions a `Quotation` to `ISSUED`, the system shall freeze `unitPriceSnapshot` values on all `QuotationLineItem` records, assign a 7-day `validUntil` expiry date, prevent further edits to issued quotes (requiring a new quote version for revisions), and export a formatted printable PDF quotation. | `SWE PS 1.png`; `ASM-04` | **Must Have** |
| **`FR-04`** | **Event Date & Kitchen-Capacity Availability Validation:** The system shall evaluate `guestCount` (`20–1,000` per `ASM-02`), `eventDate` booking lead time (`3–365` calendar days ahead per `ASM-03`), and active `KitchenTeam` allocations on that date (`1` Large Team for `150–1,000` guests; `2` Standard Teams for `20–149` guests) to return explicit availability status and capacity conflict warnings during quoting and booking. | `SWE PS 1.png` (capacity check & BVA); Kitchen Lead | **Must Have** |
| **`FR-05`** | **Booking Creation & Server-Side Double-Booking Prevention:** The system shall allow `Sales Staff` to create an `EventBooking` (from an `ISSUED` quotation or direct entry) and confirm it only after `CapacityService` acquires a server-side transactional database lock on an available matching `KitchenTeam` for `eventDate`, strictly blocking any second concurrent or overlapping booking for the single Large Kitchen Team. | `SWE PS 1.png` (twice double-booked); Day 28 p. 2 | **Must Have** |
| **`FR-06`** | **Booking Lifecycle State Transitions, Rescheduling & Cancellation:** The system shall enforce valid `EventBooking` state transitions across `Quoted`, `Provisional` (48-hour hold), `Confirmed`, `InPreparation`, `Completed`, `Cancelled`, and `Expired`, automatically releasing any held or locked `CapacityAllocation` upon `Cancelled` or `Expired` transition and recording an `AuditLog` entry. | `SWE PS 1.png` (State diagram); Day 17 | **Must Have** |
| **`FR-07`** | **Advance Deposit & Balance Payment Tracking:** The system shall allow `Sales Staff` to record `PaymentRecord` entries (amount, mode, receipt reference number, timestamp), require cumulative verified advance payments of **`≥ 25%` of quoted `totalAmount`** (`ASM-04`) to transition a booking to `Confirmed`, and automatically recompute `advancePaid` and `balanceDue`. | `SWE PS 1.png` (advance payment tracking); Owner | **Must Have** |
| **`FR-08`** | **Event Preparation Checklist Generation & Task Tracking:** Upon booking transition to `Confirmed`, the system shall automatically generate an `EventChecklist` populated with standard preparation `ChecklistItem` tasks matched to guest tier and menu category, and allow `Kitchen Team Lead` to assign tasks, mark completion timestamps, and track percentage completion. | `SWE PS 1.png` (event checklists); Kitchen Lead | **Should Have** |
| **`FR-09`** | **Role-Based Access Control (RBAC) & Immutable Audit Logging:** The system shall authenticate `StaffUser` accounts across three distinct roles (`OWNER`, `SALES`, `KITCHEN_LEAD`), restrict privileged actions (master-price updates and discount overrides restricted to `OWNER`; payment logging restricted to `SALES`/`OWNER`; checklist execution to `KITCHEN_LEAD`), and write immutable `AuditLog` entries for all price, override, payment, and booking-state events. | `SWE PS 1.png` Stakeholders; Day 13 `NFR-SEC-01` | **Must Have** |
| **`FR-10`** | **Event Calendar, Kitchen Schedule & Payment Summary Views:** The system shall provide searchable daily, weekly, and monthly views displaying confirmed/provisional bookings, `KitchenTeam` utilization (`Large` vs. `Standard` slots free), and outstanding `balanceDue` payment filters to replace the physical booking diary. | `SWE PS 1.png` (diary replacement); Sales & Kitchen | **Should Have** |
| **`FR-11`** | **Expiring Quote, Provisional Timeout & Checklist Readiness Alerts:** The system shall generate operational alerts for quotations within 24 hours of expiry, `Provisional` holds exceeding 48 hours without ≥25% advance, bookings with overdue balances, and `Confirmed` events within 48 hours of `eventDate` having incomplete `EventChecklist` items, while permitting `OWNER` to log approved discount/capacity overrides. | `SWE PS 1.png`; Operational governance | **Could Have** |

*Explicit Deferred Scope Item (Not counted in the 11 Release 1 FRs):*
- **`FR-EXT-01` [Won't Have This Time — Release 2]:** Online Customer Self-Service Portal (`+25` dev days) allowing customers to browse menus, build draft inquiries, and track booking status online (`DEC-02`).

---

### 3.3 Non-Functional Requirements (Exactly 6 Measurable NFRs)

Per `SWE PS 1.png`, `SWE PS 2.png`, `AGENTS.md` §5.A, and Day 10 §5–6, every NFR carries an ID, measurable target, measurement method, verification method, and rationale.

*Table 3.2 — Measurable Non-Functional Requirements (6 NFRs)*

| NFR ID | Category | Requirement & Measurable Target | Measurement Method | Verification Method | Rationale |
|---|---|---|---|---|---|
| **`NFR-01`** | **Price Accuracy & Currency** | **100%** of newly created `QuotationLineItem` rows shall retrieve unit prices directly from active `PriceSchedule` records (`0%` stale-price lookups), and approved `Owner` master-price updates shall become active for all subsequent draft quotes within **`≤ 5 seconds`**. | Automated price-freshness timestamp delta check and log audit comparing quoted line rate vs. active `PriceSchedule` rate at creation time. | Integration & system test (`TC-NFR01-01`, `TC-NFR01-02`) updating a master dish price and verifying immediate draft quote reflection while issued quotes stay locked. | Directly eliminates the `18%` outdated-price error rate causing an estimated `₹9,72,000/yr` loss. |
| **`NFR-02`** | **Availability** | CaterPro Release 1 shall maintain **`≥ 99.5%` scheduled availability** (`≤ 2.1 hours` unscheduled downtime per 30-day month) during core catering sales and kitchen hours (`08:00–22:00 IST`), excluding pre-announced maintenance windows (`≤ 2 hours/month` outside peak hours). | Monthly uptime calculation from automated HTTP `/health` endpoint probes sampled every 60 seconds (`Uptime % = Available Minutes ÷ Total Scheduled Minutes × 100`, Day 20 p. 3). | Operational SLA audit & simulated service-restart failover inspection (`VER-NFR02-01`). | Sales calls and kitchen prep checks happen daily; downtime risks reverting staff to paper diaries. |
| **`NFR-03`** | **Usability** | **`≥ 90%`** of representative staff (`Sales Staff` and `Kitchen Team Lead`) shall complete a standard end-to-end task (*create 5-item quote → check capacity → record ≥25% advance → confirm booking*) in **`≤ 3 minutes`** with **`≤ 1` recoverable validation error** and zero facilitator intervention after the 3-day training (`H`). | Timed task-completion observation & error count during User Acceptance Testing (UAT) across ≥10 test scenarios/staff trials (Day 10 p. 3 pattern). | UAT Usability Protocol & Checklist (`VER-NFR03-01`) during Testing (`G`) / Staff Training (`H`). | Directly mitigates Risk `R-02` (staff resistance) by making CaterPro measurably faster than Word + diary. |
| **`NFR-04`** | **Response Performance** | The **`95th percentile (p95)` server response time** for quotation total calculation, kitchen capacity check, and booking confirmation API calls shall be **`≤ 2.0 seconds`** under a simulated peak internal workload of **`20 concurrent staff sessions`** (with database of ≥ 3,000 historical bookings). | Automated load-test timing script measuring server request-to-response latency percentiles (`p50`, `p95`, `p99`) across 500 simulated requests (Day 13 `NFR-PERF-01`). | Performance load test (`TC-NFR04-01`) in staging environment prior to M3 sign-off. | Replaces vague "shall be fast" with testable latency SLA supporting smooth live customer phone quoting. |
| **`NFR-05`** | **Reliability & Concurrency Integrity** | Under concurrent booking submissions for the same `eventDate` and guest tier, **`0` double-bookings** (`0%` failure rate) of the single Large Kitchen Team (or `> 2` Standard Teams) shall occur, enforced strictly via server-side ACID database locking. | Concurrent thread/race stress test firing simultaneous `confirmBooking()` requests for the last remaining team slot on identical `eventDate`. | Concurrency stress test (`TC-NFR05-01`) asserting exactly 1 `201 Confirmed` and `N-1` `409 Conflict` responses. | Directly prevents recurrence of last year's two catastrophic Large Kitchen Team double-bookings. |
| **`NFR-06`** | **Security & Auditability** | **`100%`** of protected server actions shall verify authenticated RBAC roles (`OWNER`, `SALES`, `KITCHEN_LEAD`), denying `100%` of unauthorized cross-role mutations (HTTP `403`), and recording **`100%`** of price edits, overrides, payments, and cancellations in an append-only `AuditLog` within the same transaction. | Role-permission authorization test matrix + database trigger/log completeness check verifying zero unlogged mutations. | Security negative tests (`TC-NFR06-01`, `TC-NFR06-02`) attempting unauthorized price edits & verifying audit records. | Protects pricing integrity, prevents unapproved discounting, and ensures financial accountability. |

---

### 3.4 Business Rules
1. **`BR-01` (Guest Count Bounds — `ASM-02`):** Valid catering events require `20 ≤ guestCount ≤ 1,000`. Counts `< 20` or `> 1,000` are rejected at quote and booking entry.
2. **`BR-02` (Kitchen Team Tiering — `ASM-02`):**
   - `20 ≤ guestCount ≤ 149`: Requires **`1` Standard Kitchen Team** (`2` Standard Teams exist → max `2` concurrent Standard events per `eventDate`).
   - `150 ≤ guestCount ≤ 1,000`: Requires the company's **only `1` Large Kitchen Team** (`1` Large Team exists → max `1` Large event per `eventDate`).
3. **`BR-03` (Event Date Lead Window — `ASM-03`):** `eventDate` must fall between `currentDate + 3 days` and `currentDate + 365 days` inclusive. Same-day, past, `< 3`-day, or `> 365`-day dates are rejected (except documented `OWNER` emergency override under `FR-11`).
4. **`BR-04` (Quotation Snapshot Immutability):** Issuing a quotation locks `unitPriceSnapshot` for `7` calendar days. Master price revisions apply only to newly created or unissued `DRAFT` quotes.
5. **`BR-05` (Minimum Advance Rule — `ASM-04`):** Transitioning an `EventBooking` from `Provisional` to `Confirmed` requires cumulative verified `PaymentRecord` deposits `≥ 25%` of `totalAmount` **AND** successful acquisition of a `LOCKED` `CapacityAllocation`.
6. **`BR-06` (Capacity Release on Cancellation/Expiry):** Transitioning any `Provisional` or `Confirmed` booking to `Expired` or `Cancelled` immediately sets `CapacityAllocation.allocationStatus = RELEASED`, returning that team slot to the available pool.

---

### 3.5 Data Requirements
Core relational entities (matching Class Diagram `02_class_diagram_caterpro`):
- `MenuItem(itemId, name, category, isActive)` and `MenuPackage(packageId, title, tierType, isActive)`
- `PriceSchedule(priceId, targetId, unitPrice, effectiveFrom, effectiveTo)` — positive decimal `unitPrice > 0`, non-overlapping active date ranges.
- `Customer(customerId, fullName, phone, email, customerType)` — mandatory valid phone/contact.
- `Quotation(quotationId, customerId, eventDate, guestCount, status, subtotal, taxAmount, totalAmount, validUntil, createdAt)` + `QuotationLineItem(lineId, menuItemId, itemNameSnapshot, unitPriceSnapshot, quantity, lineTotal)`.
- `KitchenTeam(teamId, teamName, teamTier, maxGuestLimit, isActive)` and `CapacityAllocation(allocationId, teamId, eventDate, bookingId, allocationStatus)` — unique database constraint on `(teamId, eventDate)` where `allocationStatus IN ('HELD', 'LOCKED')`.
- `EventBooking(bookingId, quotationId, customerId, eventDate, guestCount, venueAddress, state, totalAmount, advancePaid, balanceDue)`.
- `PaymentRecord(paymentId, bookingId, amount, paymentMode, referenceNo, paidAt, isAdvance)` — unique `referenceNo` per mode to prevent duplicate entry.
- `EventChecklist(checklistId, bookingId, status, createdAt)` + `ChecklistItem(itemId, taskDescription, category, assignedTo, isCompleted, completedAt)`.
- `StaffUser(userId, name, role, isActive)` and append-only `AuditLog(logId, actorId, actionType, entityName, entityId, timestamp, details)` — minimum 7-year retention alongside financial booking records.

---

## 4. MoSCoW Prioritisation & Customer Portal Scope Deferral

| MoSCoW Band | Count | Included Requirement IDs | Justification Summary |
|---|---:|---|---|
| **Must Have** | 13 | `FR-01`, `FR-02`, `FR-03`, `FR-04`, `FR-05`, `FR-06`, `FR-07`, `FR-09`, `NFR-01`, `NFR-02`, `NFR-03`, `NFR-05`, `NFR-06` | Essential Minimum Viable Release: directly stops `₹9,72,000/yr` stale-price leakage, prevents Large Kitchen Team double-bookings, enforces advance deposits, and secures audit integrity. |
| **Should Have** | 3 | `FR-08` (Event Checklists), `FR-10` (Schedule/Dashboard), `NFR-04` (≤2s p95) | High operational value explicitly asked for by Owner & Kitchen Lead; Release 1 functions smoothly with structured checklists & views delivered within the 32-day schedule (`F = 5d`, `1d float`). |
| **Could Have** | 1 | `FR-11` (Expiring Quote / Overdue Alerts) | Helpful operational reminders delivered if sprint buffer remains after core `Must`/`Should` verification. |
| **Won't Have (This Time)** | 1 | `FR-EXT-01` (**Online Customer Portal, +25 dev days**) | **Deferred to Release 2 (`DEC-02`)**: (1) Solves zero root causes of internal stale pricing/diary double-bookings; (2) +25 dev days violates the 32-day baseline; (3) Staff explicitly requested internal stabilization first; (4) Public PII/auth exposure increases security/support risk prematurely. Full 7-dimension justification in `04_Business_Case_and_Scope_Decision.md`. |

---

## 5. Elicitation Findings, Acceptance Criteria & Requirements Management

### 5.1 Stakeholder Elicitation Synthesis (`SWE PS 1.png` Objectives & Day 11)
| Stakeholder | Elicitation Technique | Key Findings & Pain Points Captured | Derived Requirements |
|---|---|---|---|
| **Owner / Manager** | Structured Interview + Financial Sheet Review | Unhappy with ~18% outdated-price losses (`₹9,000/event`), wants advance tracking & checklists, interested in future customer portal. | `FR-01`, `FR-07`, `FR-09`, `NFR-01`, `DEC-02` |
| **Sales Staff** | Semi-Structured Interview + Word Quote / Spreadsheet Analysis | Copy-pasting old Word documents causes outdated prices; manually calling kitchen to check diary slows customer quotes; want internal tool reliable before portal. | `FR-02`, `FR-03`, `FR-04`, `FR-10`, `NFR-03`, `NFR-04` |
| **Kitchen Team Lead** | Interview + Physical Diary & Prep Sheet Inspection | Two Large Kitchen Team double-bookings caused severe last-minute chaos; paper prep checklists get lost or omit dish updates. | `FR-04`, `FR-05`, `FR-06`, `FR-08`, `NFR-05` |
| **Customers** *(Indirect)* | Sample Inquiry / Complaint Review & Survey Analysis | Complaints about slow quote turnaround, confusing revised pricing, and post-booking coordination gaps. | `FR-03` (clear PDF quote), `FR-07` (receipt clarity), `FR-EXT-01` (Rel 2) |

### 5.2 Acceptance Criteria & Change Control
- **Release 1 Acceptance Gate:** 100% of `Must Have` FRs pass system & decision-table tests; `NFR-01` (`0%` stale price) and `NFR-05` (`0` concurrent double-bookings) pass 100%; UAT usability (`NFR-03`) meets `≥ 90%` threshold; zero open Critical/High defects.
- **Change Control (`Day 14` §9):** Post-baseline changes require written Change Request → Technical & Schedule Impact Analysis (including CPM float impact) → Owner + PM approval → SRS version increment → RTM & Test Plan update.

---

## 6. Appendix A: IEEE 830 to Day 13 Common SRS Cross-Map

| IEEE 830-1998 Section | Corresponding Day 13 Common SRS Section (pp. 2–3) | Location in This Document |
|---|---|---|
| 1. Introduction (Purpose, Scope, Definitions, Refs) | §1. Introduction | Section 1 |
| 2. Overall Description (Perspective, Functions, Users, Constraints, Assumptions) | §2. Overall Description | Section 2 |
| 3.1 External Interface Requirements | §4. External Interface Requirements | Section 3.1 |
| 3.2 Functional Requirements | §3. Functional Requirements | Section 3.2 (`FR-01`–`FR-11`) |
| 3.3 / 3.5 Performance & Software System Attributes | §6. Non-Functional Requirements | Section 3.3 (`NFR-01`–`NFR-06`) |
| 3.4 Design Constraints & Business Policies | §7. Business Rules and Constraints | Section 2.5 & Section 3.4 |
| 3.2 / 3.4 Logical Database / Data Requirements | §5. Data Requirements | Section 3.5 |
| Cross-referenced UML Package | §8. Models / Use Cases | Deliverable 02 (`02_UML_and_Design_Package.md`) |
| Verification / Qualification Provisions | §9. Acceptance and Verification | Section 3.3, Section 5.2 & Deliverable 05 |
| Appendices & Traceability | §10. Appendices / Traceability | Section 6, Section 7 & `RTM_CaterPro.xlsx` |

---

## 7. Appendix B: Requirements Traceability Matrix (RTM)

*(Master dynamic version maintained in [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md) and [RTM_CaterPro.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/RTM_CaterPro.xlsx).)*

| Req ID | Type | MoSCoW | Design Module / Class | UML Coverage | Linked Test Case(s) |
|---|---|---|---|---|---|
| `FR-01` | Functional | Must | `MasterData` (`MenuItem`, `PriceSchedule`) | `UC-01`, Class, Activity | `TC-FR01-01`, `TC-FR01-02` |
| `FR-02` | Functional | Must | `Quotation` (`QuotationService`, `Quotation`) | `UC-02`, Class, Seq-Quote, Activity | `TC-FR02-01`, `TC-FR02-02`, `TC-NFR01-01` |
| `FR-03` | Functional | Must | `Quotation` (`Quotation`, `QuotationLineItem`) | `UC-03`, Class, Seq-Quote, State | `TC-FR03-01`, `TC-FR03-02` |
| `FR-04` | Functional | Must | `BookingCapacity` (`CapacityService`, `KitchenTeam`) | `UC-04`, Class, Seq-Quote, Seq-Book | `TC-BVA-G01..G09`, `TC-BVA-D01..D06`, `TC-DT-01..08` |
| `FR-05` | Functional | Must | `BookingCapacity` (`BookingService`, `CapacityAllocation`) | `UC-05`, Class, Seq-Book, Activity, State | `TC-FR05-01`, `TC-FR05-02`, `TC-NFR05-01` |
| `FR-06` | Functional | Must | `BookingCapacity` (`EventBooking`) | `UC-06`, Class, State, Activity | `TC-ST-01`..`TC-ST-06` |
| `FR-07` | Functional | Must | `Payment` (`PaymentService`, `PaymentRecord`) | `UC-07`, Class, Seq-Book, State | `TC-FR07-01`, `TC-FR07-02`, `TC-FR07-03` |
| `FR-08` | Functional | Should | `Checklist` (`ChecklistService`, `EventChecklist`) | `UC-08`, Class, Seq-Book, Activity | `TC-FR08-01`, `TC-FR08-02` |
| `FR-09` | Functional | Must | `SecurityAudit` (`StaffUser`, `AuditLog`) | `UC-09`, `UC-10`, Class, Seq-Quote/Book | `TC-FR09-01`, `TC-FR09-02`, `TC-NFR06-01` |
| `FR-10` | Functional | Should | `BookingCapacity` (`BookingService`) | `UC-11`, Class | `TC-FR10-01`, `TC-FR10-02` |
| `FR-11` | Functional | Could | `Quotation` & `BookingCapacity` | `UC-09`, `UC-10`, Activity | `TC-FR11-01`, `TC-FR11-02` |
| `NFR-01` | NFR | Must | `MasterData` & `Quotation` | Seq-Quote, Architecture | `TC-NFR01-01`, `TC-NFR01-02` |
| `NFR-02` | NFR | Must | Infrastructure / Deployment | Architecture | `VER-NFR02-01` |
| `NFR-03` | NFR | Must | Presentation Layer UI | Seq-Quote, Seq-Book, Activity | `VER-NFR03-01` |
| `NFR-04` | NFR | Should | App Controllers & DB Indexes | Architecture | `TC-NFR04-01` |
| `NFR-05` | NFR | Must | `CapacityService` (ACID Lock) | Seq-Book, State, Architecture | `TC-NFR05-01` |
| `NFR-06` | NFR | Must | `SecurityAudit` (`AuthFilter`, `AuditLog`) | Class, Seq-Quote, Seq-Book | `TC-NFR06-01`, `TC-NFR06-02` |
