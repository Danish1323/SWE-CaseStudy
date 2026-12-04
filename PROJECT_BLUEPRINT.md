# PROJECT_BLUEPRINT.md — Phase 2 Documentation Architecture & Execution Blueprint

**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0 (Phase 2 Submission Gate)  
**Date:** 2026-12-04  
**Authority:** `AGENTS.md`, `SWE PS 1.png`, `SWE PS 2.png`, `Syllabus/Module 1–5.png`, `College Notes/Day_1`–`Day_30`

---

## 1. Proposed Folder Structure

```text
SWE Case Study/
├── AGENTS.md                               # Existing project rules (untouched)
├── SWE PS 1.png                            # Case study image 1 (untouched)
├── SWE PS 2.png                            # Case study image 2 (untouched)
├── Syllabus/                               # Official syllabus images (untouched)
├── College Notes/                          # 30 Student Book PDFs (untouched)
│
├── README.md                               # Master entry point & navigation guide (Phase 7)
├── DELIVERABLES_INDEX.md                   # Complete file directory with links & formats (Phase 7)
├── PROJECT_STATUS.md                       # Live phase & milestone tracker
├── WORK_LOG.md                             # Timestamped engineering log
├── SOURCE_INVENTORY.md                     # Complete source verification & transcriptions
├── SYLLABUS_COVERAGE_MATRIX.md             # Official syllabus ↔ PDFs ↔ Academy chapters map
├── MASTER_COMPLIANCE_MATRIX.md             # Requirement-to-deliverable compliance audit
├── REQUIREMENTS_TRACEABILITY.md            # Full FR/NFR ↔ UML ↔ Test Case RTM
├── DECISION_LOG.md                         # Engineering, scope, and academic decisions
├── ASSUMPTIONS_REGISTER.md                 # Explicit non-case-study assumptions
├── PROJECT_BLUEPRINT.md                    # This Phase 2 architecture & approval blueprint
├── FINAL_QUALITY_AUDIT_REPORT.md           # Phase 6 strict external examiner audit
│
├── 01_project_deliverables/                # PHASE 3 — Core CaterPro Examination Deliverables
│   ├── 01_SRS_CaterPro.md                  # IEEE 830 + Day 13 SRS (11 FRs, 6 measurable NFRs)
│   ├── 01_SRS_CaterPro.pdf                 # Polished submission PDF
│   ├── 02_UML_and_Design_Package.md        # All 6 UML explanations + Cohesion/Coupling + Architecture
│   ├── 02_UML_and_Design_Package.pdf       # Polished submission PDF (with embedded vector diagrams)
│   ├── 03_Project_Plan_and_Schedule.md     # WBS, CPM (32d dual critical paths), Gantt, Milestones, Resources
│   ├── 03_Project_Plan_and_Schedule.pdf    # Polished submission PDF (with network & Gantt charts)
│   ├── 04_Business_Case_and_Scope_Decision.md  # ₹9,72,000 loss calculation + Customer Portal scope decision
│   ├── 04_Business_Case_and_Scope_Decision.pdf # Polished submission PDF
│   ├── 05_Test_Plan_and_Evidence.md        # Test Strategy, BVA, EP, Decision Table, Test Cases, Illustrative Defect Log/DRE
│   ├── 05_Test_Plan_and_Evidence.pdf       # Polished submission PDF
│   ├── 06_Risk_Register_and_Closure_Note.md # P×I Matrix, Ranked Risks, Top-3 RMMM, Separate Issue Log, Closure & Lessons
│   ├── 06_Risk_Register_and_Closure_Note.pdf # Polished submission PDF
│   ├── diagrams/                           # Editable source + SVG + PNG exports
│   │   ├── 01_use_case_caterpro.{puml,svg,png}
│   │   ├── 02_class_diagram_caterpro.{puml,svg,png}
│   │   ├── 03_sequence_create_quotation.{puml,svg,png}
│   │   ├── 04_sequence_confirm_booking.{puml,svg,png}
│   │   ├── 05_activity_quotation_booking.{puml,svg,png}
│   │   ├── 06_state_booking_lifecycle.{puml,svg,png}
│   │   ├── 07_architecture_layered_caterpro.{puml,svg,png}
│   │   ├── 08_cpm_network_diagram.{puml,svg,png} (or structured graphviz/SVG)
│   │   ├── 09_gantt_chart_caterpro.{svg,png}
│   │   └── 10_risk_pi_heatmap.{svg,png}
│   └── tables/                             # Editable spreadsheets & CSVs
│       ├── RTM_CaterPro.xlsx
│       ├── CPM_Schedule_and_WBS.xlsx
│       ├── Test_Cases_and_Defect_Log.xlsx
│       └── Risk_and_Issue_Register.xlsx
│
├── 02_technical_documentation/             # PHASE 4 — Deep-Dive CaterPro Technical Companion
│   ├── 01_System_Overview_and_Business_Context.md
│   ├── 02_Stakeholders_and_Requirements_Deep_Dive.md
│   ├── 03_Architecture_Modules_Cohesion_and_Coupling.md
│   ├── 04_UML_Master_Walkthrough_Every_Diagram_and_Symbol.md
│   ├── 05_Scheduling_CPM_and_Resource_Engineering.md
│   ├── 06_Testing_BVA_EP_Decision_Tables_and_QA_Metrics.md
│   ├── 07_Risk_Management_Financial_Case_and_Portal_Scope.md
│   └── 08_Limitations_Alternatives_and_Design_Tradeoffs.md
│
├── 03_syllabus_academy/                    # PHASE 5 — Complete SE & PM Syllabus Academy (32 Chapters + 7 Guides)
│   ├── 00_MASTER_SYLLABUS_INDEX.md
│   ├── 00_TOPIC_TO_CHAPTER_MAPPING.md
│   ├── 00_PREREQUISITE_DEPENDENCY_MAP.md   (+ diagram in diagrams/)
│   ├── 00_GLOSSARY.md
│   ├── 00_FORMULAS_AND_NUMERICAL_REFERENCE.md
│   ├── 00_MASTER_REVISION_GUIDE.md
│   ├── 00_SYLLABUS_COVERAGE_AUDIT.md
│   ├── 01_nature_of_software_crisis_and_se_intro.md        (Day 1)
│   ├── 02_software_development_life_cycle.md               (Day 2)
│   ├── ... (sequentially numbered 01 through 32; see §5 below)
│   ├── 32_closure_viva_and_course_consolidation.md         (Day 30)
│   └── diagrams/                           # Pedagogical SVG/PNG/PUML visuals for learning chapters
│
├── 04_viva_and_revision/                   # PHASES 4 & 5 — Examination Viva & Defence Banks
│   ├── 01_Project_Viva_Preparation.md      # CaterPro-specific basic-to-hard viva Q&A + follow-ups
│   ├── 01_Project_Viva_Preparation.pdf
│   ├── 02_Syllabus_Viva_Question_Bank.md   # Comprehensive 5-module syllabus viva bank
│   └── 02_Syllabus_Viva_Question_Bank.pdf
│
└── 05_final_submission_package/            # PHASE 7 — Clean, Submission-Ready Index & Consolidated PDFs
    ├── 00_Submission_Cover_and_Index.md / .pdf
    └── (Clean curated copies/symlinks or packaged PDFs + Master Portfolio Summary)
```

---

## 2. Complete List of Planned Deliverables & Formats

| Category | Deliverable | Editable Formats | Export / Visual Formats |
|---|---|---|---|
| **Governance** | 11 root governance, traceability, audit, and navigation files | `.md` | `.md` (+ audit summary PDF in Phase 7) |
| **Phase 3 (Core)** | 6 primary CaterPro deliverables (SRS, UML/Design, Project Plan, Business Case/Scope, Test Plan/QA, Risk/RMMM/Closure) | `.md`, `.puml`, `.xlsx` | `.pdf`, `.svg`, `.png` |
| **Phase 4 (Tech)** | 8 CaterPro Technical Companion chapters + Project Viva Preparation Guide | `.md` | `.pdf` (for Viva Prep & consolidated guide) |
| **Phase 5 (Academy)** | 32 sequentially numbered Syllabus Learning Chapters + 7 Academy Reference Guides + Syllabus Viva Question Bank | `.md`, `.puml` | `.svg`, `.png`, `.pdf` (for Syllabus Viva Bank & Formula Sheet) |
| **Phase 6–7 (QA/Pkg)** | Strict Examiner Audit Report + Clean Final Submission Package | `.md` | `.pdf` |

---

## 3. Mapping Between Case-Study Requirements and Output Documents

| Case Study 130 Requirement (`SWE PS 1.png` & `2.png`) | Primary Output File(s) | Secondary / Supporting Artefacts |
|---|---|---|
| Elicitation (interviews + existing forms/spreadsheets) across customers, sales, kitchen, owner | `01_project_deliverables/01_SRS_CaterPro.md` (§2, Appendix A) | `02_technical_documentation/02_*` |
| Complete IEEE 830-style SRS with **11 FRs**, **6 measurable NFRs**, constraints, **MoSCoW** | `01_project_deliverables/01_SRS_CaterPro.md` (& `.pdf`) | `REQUIREMENTS_TRACEABILITY.md`, `RTM_CaterPro.xlsx` |
| Requirements Traceability Matrix linking every FR to test case(s) | `REQUIREMENTS_TRACEABILITY.md`, `01_SRS_CaterPro.md` (Appendix B), `05_Test_Plan_and_Evidence.md` | `tables/RTM_CaterPro.xlsx` |
| Customer Portal (+25 days) properly justified scope decision & owner | `01_project_deliverables/04_Business_Case_and_Scope_Decision.md` (& `.pdf`) | `DECISION_LOG.md` (`DEC-02`), `01_SRS_CaterPro.md` (§1.3 Scope) |
| UML Package: Use Case, Class, Sequence (`Create Quotation` & `Confirm Booking`), Activity, Booking State Machine (consistent) | `01_project_deliverables/02_UML_and_Design_Package.md` (& `.pdf`) | `diagrams/01_*`–`07_*` (`.puml`, `.svg`, `.png`), `02_technical_documentation/04_*` |
| Written Cohesion & Coupling justification (Quotation vs. Capacity Scheduling) | `01_project_deliverables/02_UML_and_Design_Package.md` (§7) | `02_technical_documentation/03_*` |
| WBS, Dependency/Network Diagram, Forward & Backward Pass, Dual Critical Paths (32 days), Float (F=1d), Gantt with Zero-Duration Milestones (`Master Data Ready`, `System Live`), Resource Allocation | `01_project_deliverables/03_Project_Plan_and_Schedule.md` (& `.pdf`) | `diagrams/08_cpm_network_diagram.*`, `09_gantt_chart_caterpro.*`, `tables/CPM_Schedule_and_WBS.xlsx` |
| Business Case Note: `600 × 18% × ₹9,000 = ₹9,72,000` annual loss, steps, assumptions, estimate-vs-promise rationale | `01_project_deliverables/04_Business_Case_and_Scope_Decision.md` (& `.pdf`) | `02_technical_documentation/07_*` |
| Test Plan & Evidence: BVA (guest count & event date), EP, Decision Table (kitchen-capacity), Pos/Neg tests, Illustrative Defect Log, Defect Density & DRE | `01_project_deliverables/05_Test_Plan_and_Evidence.md` (& `.pdf`) | `tables/Test_Cases_and_Defect_Log.xlsx`, `02_technical_documentation/06_*` |
| Risk Register (`P × I`), P×I Matrix, Exposure Ranking, Top-3 RMMM, Separate Issue Log, Closure & Lessons Learned | `01_project_deliverables/06_Risk_Register_and_Closure_Note.md` (& `.pdf`) | `diagrams/10_risk_pi_heatmap.*`, `tables/Risk_and_Issue_Register.xlsx` |

---

## 4. Proposed Diagramming & Document-Generation Tools

### Currently Installed & Verified in Workspace Environment
- **Python 3.14.3** with `reportlab` (4.4.10), `pillow` (12.1.1), `python-docx` (1.2.0), `python-pptx` (1.0.2), `xlsxwriter` (3.2.9), `lxml` (6.0.2)
- **OpenJDK 25.0.2** (`/opt/homebrew/opt/openjdk/bin/java`)
- **Google Chrome** (`/Applications/Google Chrome.app`) — supports headless high-res HTML/CSS/SVG → PDF printing
- **Homebrew 7.0.15** (`brew`) & **Node.js v22.22.0** (`npm` / `npx`)

### Recommended Installations (Requires User Approval)
1. **PlantUML (`plantuml`) + Graphviz (`graphviz`)** via `brew install plantuml graphviz`:
   - *Why needed:* Explicitly preferred by `AGENTS.md` §5.B (*"Use PlantUML as the preferred diagramming language"*). Generates `.svg` and high-DPI `.png` directly from editable `.puml` files for Use Case, Class, Sequence, Activity, State Machine, Architecture, and Network diagrams.
   - *Alternatives:* (a) Custom Python/SVG generators rendered via Chrome/Pillow; (b) Mermaid CLI (`@mermaid-js/mermaid-cli`) via `npx`, though Mermaid has weaker strict UML notation (e.g., association multiplicities/visibilities/sequence `alt`/`opt` frames) compared to PlantUML.
2. **PDF Generation Strategy (No extra install needed):**
   - Build a clean Python Markdown/HTML → Styled Print CSS → **Google Chrome Headless (`--print-to-pdf`)** pipeline that embeds our high-res SVG diagrams directly as crisp vectors inside paginated academic PDFs with cover metadata, running headers/footers, TOC, and styled tables.
   - *Alternative:* `brew install pandoc` + LaTeX/WeasyPrint (heavier install; Chrome HTML+CSS gives tighter control over tables and embedded PlantUML SVGs).
3. **Spreadsheet Generation (No extra install needed):**
   - Already have Python `xlsxwriter` 3.2.9 to generate formatted `.xlsx` workbooks with live Excel formulas (`ES/EF/LS/LF`, `Float`, `Exposure = P*I`, `Defect Density`, `DRE`)!

---

## 5. Proposed Syllabus Learning-Document Structure (Phase 5)

**32 Sequential Chapters** (exceeding the minimum 30-chapter target) + **8 Companion Guides** (`00_*` + Syllabus Viva Bank), structured so every chapter adheres to the **23-point pedagogical specification** and **5-level progressive teaching structure** (Level 1 Absolute Beginner → Level 5 Professional Engineering Judgement):

| Ch # | Proposed Filename | Source PDF(s) & Official Syllabus Coverage |
|---:|---|---|
| 01 | `01_nature_of_software_crisis_and_se_intro.md` | Day 1 — Nature of Software, Software Crisis, SE Intro (Mod I) |
| 02 | `02_software_development_life_cycle.md` | Day 2 — SDLC 7 Phases, Outputs, Process Models Overview (Mod I) |
| 03 | `03_waterfall_model.md` | Day 3 — Waterfall Model (Mod I) |
| 04 | `04_incremental_model.md` | Day 4 — Incremental Model (Mod I) |
| 05 | `05_spiral_model.md` | Day 5 — Spiral Model & Risk Cycles (Mod I) |
| 06 | `06_prototype_model.md` | Day 6 — Prototype Model (Throwaway vs Evolutionary) (Mod I) |
| 07 | `07_agile_model.md` | Day 7 — Agile Model & Manifesto (Mod I) |
| 08 | `08_software_engineering_principles_and_characteristics.md` | Day 8 — SE Principles & Software Characteristics (Mod I) |
| 09 | `09_requirements_engineering_process.md` | Day 9 — RE Process (6 Stages) (Mod II) |
| 10 | `10_functional_and_non_functional_requirements.md` | Day 10 — Functional & Measurable NFRs (Mod II) |
| 11 | `11_requirements_elicitation_and_stakeholder_analysis.md` | Day 11 — Elicitation Techniques & Power–Interest Matrix (Mod II) |
| 12 | `12_requirements_analysis_moscow_and_conflicts.md` | Day 12 — Requirement Analysis, MoSCoW, Conflict Resolution (Mod II + Lecture Ext.) |
| 13 | `13_software_requirements_specification_srs.md` | Day 13 — IEEE 830 & Common SRS Structure, RTM (Mod II) |
| 14 | `14_requirements_validation_feasibility_management.md` | Day 14 — Validation, 5-Dim Feasibility, Req Management (Mod II) |
| 15 | `15_software_design_modularity_cohesion_coupling.md` | Day 15 — Design Concepts, Modularity, 7 Cohesion & 7 Coupling Types (Mod III) |
| 16 | `16_software_architecture_and_design_styles.md` | Day 16 — Architectural Design, 5 Styles, Quality Attributes, ADRs (Mod III) |
| 17 | `17_object_oriented_design_and_uml_overview.md` | Day 17 (§1–3, §10–11) — OOD & UML Foundations (Mod III) |
| 18 | `18_uml_use_case_and_class_diagrams.md` | Day 17 (§4–5) — Structural & Goal UML: Use Case & Class Diagrams (Mod III) |
| 19 | `19_uml_sequence_activity_state_deployment_diagrams.md` | Day 17 (§6–9) — Behavioral & Physical UML: Sequence, Activity, State, Deployment (Mod III) |
| 20 | `20_testing_fundamentals_vv_and_levels.md` | Day 18 — V&V, Error-Defect-Failure, Unit/Integration/System/Acceptance (Mod IV) |
| 21 | `21_black_box_white_box_and_test_design.md` | Day 19 — Black/White Box, EP, BVA, Decision Tables, State Tests, Regression (Mod IV) |
| 22 | `22_sqa_software_metrics_and_maintenance.md` | Day 20 — SQA vs QC, Metrics (Defect Density, DRE, Complexity), 4 Maintenance Types (Mod IV) |
| 23 | `23_project_management_wbs_and_gantt.md` | Day 21 — PM Fundamentals, Charter, WBS (100% rule), Gantt Charts (Mod V) |
| 24 | `24_pert_cpm_and_critical_path_analysis.md` | Day 22 — PERT & CPM, Forward/Backward Pass, Float, Schedule Compression (Mod V) |
| 25 | `25_cost_estimation_cocomo_and_business_case.md` | Day 23 (§1–7) — Size/Effort/Cost, Basic COCOMO, Business Case Math (Mod V) |
| 26 | `26_risk_management_rmmm_and_issue_logs.md` | Day 23 (§8–10) & Day 29 (§6) — Risk vs Issue, P×I Matrix, RMMM, Risk Register (Mod V) |
| 27 | `27_configuration_management_git_and_change_control.md` | Day 24 — SCM, Baselines, Git Architecture & Workflows, Change Control (Mod V) |
| 28 | `28_agile_pm_scrum_and_sprint_planning.md` | Day 25 — Agile PM, Scrum Roles/Events/Artefacts, Story Points, Velocity, DoD (Mod V) |
| 29 | `29_project_documentation_presentation_and_jira.md` | Day 26 — Project Documentation Standards, Presentation, Jira Workflows (Mod V) |
| 30 | `30_bdd_gherkin_and_testable_acceptance_criteria.md` | Day 27 — BDD, Gherkin Given-When-Then, Scenario Outlines, Three Amigos (Extra Lecture Topic) |
| 31 | `31_end_to_end_project_integration_and_quality_audit.md` | Days 28–29 — End-to-End Integration, Quality Audit, Triage, Handover (Extra Lecture Topic) |
| 32 | `32_closure_viva_and_course_consolidation.md` | Day 30 — Presentation Storytelling, 4-Part Viva Method, Lessons Learned, Rubric (Mod V) |

---

## 6. Dependencies, Source Gaps & Missing Information

1. **All 38 Source Files Accessible:** Every image and all 30 PDFs (214 pages) are complete and readable. No corrupted or scanned/unreadable PDFs exist.
2. **External Tool Dependency:** `plantuml` and `graphviz` are not yet installed via Homebrew (`java` via OpenJDK 25 is already installed).
3. **Identified Academic/Case-Study Ambiguities (Handled via Explicit Decisions/Assumptions):**
   - **Kitchen Capacity & Guest/Date Numeric Thresholds:** Not given numerically in `SWE PS 1.png`; proposed explicit parameter set in `ASSUMPTIONS_REGISTER.md` (`ASM-02`, `ASM-03`, `ASM-04`).
   - **Illustrative KLOC / Defect Counts:** Required for Defect Density & DRE without fabricated live execution (`DEC-05`, `ASM-08`).
   - **Academic Cover Metadata:** Student name, institution/department, course code, guide name, and optional project start calendar date (or generic Day 1–32) are not in the repository.

---

## 7. Important Decisions Requiring User Approval Before Phase 3

1. **Tool Installation (`DEC-08`):** Approve running `brew install plantuml graphviz` (free, open-source local tools) to render all PlantUML `.puml` diagrams into `.svg` and `.png`?
2. **Customer Portal Scope (`DEC-02`):** Approve deferring the 25-day online Customer Portal to **Release 2** (`Won't have this time` for Release 1) so the internal CaterPro baseline remains **32 working days**?
3. **Kitchen-Capacity & Date Boundary Assumptions (`ASM-02`, `ASM-03`, `ASM-04`):** Approve our proposed baseline rules (`20–149` guests = Standard Team [2 teams available]; `150–1,000` guests = single Large Kitchen Team; booking lead time `3–365` days ahead; `≥ 25%` advance deposit to confirm), OR provide different thresholds from your faculty?
4. **Proposed Architecture & Illustrative QA Benchmark (`DEC-05`, `DEC-06`):** Approve the stack-neutral **Modular Layered Client–Server Web App** architecture and **`8.0 KLOC` illustrative benchmark** (explicitly labeled non-executed) for Defect Density/DRE demonstration?
5. **Cover Page / Calendar Metadata:** Provide optional details (Student Name, Roll No., College/University, Course Name/Code, Calendar Start Date for Gantt chart, or keep generic `Working Day 1`–`Day 32` + generic academic header)?
