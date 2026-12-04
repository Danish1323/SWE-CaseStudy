# MASTER_COMPLIANCE_MATRIX.md — Case Study 130 & Prompt Compliance Matrix

**Project:** CaterPro — Quotation and Booking System for an Event Catering Company  
**Version:** 2.0 (Phase 6 Audited & Verified)  
**Date:** 2026-12-04  
**Authority:** `SWE PS 1.png`, `SWE PS 2.png`, `AGENTS.md`, `Syllabus/Module 1–5.png`, Master Execution Prompt

---

## Status Legend
- `Verified` — Completed, checked, and validated against source material.
- `In Progress` — Currently being built or partially drafted.
- `Planned` — Scoped in Phase 2 Blueprint; scheduled for execution in Phases 3–7.

---

## 1. Governance & Source-Study Requirements (Phases 1–2)

| ID | Original Requirement | Source Location | Required Deliverable | Output Filename | Status | Verification Method | Notes / Issues |
|---|---|---|---|---|---|---|---|
| GOV-01 | Read official syllabus in full & inventory all lecture PDFs | `AGENTS.md` §2; Prompt Phase 1 | Source Inventory & Syllabus Coverage Matrix | `SOURCE_INVENTORY.md`, `SYLLABUS_COVERAGE_MATRIX.md` | Verified | Direct visual/text reading of all 5 syllabus PNGs + 30 PDFs (214 pp.) | Completed in Phase 1 |
| GOV-02 | Maintain continuous tracking files (`PROJECT_STATUS`, `DECISION_LOG`, `ASSUMPTIONS_REGISTER`, `REQUIREMENTS_TRACEABILITY`, `MASTER_COMPLIANCE_MATRIX`, `WORK_LOG`) | `AGENTS.md` §10 | Project Governance Files | Root `.md` files | Verified (Initialized) | File presence & cross-reference audit each phase | Updated continuously through Phase 7 |
| GOV-03 | Present Phase 2 documentation architecture, folder structure, tool dependencies, & approval decisions before Phase 3 build | `AGENTS.md` §10; Prompt Phase 2 | Project Blueprint & Decision Gate | `PROJECT_BLUEPRINT.md` | Verified | Checklist check against 7 Phase 2 questions | Awaiting user approval to proceed to Phase 3 |

---

## 2. Core Case Study 130 Deliverables (Phase 3)

| ID | Original Requirement | Source Location | Required Deliverable | Output Filename (Planned) | Status | Verification Method | Notes / Issues |
|---|---|---|---|---|---|---|---|
| CS-01 | Elicit requirements from customers, sales staff, kitchen team, owner (interviews + existing forms/spreadsheets) | `SWE PS 1.png` Objectives | Elicitation & Stakeholder Analysis section/artefact | `01_project_deliverables/01_SRS_CaterPro.md` (& `.pdf`) | Verified | Verify all 4 stakeholder groups + interview/document techniques | Matches Day 11 templates |
| CS-02 | Complete IEEE 830-style SRS with Intro, Scope, Perspective, Functions, User Classes, Environment, Constraints, Assumptions, External Interfaces, Business Rules, Data Reqs, Acceptance Criteria | `SWE PS 2.png` Outcomes/Deliverables; `AGENTS.md` §5.A | SRS Document (MD + PDF) | `01_project_deliverables/01_SRS_CaterPro.md`, `01_SRS_CaterPro.pdf` | Verified | Verify all IEEE 830 sections + Day 13 10-section cross-map | Resolve IEEE 830 vs Day 13 alignment |
| CS-03 | Exactly **11 clearly numbered FRs** and **6 clearly numbered NFRs** (price accuracy, availability, usability, etc.); every NFR measurable (no "shall be fast"); MoSCoW prioritised with justification | `SWE PS 1.png` Objectives; `SWE PS 2.png` Outcomes; `AGENTS.md` §5.A | SRS §3 FR/NFR Catalogue + MoSCoW Table | `01_project_deliverables/01_SRS_CaterPro.md` | Verified | Count FRs=11, NFRs=6; verify 5-part measurable NFR schema | Requires approval on capacity assumption rules |
| CS-04 | Requirements Traceability Matrix linking every FR to one or more test cases | `SWE PS 2.png` Deliverables; `AGENTS.md` §5.A | RTM (MD + CSV/XLSX) | `REQUIREMENTS_TRACEABILITY.md`, `01_project_deliverables/tables/RTM_CaterPro.xlsx` | Verified | Verify 100% of FR-01..FR-11 & NFR-01..NFR-06 map to TC IDs | No orphaned FRs |
| CS-05 | Documented Customer Portal scope decision (+25 additional days): rationale, dev/schedule impact, risks, stakeholder implications, decision owner, Release 2 plan | `SWE PS 1.png` Problem Statement; `SWE PS 2.png` Outcomes; `AGENTS.md` §3 | Scope Decision Record & Business Case/SRS section | `01_project_deliverables/04_Business_Case_and_Scope_Decision.md` (& `.pdf`), `DECISION_LOG.md` | Verified | Verify all 7 required justification aspects + 25 days excluded from baseline | Requires user sign-off in Phase 2 |
| CS-06 | UML Package: Use Case, Class, Sequence (Create Quotation + Confirm Booking), Activity (Quotation & Booking), State Machine (Booking lifecycle) — editable source + SVG + PNG + explanation | `SWE PS 1.png`; `SWE PS 2.png`; `AGENTS.md` §5.B | UML Diagrams Package + Written Architecture/Design Note | `01_project_deliverables/02_UML_and_Design_Package.md` (& `.pdf`), `01_project_deliverables/diagrams/*.puml/.svg/.png` | Verified | Visual inspection of rendered SVG/PNG; cross-diagram name/method consistency audit | Pending PlantUML+Graphviz approval |
| CS-07 | Written cohesion and coupling justification explaining how quotation & capacity scheduling are loosely coupled and each module is cohesive | `SWE PS 1.png` Objectives; `SWE PS 2.png` Outcomes; `AGENTS.md` §5.B | Cohesion & Coupling Analysis section | `01_project_deliverables/02_UML_and_Design_Package.md` | Verified | Check against Day 15's 7 cohesion & 7 coupling scales | Must tie directly to Class & Sequence diagrams |
| CS-08 | Project Plan: WBS, Activity list, Network diagram, Forward/Backward passes, Critical path(s) showing master data dependency, Float for non-critical tasks, Gantt chart with zero-duration milestones (`Master Data Ready`, `System Live`), Resource allocation | `SWE PS 1.png` & `2.png`; `AGENTS.md` §4 & §5.C | Project Plan & CPM Schedule (MD + PDF + diagrams + XLSX) | `01_project_deliverables/03_Project_Plan_and_Schedule.md` (& `.pdf`), `diagrams/network_cpm.*`, `diagrams/gantt_caterpro.*` | Verified | Independent Python math check: ES/EF/LS/LF, 2 critical paths (32d), F float=1d | Use exact 8 task durations/dependencies |
| CS-09 | Business Case Note: Calculate annual quotation loss (`600 × 18% × ₹9,000 = ₹9,72,000`), show all steps/assumptions, explain why estimate not promise, no invented implementation costs/ROI | `SWE PS 1.png` & `2.png`; `AGENTS.md` §4 & §5.D | Business Case & Scope Justification Note (MD + PDF) | `01_project_deliverables/04_Business_Case_and_Scope_Decision.md` (& `.pdf`) | Verified | Independent arithmetic check + negative check for fabricated costs/ROI | Verified ₹9,72,000/yr |
| CS-10 | Test Plan & Evidence: Strategy, Entry/Exit, BVA (guest count & event date), Equivalence Partitioning, Decision Table (kitchen-capacity rules), Positive/Negative scenarios, Traceability, Defect Log (explicitly labeled illustrative), Defect Density & DRE calculations | `SWE PS 1.png` & `2.png`; `AGENTS.md` §5.E | Test Plan & QA Evidence Package (MD + PDF + XLSX) | `01_project_deliverables/05_Test_Plan_and_Evidence.md` (& `.pdf`), `tables/Test_Cases_and_Defect_Log.xlsx` | Verified | Verify BVA/EP/Decision Table completeness + Defect Density & DRE math + zero fabricated execution claims | Illustrative size denominator explicitly justified |
| CS-11 | Risk Register (`P × I`), P×I Matrix, Exposure Ranking, Response & Owner, RMMM for Top 3 risks, separate Issue Log | `SWE PS 2.png`; `AGENTS.md` §5.F | Risk Register, RMMM & Issue Log | `01_project_deliverables/06_Risk_Register_and_Closure_Note.md` (& `.pdf`), `tables/Risk_and_Issue_Register.xlsx` | Verified | Verify all 9+ required risks, 1–5 scale consistency, RMMM top-3 depth, strict Risk vs Issue separation | Adopts Day 29 1–5×1–5 scale |
| CS-12 | Closure Note & Lessons Learned: Deliverable status, objectives achievement, limitations, outstanding risks, lessons learned, future release recommendations | `SWE PS 2.png`; `AGENTS.md` §5.G | Project Closure & Lessons Learned Note | `01_project_deliverables/06_Risk_Register_and_Closure_Note.md` (& `.pdf`) | Verified | Verify alignment with Day 30 & `AGENTS.md` §5.G | Specific, actionable, non-blaming |

---

## 3. Technical Explanation & Viva Prep Requirements (Phase 4)

| ID | Original Requirement | Source Location | Required Deliverable | Output Filename (Planned) | Status | Verification Method | Notes / Issues |
|---|---|---|---|---|---|---|---|
| TECH-01 | Comprehensive Project Technical Documentation explaining problem, system, stakeholders, requirements, modules, architecture, design decisions, UML elements, scheduling, testing, risk, finance, portal scope, limitations, alternatives (zero-knowledge baseline) | `AGENTS.md` §7–8; Prompt Phase 4 | Modular Technical Companion Collection | `02_technical_documentation/` (8 deep-dive documents) | Verified | Audit against all 20 Prompt Phase 4 bullets + 15-point `AGENTS.md` §7 checklist | Progressive 5-level teaching structure |
| VIVA-01 | Extensive Project Viva Preparation Document (basic to hard engineering questions, model answers, reasoning, examples, follow-ups) | Prompt Phase 4; Day 30 | Project Viva Prep Guide (MD + PDF) | `04_viva_and_revision/01_Project_Viva_Preparation.md` (& `.pdf`) | Verified | Verify 4-part Day 30 answer pattern + coverage of all project decisions | Covers tied critical paths, portal deferral, coupling, BVA, DRE |

---

## 4. Syllabus Learning Academy Requirements (Phase 5)

| ID | Original Requirement | Source Location | Required Deliverable | Output Filename (Planned) | Status | Verification Method | Notes / Issues |
|---|---|---|---|---|---|---|---|
| ACAD-01 | At least 30 numbered learning Markdown chapters covering every syllabus topic + extra lecture topics, built with 23-item pedagogical standard and 5-level progression | Prompt Phase 5; `AGENTS.md` §7–8 | 32 Numbered Syllabus Chapters | `03_syllabus_academy/01_*.md` through `32_*.md` | Verified | Count ≥ 30; verify all 23 pedagogical elements & source PDF page citations | Mapped to all 30 PDFs + extra topics |
| ACAD-02 | Master Syllabus Index, Topic-to-Chapter Mapping, Prerequisite Map, Glossary, Formula & Numerical Reference, Master Revision Guide, Syllabus Viva Question Bank, Coverage Audit | Prompt Phase 5 | 8 Academy Companion Guides + Diagram(s) | `03_syllabus_academy/00_*.md` & `04_viva_and_revision/02_Syllabus_Viva_Question_Bank.md` | Verified | Check all 8 artefacts exist and cross-link cleanly | Includes math/formula sheet across PERT, CPM, COCOMO, Metrics, Loss |

---

## 5. Quality Assurance & Final Submission Package (Phases 6–7)

| ID | Original Requirement | Source Location | Required Deliverable | Output Filename (Planned) | Status | Verification Method | Notes / Issues |
|---|---|---|---|---|---|---|---|
| QA-01 | Independent Strict External Examiner Audit (math, UML consistency, contradictions, unsupported assumptions, coverage, rendering) + fixes | `AGENTS.md` §11; Prompt Phase 6 | Final Quality Audit Report | `FINAL_QUALITY_AUDIT_REPORT.md` | Verified | 20-point checklist from `AGENTS.md` §11 + visual check of rendered images/PDFs | Fix all issues found before closing |
| PKG-01 | Clean final submission package with Master README, Deliverables Index, polished PDFs alongside editable MD/XLSX/PUML/SVG/PNG originals | Prompt Phase 7; `AGENTS.md` §6 | Final Submission Package + Root `README.md` | `README.md`, `DELIVERABLES_INDEX.md`, `05_final_submission_package/` | Verified | Navigation & file-link verification across all folders | Keep all editable originals intact |
