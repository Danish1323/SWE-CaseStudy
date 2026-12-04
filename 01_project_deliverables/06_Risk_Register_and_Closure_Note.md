# CaterPro — Risk Register, RMMM Plans, Issue Log & Project Closure Note

**Document ID:** `CATERPRO-RISK-CLOSE-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0  
**Date:** 2026-12-04  
**Primary Sources:** `SWE PS 2.png`, `AGENTS.md` §5.F–G, College Notes Day 23, Day 29 & Day 30

---

## Table of Contents

1. [Risk Management Framework & Probability–Impact Scale](#1-risk-management-framework--probabilityimpact-scale)
2. [Probability–Impact Heatmap Matrix](#2-probabilityimpact-heatmap-matrix)
3. [Exposure-Ranked Risk Register (`R-01`–`R-10`)](#3-exposure-ranked-risk-register-r-01r-10)
4. [Detailed RMMM Plans for Top 3 Highest-Ranked Risks](#4-detailed-rmmm-plans-for-top-3-highest-ranked-risks)
5. [Separate Issue Log (Already-Occurred Problems)](#5-separate-issue-log-already-occurred-problems)
6. [Project Closure Note & Lessons Learned](#6-project-closure-note--lessons-learned)

---

## 1. Risk Management Framework & Probability–Impact Scale

Per College Notes Day 23 §8–10 and Day 29 §6 (p. 3), **Risks** (uncertain future conditions) are strictly separated from **Issues** (problems that have already occurred). Every risk is described using the Day 23 **`Cause → Uncertain Event → Effect`** structure and scored consistently on a **1–5 × 1–5** scale (`DEC-04`):

$$\text{Risk Exposure} = \text{Probability }(1\text{–}5) \times \text{Impact }(1\text{–}5) \quad (\text{Range: } 1\text{–}25)$$

*Table 1.1 — Standardized Probability & Impact Definitions*

| Score | Probability Scale (Likelihood of Occurrence) | Impact Scale (Schedule, Financial, or Operational Damage) | Exposure Band |
|---:|---|---|---|
| **1** | Very Low (`< 10%`) | Negligible (`< 1d` slip, trivial manual workaround) | **1–4: Low** |
| **2** | Low (`10–25%`) | Minor (`1d` non-critical slip, minor UI friction) | **5–9: Medium** |
| **3** | Medium (`26–50%`) | Moderate (`2–3d` impact or partial workaround needed) | **10–14: Med-High** |
| **4** | High (`51–75%`) | Major (`> 3d` critical-path slip, margin loss, low adoption) | **15–25: Critical / High** |
| **5** | Very High (`> 75%`) | Catastrophic (Day 32 Go-Live failure or Large Team double-booking) | *(Top 3 get full RMMM)* |

---

## 2. Probability–Impact Heatmap Matrix

![CaterPro 5x5 Probability-Impact Risk Matrix](diagrams/10_risk_pi_heatmap.svg)

*Figure 1: CaterPro 5×5 Risk Exposure Matrix ([generate_risk_heatmap.py](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/generate_risk_heatmap.py) | [PNG](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/10_risk_pi_heatmap.png))*

---

## 3. Exposure-Ranked Risk Register (`R-01`–`R-10`)

*(Editable Excel formulas maintained in [Risk_and_Issue_Register.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/Risk_and_Issue_Register.xlsx).)*

| Rank | ID | Risk Title | Cause → Uncertain Event → Effect | P | I | Exposure | Strategy | Preventive Action | Contingency Plan | Risk Owner |
|---:|---|---|---|---:|---:|---:|---|---|---|---|
| **1** | **`R-01`** | **Master-Data Delays** | Scattered Word/Excel price lists → Activity B takes `> 8 days` → **CP-1 slips**, delaying `C`, `G`, and Day 32 Go-Live | 4 | 5 | **20** | Mitigate | Start catalog extraction during `A`; freeze 80% top-selling dishes by Day 9 | Launch `M1` with verified top-20 core packages; import seasonal dishes post-live | **Owner / Manager** |
| **2** | **`R-02`** | **Staff Resistance** | Staff accustomed to Word/diary → reject CaterPro or keep shadow spreadsheets → stale prices & double-bookings continue | 4 | 4 | **16** | Mitigate | Involve Sales/Kitchen in UI walkthroughs; show 3-min quote speedup; role-based training (`H`) | Require CaterPro Quote ID on all advance receipts; Owner weekly compliance audit | **Sales Lead & Owner** |
| **3** | **`R-03`** | **Capacity Scheduling / Concurrency Error** | Edge guest boundaries or simultaneous confirms → double-booking of sole Large Kitchen Team → catastrophic wedding clash | 3 | 5 | **15** | Avoid / Mitigate | Enforce ACID DB row locks (`NFR-05`), BVA (`149/150`), 8-rule Decision Table & 100-thread race test | Require manual Owner confirmation check on `≥ 150`-guest bookings for first 14 days | **Dev-2 (Capacity Lead)** |
| **4** | `R-04` | **Incorrect Price Data** | Manual typos during initial import → wrong rates in `PriceSchedule` → under-quoting losses persist | 3 | 4 | **12** | Mitigate | Dual-person sign-off on top-50 rates vs. vendor cost sheets + price sanity bounds | Immediate Owner hotfix price update + audit alert on unissued draft quotes | **Owner / Manager** |
| **4** | `R-05` | **Scope Expansion (Portal)** | Owner pressures team to add 25-day Customer Portal into Rel 1 → schedule balloons 78% & QA fails | 3 | 4 | **12** | Avoid | Lock `DEC-02` Charter boundary; enforce formal Change Control Board gate | Show branded PDF quotation export + concrete Release 2 sprint roadmap | **PM / BA** |
| **4** | `R-06` | **Testing Delays** | Delays in `C` or `E` compress 6-day Testing (`G`) → skipped regression or BVA cases → escaped defects | 3 | 4 | **12** | Mitigate | Draft BVA, EP & Decision Table cases during Days 10–22; run unit tests daily | Prioritize P1 capacity/pricing suites; authorize weekend testing buffer or defer P3 UI polish | **QA Engineer** |
| **7** | `R-07` | **Incomplete Requirements** | Hidden booking/advance edge cases omitted in `A` → rework inside `D` (12d critical path) | 2 | 5 | **10** | Mitigate | Validate Decision Table & State Machine directly with Kitchen Lead & Owner by Day 5 | Enforce conservative single-team lock defaults until Kitchen Lead confirms overrides | **PM / BA & Kitchen Lead** |
| **8** | `R-09` | **Training Difficulties** | 3-day `H` window too brief for less tech-fluent staff → slow entry & recoverable errors (`NFR-03`) | 3 | 3 | **9** | Mitigate | Supply 1-page laminated job aids & guided sandbox practice events in Days 30–32 | Sales/Kitchen floor coaching during Week 1 post-live; 1-on-1 refresher | **PM / BA** |
| **9** | `R-08` | **Data Integrity / Loss** | DB crash or accidental deletion → loss of confirmed bookings & advance payment history | 2 | 4 | **8** | Mitigate | Daily encrypted automated backups + strict FK constraints + append-only `AuditLog` | Restore latest point-in-time snapshot; reconcile with issued PDF quotes & bank refs | **Dev-2 / SysAdmin** |
| **10** | `R-10` | **Infrastructure Outage** | Office internet/server drop during client call → temporary unavailability (`NFR-02`) | 2 | 3 | **6** | Accept / Mitigate | Dual WAN / mobile hotspot failover + printable daily master price & schedule PDF | Log manual call sheet and enter into CaterPro immediately upon reconnect | **Owner / Ops** |

---

## 4. Detailed RMMM Plans for Top 3 Highest-Ranked Risks

Per `SWE PS 2.png` and `AGENTS.md` §5.F, full **Risk Mitigation, Monitoring, and Management (RMMM)** plans are established for `R-01` (Exposure `20`), `R-02` (Exposure `16`), and `R-03` (Exposure `15`).

### 4.1 RMMM Plan 1 — `R-01`: Price & Menu Master-Data Delays (Exposure = 20)
- **Risk Mitigation (Preventive):**
  1. Begin collecting Word templates and rate spreadsheets during Day 2 of Activity `A` (do not wait until Day 6).
  2. Assign a dedicated Sales SME to normalize dish names and packages alongside Owner pricing review.
  3. Require 80% core menu freeze by Day 9 and dual verification by Day 12 prior to `M1`.
- **Risk Monitoring (Early-Warning Indicators):**
  - Daily burndown tracking of verified menu items (`Day 6: 25%`, `Day 9: 60%`, `Day 11: 90%`, `Day 13: 100%`).
  - Red flag triggered immediately if `< 50%` of items are price-verified by **End of Day 8** (`CP-1` jeopardy).
- **Risk Management & Contingency (If Triggered):**
  - Activate phased import: lock the verified top-20 wedding & corporate packages for Day 13 `M1` so `Quotation Module (C)` starts on schedule without blocking `CP-1`; import low-frequency seasonal add-ons before `G` Testing completes.

### 4.2 RMMM Plan 2 — `R-02`: Staff Resistance & Shadow Workflows (Exposure = 16)
- **Risk Mitigation (Preventive):**
  1. Conduct collaborative UI prototype walkthroughs (`Day 6` Prototype principle) with Sales and Kitchen Lead during `A` and `C`.
  2. Design streamlined quotation flow targeting `< 3 minute` completion (`NFR-03`)—demonstrably faster than editing Word files.
  3. Deliver role-tailored hands-on training (`H`) using real past catering inquiries.
- **Risk Monitoring (Early-Warning Indicators):**
  - Track UAT task completion score during `G` (alert if `< 90%` pass `NFR-03`).
  - Track post-live ratio of digital CaterPro quotations vs. total customer inquiries during Weeks 1–4.
- **Risk Management & Contingency (If Triggered):**
  - Owner enforces policy prohibiting manual Word quotations and requiring a system-generated `Booking ID` / `Quotation ID` before accepting any advance deposit or kitchen prep sheet; PM provides 5-day desk-side floor coaching.

### 4.3 RMMM Plan 3 — `R-03`: Capacity Scheduling Logic or Concurrency Error (Exposure = 15)
- **Risk Mitigation (Preventive):**
  1. Implement server-side ACID relational DB row locking (`SELECT ... FOR UPDATE` / unique constraint on `(teamId, eventDate)`) inside `CapacityService.validateRulesAndAllocate()` (`NFR-05`).
  2. Derive and execute all 9 Guest Count BVA cases, 6 Date BVA cases, and all 8 Kitchen-Capacity Decision Table rules (`DT-R1`–`DT-R8`).
  3. Execute 100-thread concurrency race test (`TC-NFR05-01`) as a mandatory `M3` release gate.
- **Risk Monitoring (Early-Warning Indicators):**
  - Automated CI/unit coverage audit on `CapacityService` (alert if `< 95%` branch coverage).
  - Real-time monitoring of `CapacityConflictException` and booking state transitions in `AuditLog`.
- **Risk Management & Contingency (If Triggered):**
  - Immediate rollback/hotfix freeze on `BookingService`; during initial 14 days post-live (or if any defect surfaces), Owner performs end-of-day reconciliation of all `Confirmed ≥ 150-guest` events against the Kitchen Schedule dashboard.

---

## 5. Separate Issue Log (Already-Occurred Problems)

Per `SWE PS 2.png` (*"keep problems that have already occurred in a separate issue log"*), these historical/current issues are tracked separately from future risks:

| Issue ID | Observed Timing | Problem That Already Occurred | Concrete Impact | Action & Owner | Status |
|---|---|---|---|---|---|
| **`ISS-01`** | Historical (Last Year) | Sales staff issued Microsoft Word quotations using outdated menu prices on 18% of 600 events. | Estimated `₹9,72,000` annual financial margin leakage (`108 × ₹9,000`). | Core driver for CaterPro; structurally eliminated by `FR-01`–`FR-03` (`Owner`). | In Remediation (Rel 1) |
| **`ISS-02`** | Historical (Last Year) | Company double-booked its sole Large Kitchen Team twice in the physical booking diary. | Severe operational conflict, emergency catering disruption & reputational harm. | Structurally eliminated by `FR-04`–`FR-05` ACID server locks (`Kitchen Lead / Dev-2`). | In Remediation (Rel 1) |
| **`ISS-03`** | Day 2 (Req Phase) | Stakeholder scope conflict: Owner wanted online Customer Portal while staff prioritized internal fix. | Delayed scope baseline agreement until +25d schedule impact evaluated. | Documented formal deferral `DEC-02` to Release 2 (`Owner / PM`). | **Resolved (`DEC-02`)** |
| **`ISS-04`** | Day 3 (Req Phase) | Legacy dish rates scattered across 3 conflicting unversioned office spreadsheets. | Slowed initial master catalog drafting during Activity `A`. | Authoritative consolidation assigned to Activity `B` (`Sales Lead / Owner`). | Tracked in `B` |

---

## 6. Project Closure Note & Lessons Learned

*(Prepared in alignment with `AGENTS.md` §5.G and College Notes Day 29–30)*

### 6.1 Deliverable Completion Status (Engineering Design Package)
| Deliverable Area | Status | Notes |
|---|---|---|
| `01` IEEE 830 / Day 13 SRS + 11 FRs + 6 NFRs + RTM | **Complete** | Internal consistency verified; `NFR-01`–`NFR-06` strictly measurable. |
| `02` UML Package (7 Diagrams + Cohesion/Coupling) | **Complete** | Editable `.puml`, `.svg`, `.png` exports rendered & visually verified. |
| `03` Project Plan, WBS, CPM (32d), Gantt & Resources | **Complete** | Dual critical paths (`A→B→C→G→H` & `A→D→E→G→H`) & float (`F=1d`) verified. |
| `04` Business Case (`₹9,72,000/yr`) & Portal Scope (`DEC-02`) | **Complete** | Assumptions & estimate limitations disclosed; zero fabricated costs. |
| `05` Test Plan, BVA, EP, Decision Table & Illustrative QA Metrics | **Complete** | Illustrative Defect Density (`2.25/KLOC`) & DRE (`90.0%`) clearly flagged. |
| `06` Risk Register, P×I Matrix, Top-3 RMMM & Separate Issue Log | **Complete** | 10 ranked risks, Top-3 RMMM, and 4 historical issues separated cleanly. |

### 6.2 Achievement Against Objectives
- All 6 Case Study 130 objectives (`Requirements Engineering`, `Software Design & UML`, `Testing & QA`, `Scheduling & Milestones`, `Estimation`, `Risk Management`) and all 5 expected outcomes are met without contradicting case-study figures.

### 6.3 Remaining Limitations & Outstanding Risks
1. **No Live Code Execution:** Per `DEC-01`, CaterPro is an engineering documentation baseline; Defect Density & DRE remain pre-implementation illustrative simulations until Activity `G` runs on real code.
2. **Threshold Assumptions (`ASM-02`–`ASM-04`):** Exact guest boundaries (`20–149` / `150–1,000`), lead window (`3–365d`), and advance threshold (`≥ 25%`) must be ratified with Owner/Kitchen Lead before coding Activity `D`.
3. **Top Residual Risks Entering Build:** `R-01` (Master-data timeliness for Day 13 `M1`) and `R-02` (Staff adoption post-training) require active Owner sponsorship during execution.

### 6.4 Actionable Lessons Learned (Day 30 Standard)
1. **Parallel Critical Paths Demand Dual Monitoring:** Identifying that *both* `B→C` and `D→E` share the exact `32-day` duration prevented treating Master Data (`B`) as background admin work; non-technical master data sits directly on Critical Path 1.
2. **Deferring Secondary Scope Protects Core ROI:** Evaluating `+25` days quantitatively proved why shipping Release 1 internal controls first captures `₹81,000/mo` in stale-price recovery sooner and avoids exposing buggy external portals.
3. **Loose Interface Coupling Enables Future Growth:** Isolating `ICapacityQuery` and `IPriceLookup` lets Quotation evolve without touching Kitchen Team lock transactions, and provides a clean API seam for Release 2.
4. **Separate Risks from Issues Early:** Separating `ISS-01`/`ISS-02` from future `R-01`–`R-10` clarified what CaterPro already exists to cure vs. what can derail delivery.

### 6.5 Recommendations for Future Releases (Release 2+)
1. **Release 2 — Online Customer Portal (`+25` dev days):** Execute via 2-week Scrum sprints (`Day 25`) once Release 1 achieves 30–60 days of clean pricing & zero double-booking telemetry.
2. **Release 2/3 Enhancements:** Automated WhatsApp/SMS payment reminders, ingredient procurement roll-up from `EventChecklist`, and online UPI payment gateway reconciliation.
