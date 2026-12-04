# 02 — Stakeholders & Requirements Deep Dive

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) | [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md)

---

## 1. Every User & Stakeholder Analyzed (Power–Interest View)

Per `SWE PS 1.png` and College Notes Day 11 §3–4 (pp. 2–3), requirements were shaped around **four key stakeholder groups**:

| Stakeholder | Power / Influence | Interest | Primary Goal | Role in Release 1 |
|---|---|---|---|---|
| **Owner / Manager** | **High** (Sponsor & approver) | **High** | Stop `₹9,72,000/yr` pricing leaks, enforce `≥25%` deposits, audit discounts, evaluate Customer Portal. | **Direct Actor (`OWNER`)** + Scope Decision Owner (`DEC-02`). |
| **Sales Staff** | **Medium–High** (Daily adopters) | **High** | Replace slow Word copy-paste & phone checks with fast (<3 min) accurate quotes & clear booking calendar. | **Direct Actor (`SALES`)** — primary daily operator. |
| **Kitchen Team Lead** | **Medium** (Operational execution) | **High** | Never get double-booked on Large Team dates; receive clear automated event preparation checklists. | **Direct Actor (`KITCHEN_LEAD`)**. |
| **Customers** | **Low–Medium** (Indirect buyers) | **Medium** | Receive fast, accurate, transparent quotations and reliable event execution. | **Indirect Stakeholder** in Rel 1; future direct actor in Rel 2 Portal. |

---

## 2. Why Every Functional Requirement (`FR-01`–`FR-11`) Exists

Beginners often ask: *"Why write exactly 11 numbered requirements instead of a casual paragraph?"* Because every requirement must be **singular, testable, prioritized, and traceable** (Day 10 §6, Day 12 §3).

| FR ID | What It Does | Specific Business Pain It Solves | MoSCoW & Why |
|---|---|---|---|
| `FR-01` | Menu & Price Master Data CRUD + Effective Dates | Scattered unversioned spreadsheets (`ISS-04`) | **Must Have:** Without authoritative prices, `FR-02` cannot stop stale quotes. |
| `FR-02` | Auto-fetch Master Prices into Quotations | 18% Word quote stale-price errors (`ISS-01`) | **Must Have:** Core mechanism eliminating `₹9,72,000/yr` loss. |
| `FR-03` | Freeze Price Snapshot (`ISSUED`), 7-day Expiry & PDF Export | Customers disputing price shifts mid-negotiation; sharing quotes without Customer Portal | **Must Have:** Protects quote integrity and lets Sales email/print PDFs cleanly. |
| `FR-04` | Real-Time Kitchen Capacity & Date Lead-Time Check | Manual phone calls to kitchen + diary confusion | **Must Have:** Prerequisite validation before any booking is promised. |
| `FR-05` | Booking Creation & Atomic DB Lock | Double-booking of sole Large Kitchen Team (`ISS-02`) | **Must Have:** Physically guarantees zero concurrent double-bookings. |
| `FR-06` | Booking States (`Quoted` → `Completed`/`Cancelled`) & Capacity Release | Cancelled bookings silently leaving dates blocked | **Must Have:** Frees team capacity immediately upon cancellation or 48h timeout. |
| `FR-07` | Advance (`≥25%`) & Balance Payment Tracking | Unpaid speculative holds & untracked balances | **Must Have:** Explicitly requested by Owner; safeguards cashflow before locking teams. |
| `FR-08` | Auto-Generated Event Prep Checklists | Forgotten dishes/equipment on event day | **Should Have:** Explicitly requested by Owner; high operational value (`F` has 1d float). |
| `FR-09` | RBAC (`OWNER`/`SALES`/`KITCHEN_LEAD`) & `AuditLog` | Unapproved silent discounts & rogue price edits | **Must Have:** Enforces price governance & financial accountability. |
| `FR-10` | Event Calendar, Team Schedule & Payment Views | Slow physical diary lookup | **Should Have:** Replaces daily diary browsing across all 3 staff roles. |
| `FR-11` | Expiry, Timeout & Incomplete-Checklist Alerts + Overrides | Forgotten provisional holds tying up teams | **Could Have:** Valuable operational automation if build buffer remains. |

---

## 3. Why Every Non-Functional Requirement (`NFR-01`–`NFR-06`) Is Measurable

Case Study 130 (`SWE PS 2.png`) warns: *"no 'the system shall be fast'"*. Why? Because if a developer says "it feels fast" and a salesperson says "it feels slow," nobody can write a pass/fail test! Every CaterPro NFR therefore defines **Target + Workload/Context + Verification**:
- `NFR-01` (**Price Accuracy**): `100%` active price lookup (`0%` stale rate) & `≤ 5s` master-price propagation → tested by `TC-NFR01-01`.
- `NFR-02` (**Availability**): `≥ 99.5%` uptime during `08:00–22:00 IST` monthly window → audited by `VER-NFR02-01`.
- `NFR-03` (**Usability**): `≥ 90%` staff complete full Quote-to-Confirm workflow in `≤ 3 min` with `≤ 1` recoverable error → verified in UAT `VER-NFR03-01`.
- `NFR-04` (**Performance**): `p95 ≤ 2.0s` at `20` concurrent staff sessions → load test `TC-NFR04-01`.
- `NFR-05` (**Reliability / Concurrency**): `0` double-bookings across `100` concurrent requests → race test `TC-NFR05-01`.
- `NFR-06` (**Security / Auditability**): `100%` RBAC denial on unauthorized mutations + `100%` audit logging → `TC-NFR06-01`.

---

## 4. How Requirements Traceability (`RTM`) Protects the Project

Traceability (`Day 8 §3.6`, `Day 13 §10`) links **Origin → Requirement → Design Class → UML → Test Case**. If the Owner later asks *"Where is advance payment enforced?"*, the RTM immediately traces `FR-07` → `PaymentRecord.verifyMinimumAdvance()` → `04_sequence_confirm_booking` → `TC-FR07-01..03` & `DT-R3..R7`. Nothing is built without a requirement, and no requirement exists without a test!
