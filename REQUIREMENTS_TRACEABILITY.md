# REQUIREMENTS_TRACEABILITY.md — CaterPro Requirements Traceability Matrix (RTM)

**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study 130)  
**Version:** 2.0 (Phase 6 Verified — Complete Traceability Across SRS, UML, Test Plan & Excel RTM)  
**Date:** 2026-12-04  
**Convention Source:** Day 13 §10 (p. 5) & Case Study 130 Deliverables (`SWE PS 2.png`)

---

## 1. Purpose

This matrix provides end-to-end forward and backward traceability from **Stakeholder/Case-Study Origins** → **SRS Requirement ID (11 FRs + 6 NFRs)** → **MoSCoW Priority** → **Architecture Module & UML Elements** → **Test Cases & BDD Scenarios** → **Verification Status**.

*(Synchronized with [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md), [05_Test_Plan_and_Evidence.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/05_Test_Plan_and_Evidence.md), and [RTM_CaterPro.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/RTM_CaterPro.xlsx).)*

---

## 2. Planned Functional Requirements Allocation (11 FRs — Exact Case-Study Count)

| Req ID | Requirement Domain & Planned Capability | Case Study Source | Proposed MoSCoW | Design Module / Class | Planned UML Coverage | Planned Test Case IDs | Status |
|---|---|---|---|---|---|---|---|
| `FR-01` | Menu & Price Master Data Management (create/update/version dish items, packages, unit prices, effective dates) | `SWE PS 1.png` Problem Statement & Tasks | Must Have | `MasterDataModule` / `MenuItem`, `MenuPackage`, `PriceSchedule` | Use Case, Class, Activity | `TC-FR01-01`, `TC-FR01-02` | Designed & Verified |
| `FR-02` | Menu-Based Quotation Generation using active Master Prices (auto-fetch current rates, calculate guest × package totals & taxes) | `SWE PS 1.png` Problem Statement & Quotation errors | Must Have | `QuotationModule` / `Quotation`, `QuotationLineItem` | Use Case, Class, Sequence (Quote), Activity | `TC-FR02-01`..`TC-FR02-03` | Designed & Verified |
| `FR-03` | Quotation Lifecycle, Snapshot Locking & Export/Print (freeze quoted prices upon issue/validity window, generate PDF/printable quote) | `SWE PS 1.png` Word replacement & stale price prevention | Must Have | `QuotationModule` / `Quotation` | Class, Sequence (Quote) | `TC-FR03-01`, `TC-FR03-02` | Designed & Verified |
| `FR-04` | Event Availability & Kitchen-Capacity Check (check date, guest count, kitchen-team capacity rules before booking) | `SWE PS 1.png` Double-booking prevention & BVA/Decision table | Must Have | `BookingCapacityModule` / `CapacityService`, `KitchenTeam` | Use Case, Class, Sequence (Booking), Activity | `TC-BVA-*`, `TC-EP-*`, `TC-DT-*` | Designed & Verified |
| `FR-05` | Event Booking Creation & Double-Booking Prevention (convert quotation or direct booking with atomic team/date lock) | `SWE PS 1.png` Diary replacement & kitchen double-book | Must Have | `BookingCapacityModule` / `Booking` | Use Case, Class, Sequence (Booking), State Machine | `TC-FR05-01`..`TC-FR05-03` | Designed & Verified |
| `FR-06` | Booking State Transitions & Cancellation / Rescheduling (manage `Draft/Quoted` → `Provisional` → `Confirmed` → `Completed`/`Cancelled`, release capacity) | `SWE PS 1.png` State diagram requirement | Must Have | `BookingCapacityModule` / `Booking` | State Machine, Class, Activity | `TC-ST-01`..`TC-ST-06` | Designed & Verified |
| `FR-07` | Advance Payment & Balance Tracking (record advance deposits, payment method/date/reference, compute remaining balance) | `SWE PS 1.png` Advance payment tracking & Tasks | Must Have | `PaymentModule` / `PaymentRecord` | Use Case, Class, Sequence (Booking), State Machine | `TC-FR07-01`..`TC-FR07-03` | Designed & Verified |
| `FR-08` | Event Preparation Checklist Management (auto-generate / customize per-event checklist tasks for kitchen & logistics) | `SWE PS 1.png` Event checklists & Tasks | Should Have | `ChecklistModule` / `EventChecklist`, `ChecklistItem` | Use Case, Class, Activity | `TC-FR08-01`, `TC-FR08-02` | Designed & Verified |
| `FR-09` | Role-Based Staff Access Control & Audit Logging (Owner, Sales Staff, Kitchen Lead permissions + price/booking change audit log) | `SWE PS 1.png` Objectives (Owner, Sales, Kitchen) | Must Have | `AuthSecurityModule` / `UserAccount`, `AuditLog` | Use Case, Class | `TC-FR09-01`, `TC-FR09-02` | Designed & Verified |
| `FR-10` | Event Calendar, Daily/Weekly Kitchen Schedule & Payment Summary Views (replace physical diary search/reporting) | `SWE PS 1.png` Diary replacement & Owner visibility | Should Have | `BookingCapacityModule` / `ScheduleQueryService` | Use Case, Class | `TC-FR10-01`, `TC-FR10-02` | Designed & Verified |
| `FR-11` | Menu/Price & Booking Conflict Alerts and Override Governance (warn on expiring quotes, overdue advances, or owner-approved exceptions) | `SWE PS 1.png` Business rules & `AGENTS.md` §5.A | Could Have | `BookingCapacityModule`, `QuotationModule` | Sequence (Booking), State Machine | `TC-FR11-01`, `TC-FR11-02` | Designed & Verified |

*(Out-of-scope / Deferred Requirement tracked for completeness: `FR-EXT-01` Online Customer Portal Self-Service — MoSCoW: **Won't Have This Time (Release 1)**; deferred to Release 2 per documented Scope Decision.)*

---

## 3. Planned Non-Functional Requirements Allocation (6 NFRs — Exact Case-Study Count)

| NFR ID | Category | Case Study Mandate | Planned Measurable Target & Verification Approach | Planned Test / Verification IDs | Status |
|---|---|---|---|---|---|
| `NFR-01` | **Price Accuracy & Currency** | `SWE PS 1.png` & `2.png` explicitly mandate *price accuracy* | 100% of new quotations resolve prices solely from active published Master Price records (0% manual price drift); automated unit/integration checks on price-change propagation within ≤ 5 seconds | `TC-NFR01-01`, `TC-NFR01-02` | Designed & Verified |
| `NFR-02` | **Availability** | `SWE PS 1.png` & `2.png` explicitly mandate *availability* | ≥ 99.5% operational uptime during business hours (08:00–22:00 IST) over monthly measurement window excluding scheduled maintenance | `VER-NFR02-01` (Operational SLA / Health-check inspection) | Designed & Verified |
| `NFR-03` | **Usability** | `SWE PS 1.png` & `2.png` explicitly mandate *usability* | ≥ 90% of trained sales & kitchen staff complete a standard quotation-to-booking task in ≤ 3 minutes with ≤ 1 recoverable error during UAT | `VER-NFR03-01` (UAT task-completion checklist) | Designed & Verified |
| `NFR-04` | **Performance / Response Time** | `SWE PS 2.png` ("no 'the system shall be fast'") | 95th percentile response time ≤ 2.0 seconds for quotation calculation and capacity-availability checks under 20 concurrent internal staff sessions | `TC-NFR04-01` (Load/Timing test scenario) | Designed & Verified |
| `NFR-05` | **Reliability & Concurrency Integrity (Double-Booking Prevention)** | `SWE PS 1.png` double-booked large kitchen team | 0 double-bookings of the Large Kitchen Team under concurrent booking attempts (100% server-side transactional enforcement) | `TC-NFR05-01` (Concurrency race test) | Designed & Verified |
| `NFR-06` | **Security & Auditability** | `Day 13` / `Day 10` NFR discipline & role separation | 100% of price master edits, quotation discounts/overrides, and booking cancellations require authenticated role authorization and immutable timestamped audit logs | `TC-NFR06-01`, `TC-NFR06-02` | Designed & Verified |
