# DECISION_LOG.md — Engineering, Scope, and Academic Architecture Decisions

**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study 130)  
**Version:** 1.0  
**Date:** 2026-12-04

---

## Decision Record Format
Each entry documents: Decision ID, Title, Status (`Proposed — Pending User Approval` / `Approved` / `Source Reconciliation`), Context, Alternatives Considered, Chosen Option, Reasoning, Trade-offs, Affected Artefacts, and Owner.

---

### DEC-01 — Documentation-First Scope (No Production Application Build)
- **Status:** Approved (`AGENTS.md` §3 & Master Prompt Phase 2)
- **Decision:** Execute CaterPro strictly as a Software Engineering & Project Management documentation, modeling, calculation, QA, and teaching package rather than coding a web/mobile application.
- **Alternatives Considered:** (A) Documentation-only engineering package; (B) Documentation + full working web prototype/MVP.
- **Chosen Option:** Option A (Documentation-first engineering package).
- **Reasoning:** Explicitly mandated by `AGENTS.md` §3 and Case Study 130 deliverables (`SWE PS 2.png`). Coding an unrequested app risks diverting depth away from engineering verification, UML rigor, CPM/financial analysis, and the 32-chapter Syllabus Academy.
- **Trade-offs:** No live execution logs exist for the Test Plan; therefore, any Defect Density / DRE calculations must use explicitly labeled **illustrative** defect data (`AGENTS.md` §5.E).
- **Affected Artefacts:** All Phase 3–7 deliverables, Test Plan §Defect Log.
- **Owner:** Engineering Lead / Student (Exam Candidate).

---

### DEC-02 — Customer Portal Scope Decision (Release 1 vs. Release 2)
- **Status:** Approved by User (Phase 2 Gate, 2026-12-04)
- **Context:** Case Study 130 notes: *"The owner is also considering an online customer portal, but staff first want the internal system to work. (With Proper Justification)"* and provides an additional estimate of **25 development days**.
- **Alternatives Considered:**
  1. Include the Customer Portal in Release 1 baseline (expanding development +25 days).
  2. Defer the Customer Portal to **Release 2** (`Won't have this time` in Release 1 MoSCoW), delivering the internal CaterPro core in **32 working days** first.
  3. Build a read-only customer quote-viewer only inside Release 1.
- **Chosen Option (Recommended):** Option 2 — Defer the Customer Portal to Release 2 (`Won't have this time` for Release 1).
- **Reasoning:**
  - **Business Rationale:** The two urgent operational leaks—₹9,72,000/yr stale-price losses and Large Kitchen Team double-bookings—are purely **internal** workflow failures (Word quotes + paper diary). Staff adoption requires stabilizing internal master data and booking rules first.
  - **Schedule Impact:** Adding 25 days of development directly contradicts the fixed 32-day internal baseline (`AGENTS.md` §3), increasing build duration/effort drastically and delaying Testing and Staff Training.
  - **Risk & Security:** Exposing an external customer portal introduces public authentication, payment/PII security exposure, customer support overhead, and master-data sensitivity before internal staff even trust the pricing catalog.
  - **Iterative Alignment:** Matches Day 4 (Incremental Model) and Day 12 (MoSCoW) principles.
- **Trade-offs:** Customers still receive quotations via exported PDF/email from sales staff during Release 1 rather than logging into a web portal.
- **Decision Owner:** Catering Company Owner (Business Sponsor), advised by Project Manager & Staff Representatives.
- **Affected Artefacts:** `01_SRS_CaterPro`, `03_Project_Plan_and_Schedule`, `04_Business_Case_and_Scope_Decision`, `REQUIREMENTS_TRACEABILITY.md`.

---

### DEC-03 — Reconciliation of IEEE 830 SRS vs. Day 13 Practical 10-Section SRS
- **Status:** Source Reconciliation (Approved per `AGENTS.md` §2 Hierarchy)
- **Context:** Case Study 130 (`SWE PS 2.png`) and `AGENTS.md` §5.A specify an **"IEEE 830-style SRS"**, whereas College Notes Day 13 (`p. 2–3`) teaches a practical **10-section Common SRS Structure** without naming IEEE 830 explicitly.
- **Alternatives Considered:** (A) Strictly follow IEEE 830 headings only; (B) Strictly follow Day 13 headings only; (C) Organize using IEEE 830-1998 structure while explicitly cross-mapping every Day 13 section and including Day 13's templates (Requirement Catalogue, RTM, 9-item Review Checklist, Change Control).
- **Chosen Option:** Option C (Dual-compliant IEEE 830 + Day 13 structure).
- **Reasoning:** Satisfies both external examination requirements (`SWE PS 2.png` IEEE 830) and internal college lecture expectations (`Day 13`), with transparent source attribution.
- **Affected Artefacts:** `01_SRS_CaterPro.md`, Syllabus Academy Chapter 13.

---

### DEC-04 — Risk Scoring Scale & RMMM Integration
- **Status:** Source Reconciliation
- **Context:** Case Study 130 requires scoring every risk as `probability × impact`, ranking by exposure, and developing RMMM plans for the top 3 risks. College Notes Day 5 uses `Low/Medium/High`, Day 23 describes risk registers without a numeric formula or RMMM acronym, and Day 29 (p. 3) defines `Probability (1–5) × Impact (1–5) = Score`.
- **Chosen Option:** Adopt Day 29's quantitative **1–5 Probability × 1–5 Impact** scale (Exposure range **1–25**) and pair it with standard SE **RMMM** (Risk Mitigation, Monitoring, and Management) plans for the top 3 ranked risks, explicitly citing Day 23/Day 29 for core risk concepts and external SE literature (Pressman) for the RMMM framework.
- **Trade-offs:** Qualitative 1–5 scores remain prioritization aids rather than actuarial probabilities (explicitly cautioned in Day 29 p. 3).
- **Affected Artefacts:** `06_Risk_Register_and_Closure_Note.md`, `Risk_and_Issue_Register.xlsx`, Academy Chapter 26.

---

### DEC-05 — Defect Removal Efficiency (DRE) & Illustrative QA Size Denominator
- **Status:** Approved by User (Phase 2 Gate, 2026-12-04)
- **Context:** Case Study 130 requires calculating Defect Density and **DRE** from a test log. Day 20 defines `Defect Density = Defects ÷ KLOC` (example: `12 defects ÷ 6 KLOC = 2 defects/KLOC`), while DRE (`E / (E + D) × 100%`) is not explicitly printed in Day 20. Furthermore, no code has been implemented (`AGENTS.md` §5.E prohibits inventing actual size/execution results).
- **Chosen Option (Recommended):**
  1. Clearly label the Defect Log and execution outcomes as **Illustrative Sample QA Data (Pre-Implementation Simulation)**—zero claim of live execution.
  2. Define an **illustrative estimated size** (e.g., `8.0 KLOC` estimated across the 5 internal modules, or alternatively Function-Point sizing with explicit justification) strictly marked as *Illustrative Planning Benchmark*.
  3. Compute both **Defect Density** (per Day 20) and **DRE** (tagged as supplementary SE metric) with transparent step-by-step math.
- **Affected Artefacts:** `05_Test_Plan_and_Evidence.md`, `Test_Cases_and_Defect_Log.xlsx`, Academy Chapter 22.

---

### DEC-06 — Target Proposed System Architecture Style
- **Status:** Approved by User (Phase 2 Gate, 2026-12-04)
- **Context:** No implementation technology stack is prescribed by Case Study 130, yet SRS, Class, Sequence, and Architecture justification require a coherent proposed software system.
- **Alternatives Considered:** (A) Desktop standalone app; (B) Modular Layered Client–Server Web Application (matching Day 16 CEMS reference architecture); (C) Microservices architecture.
- **Chosen Option (Recommended):** Option B — **Modular Layered Client–Server Web Application** (Browser UI → Application/API Services Layer with cleanly separated `MasterData`, `Quotation`, `BookingCapacity`, `Payment`, and `Checklist` modules → Single Relational Database with server-side transactional locks).
- **Reasoning:** Avoids microservices over-engineering for a 32-day single-company project (explicit warning in Day 16 p. 5) while allowing multi-user concurrent access for sales staff, kitchen lead, and owner and supporting clean loose coupling via well-defined service interfaces between `Quotation` and `BookingCapacity`.
- **Affected Artefacts:** `01_SRS_CaterPro.md`, `02_UML_and_Design_Package.md`, Phase 4 Technical Documentation.

---

### DEC-07 — Kitchen Capacity & Boundary Value Business Rules (Parameterizing Unspecified Thresholds)
- **Status:** Approved by User (Phase 2 Gate, 2026-12-04)
- **Context:** Case Study 130 states the company handles ~600 events/year from corporate lunches to weddings, twice double-booked its **only large kitchen team**, and requires **BVA for guest count and event date** plus a **decision table for kitchen-capacity booking rules**, without stating exact numeric limits for guest counts, small/standard teams, or booking windows.
- **Chosen Option (Recommended):** Document transparent, realistic catering business-rule assumptions in `ASSUMPTIONS_REGISTER.md` (e.g., `1` Large Kitchen Team required when `guestCount ≥ 150` up to max capacity `1000`, `2` Standard Kitchen Teams for `< 150` guests starting from min `20` guests; event-date booking lead time `≥ 3 days` ahead and `≤ 365 days` horizon) and derive exact BVA, EP, and Decision Table test cases consistently from those documented rules.
- **Reasoning:** BVA and Decision Tables are impossible without crisp boundaries (`Day 19 p. 2`); explicitly recording them in `ASSUMPTIONS_REGISTER.md` obeys `AGENTS.md` §9 (*never disguise assumptions as case-study facts*).

---

### DEC-08 — Diagramming & Document Publishing Toolchain
- **Status:** Approved by User (Phase 2 Gate, 2026-12-04)
- **Context:** `AGENTS.md` §5.B states: *"Use PlantUML as the preferred diagramming language unless there is a strong technical reason to use another proper diagramming tool"* and requires editable source + high-res SVG + PNG exports, plus polished PDF submission deliverables. Currently `plantuml`, `graphviz`, and `pandoc` are not installed, while `OpenJDK 25`, `Python 3.14` (`reportlab`, `pillow`, `xlsxwriter`), and `Google Chrome` are installed.
- **Chosen Option (Recommended):**
  1. Request user approval to install **`plantuml`** and **`graphviz`** via Homebrew (`brew install plantuml graphviz`) for UML diagrams (`.puml` → `.svg` + `.png`) and dependency network diagram.
  2. Render publication-grade Gantt chart & P×I heatmap cleanly in Python (`Pillow` / SVG vector generation + optional `matplotlib` or pure SVG→Chrome/Pillow) alongside PlantUML where suitable.
  3. Generate polished submission PDFs via styled **HTML5 + CSS3 + embedded SVGs → Google Chrome Headless PDF**, keeping all editable `.md`, `.puml`, `.xlsx`, and `.svg` originals.
- **Alternatives if Install Declined:** Use pure SVG + Google Chrome Headless / Python ReportLab / Mermaid (npx), though PlantUML is explicitly preferred in `AGENTS.md`.
