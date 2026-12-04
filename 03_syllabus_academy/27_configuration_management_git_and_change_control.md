# Chapter 27: Software Configuration Management, Change Control, and Version Control with Git

**Syllabus Module:** Module V — Software Project Management (`5.9 Configuration Management`, `5.10 Version Control (Git)`, plus Lecture Extension `E2 Controlled Change Management`)  
**Primary College Source:** `Day_24_Configuration_Management_Git_Version_Control_and_Change_Management_Student_Book.pdf` (Pages 1–6) *(cross-referenced with `Day_14` §9 Change-Control Workflow)*  
**Related CaterPro Deliverables:** [01_SRS_CaterPro.md](../01_project_deliverables/01_SRS_CaterPro.md) (§5.2) | [DECISION_LOG.md](../DECISION_LOG.md) (`DEC-02`) | [06_Risk_Register_and_Closure_Note.md](../01_project_deliverables/06_Risk_Register_and_Closure_Note.md) (`ISS-03`, `ISS-04`, `R-05`) | [01_project_deliverables/diagrams/](../01_project_deliverables/diagrams/)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. Define **Software Configuration Management (SCM)** and explain why disciplined change control prevents overwritten work, untracked requirements, and irreproducible builds.
2. Explain all six core SCM concepts: **Configuration Item (CI)**, **Version**, **Baseline**, **Change Request (CR)**, **Configuration Status Accounting**, and **Configuration Audit**.
3. Apply the **8-step Controlled Change Workflow** (including Change-Impact Analysis across requirements, design, code, tests, schedule, cost, and security).
4. Explain **Git's four main areas** (Working Tree, Staging Area/Index, Local Repository, Remote Repository) and trace everyday Git commands (`status`, `add`, `commit`, `diff`, `branch`, `switch`, `merge`, `pull`, `push`, `tag`).
5. Apply healthy **branching practices** and resolve **merge conflicts** safely without blindly breaking business rules.
6. Distinguish **Change Management (Governance Process)** from **Git (Version-Control Tool)** and map CaterPro's documents, PlantUML sources, master data, and code modules to controlled baselines.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **Requirements Management & Baselines** ([Chapter 14](14_requirements_validation_feasibility_management.md)): Why approved SRS versions require formal change control.
- **Software Maintenance Workflow** ([Chapter 22](22_sqa_software_metrics_and_maintenance.md)): How post-release fixes flow through controlled version-control branches and regression tests.
- **Modular Software Architecture** ([Chapter 15](15_software_design_modularity_cohesion_coupling.md)): Why modular boundaries reduce merge conflicts when multiple developers work in parallel.

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner)*

Have you ever worked on a group presentation saved on a shared folder with filenames like:
`Project_FINAL.pptx` → `Project_FINAL_v2.pptx` → `Project_FINAL_REAL_FINAL.pptx` → `Project_FINAL_fixed_Thursday.pptx`?

Then on presentation morning, two terrible things happen:
1. Your teammate edited `v2` while you edited `REAL_FINAL`, so **half of your slides vanished**.
2. A teacher asks why Slide 4 has an old cost figure, and **nobody remembers who changed it, when, or why**.

**Version Control (`Git`)** fixes the file chaos: instead of renaming files `FINAL_v2`, Git keeps one clean folder and records numbered snapshots (**Commits**) showing *who changed which line, when, and why*, lets two teammates work safely on separate **Branches**, and stops anyone from silently overwriting another person's edits (**Merge Conflicts**).

Yet Git alone still isn't enough! Imagine an architect and carpenter working on a house: Git is like a **time-stamped camera + blueprint cabinet** recording every line drawn on the blueprints. **Software Configuration Management (SCM)** and **Change Control** are the **building-permit rules** deciding *which blueprints are frozen for construction (`Baseline`), whether adding a second balcony (`Change Request`) delays opening day (`Impact Analysis`), who has authority to approve it (`Owner / CCB`), and verifying the built house actually matches the approved blueprint (`Configuration Audit`)!*

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

### 4.1 What Is SCM? (Day 24 §1, p. 1)
**Software Configuration Management (SCM)** is the disciplined process of identifying, organizing, tracking, and controlling changes to **all** software artefacts across the lifecycle—including source code, SRS documents, UML diagrams, test cases, build scripts, database schemas, configuration files, and user guides.

### 4.2 Six Core SCM Concepts (Day 24 §2, p. 1)
| SCM Concept | Engineering Definition | CEMS Example (Day 24) | CaterPro Example |
|---|---|---|---|
| **Configuration Item (CI)** | Any work artefact selected for controlled version & change management | SRS, registration service, test plan, deployment config | `01_SRS_CaterPro.md`, `02_class_diagram_caterpro.puml`, `CapacityService`, `RTM_CaterPro.xlsx` |
| **Version** | A specific recorded state or revision of a CI | Registration service before and after a capacity fix | `CATERPRO-SRS-v1.0` vs. future `v1.1` |
| **Baseline** | An agreed, frozen reference set of artefacts used for downstream work or comparison | Approved SRS & design at end of requirements review | `M0` Charter Baseline (`DEC-02`), `M1: Master Data Ready` (Day 13), `M4` Release `v1.0.0` |
| **Change Request (CR)** | A documented proposal to modify an approved CI or baseline | Add a waitlist when an event reaches capacity | `CR-01`: Add Online Customer Portal (`+25` dev days) — evaluated & deferred (`DEC-02`) |
| **Configuration Status Accounting** | Recording and reporting the lifecycle state and history of CIs and CRs | Which CRs are approved, implemented, tested, and released | `DECISION_LOG.md`, `MASTER_COMPLIANCE_MATRIX.md`, `WORK_LOG.md` |
| **Configuration Audit** | Objective check verifying that a release contains all required, approved items | Confirm release bundles exact tested code, config, and docs | Phase 6 Final Audit confirming SRS, UML, CPM, Tests, Risks match `100%` |

### 4.3 What Core Problem Do SCM & Git Solve?
Without SCM and Git:
- Team members accidentally overwrite concurrent changes.
- Scattered unversioned spreadsheets cause pricing conflicts (`ISS-04`: 3 conflicting price spreadsheets in CaterPro!).
- Untested features leak into production without rollback capability, and teams cannot reproduce or audit which version caused a defect.

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 The 8-Step Controlled Change Workflow (Day 24 §3, pp. 1–2)
Before touching a single line of baselined requirements or code, controlled engineering follows an 8-step gate:
1. **Record the Change Request (CR)** and state the business need.
2. **Analyze Impact** across **all eight dimensions**: requirements, design/UML, code, tests, schedule (CPM float!), cost, security, and documentation.
3. **Approve, Reject, Defer, or Request Clarification** via the project's authority (in SE standards `[Supplementary SE Standard]`, the **Change Control Board — CCB**; in CaterPro, the **Owner + PM**).
4. **Update relevant work items** (Jira/RTM) and identify every affected CI.
5. **Implement the change** inside a controlled version-control branch (`feature/...`).
6. **Review and test** (peer code review + unit, integration, regression suites).
7. **Merge and prepare release** following branch-protection and approval policies.
8. **Record release version, release notes, test evidence, and follow-up actions.**

*(Proportionate Rigor Principle, Day 24 p. 2: A tiny student app uses lightweight CRs and PR reviews; safety-critical or financial software demands formal CCB sign-off.)*

### 5.2 Git's Architecture: The Four Main Areas (Day 24 §5, p. 2)
Unlike naive file-copying, **Git** is a **distributed version control system** operating across **four distinct areas**:

```mermaid
flowchart LR
    WT["1. Working Tree (Files edited on disk)"] -- "git add file" --> SA["2. Staging Area / Index (Selected snapshot)"]
    SA -- "git commit -m msg" --> LR["3. Local Repository (Commit history and branches)"]
    LR -- "git push" --> RR["4. Remote Repository (Shared team server)"]
    RR -- "git pull / fetch" --> LR
```

- **Commit:** An immutable snapshot of staged changes plus metadata (author, timestamp, message, parent commit pointer). Internally `[Supplementary SE Standard]`, Git links commits as a **Directed Acyclic Graph (DAG)** so history can branch and merge cleanly.
- **Branch:** A lightweight movable pointer to a line of development—isolating unfinished work from the stable `main` baseline.
- **Remote:** A named pointer (typically `origin`) to a shared server repository enabling multi-developer collaboration.

### 5.3 Essential Git Command Reference (Day 24 §6, pp. 2–3)
| Command | Purpose | Key Practical Note |
|---|---|---|
| `git --version` / `git init` | Verify Git / create new local repo | Run `init` only in project root |
| `git clone <URL>` | Copy an existing remote repo locally | Sets up `origin` remote automatically |
| `git status` | Inspect modified, staged, and untracked files | Run constantly before staging or switching |
| `git diff` / `git diff --staged` | Inspect unstaged / staged line changes | Always inspect before committing (`Day 24 p. 3`) |
| `git add <file>` / `git add .` | Move changes from Working Tree → Staging Area | Prefer targeted `git add <file>` to avoid secrets/junk |
| `git commit -m "msg"` | Record Staging Area snapshot into Local Repo | Write clear, single-purpose commit messages |
| `git log --oneline` | Inspect concise commit history | Traces which commit introduced a rule or bug |
| `git branch` / `git switch -c feature/x` | List branches / create & switch to feature branch | Isolates work away from protected `main` |
| `git merge <branch>` | Combine another branch into current branch | Triggers conflict markers if same lines diverged |
| `git pull` / `git push` | Fetch+merge remote changes / send local commits | Pull/sync carefully before opening PR |
| `git tag -a v1.0.0 -m "..."` | Attach immutable annotated release tag | Marks approved baseline (`git show v1.0.0`) |

### 5.4 Branching Discipline & Merge Conflict Resolution (Day 24 §8–9, pp. 3–4)
- **Five Healthy Practices (Day 24 p. 3):** (1) Small, focused commits; (2) Short-lived feature branches (avoids painful merge drift); (3) Mandatory Pull Request / peer code review; (4) Protected `main` branch requiring passing tests; (5) Strict `.gitignore` blocking build artefacts, `.env` secrets, and local IDE files.
- **How Merge Conflicts Work (`Day 24 §9` + 3-Way Merge `[Supplementary SE Standard]`):** When two branches edit the exact same region of a file relative to their common ancestor commit (`base`), Git pauses and inserts conflict markers (`<<<<<<< HEAD`, `=======`, `>>>>>>> branch-name`). **A merge conflict is NOT data loss—it is Git safely refusing to guess which business logic should win!**
- **5-Step Safe Resolution (Day 24 pp. 3–4):**
  1. Read the conflicted file carefully to understand *both* sets of changes.
  2. Discuss intended behavior with the teammate who authored the competing edit.
  3. Edit the file manually to produce the correct combined logic and delete all conflict markers.
  4. Run unit/integration tests and inspect `git diff` (**crucial:** never blindly click "Accept Incoming/Current" on authorization or capacity logic!).
  5. `git add` the resolved file and complete the merge commit.

### 5.5 Change Management ≠ Git (Day 24 §11, p. 4)
A classic exam question tests whether you confuse the **tool** with the **process**:
- **Change Management / SCM** defines *governance*: how changes to **requirements, UML, tests, configs, and code** are requested, impact-analyzed, approved, verified, and audited.
- **Git** is a *version-control tool* that stores file diffs, branches, commits, merges, and tags to *support* SCM for repository artefacts. Committing bad code cleanly into Git does NOT make it approved or correct!

---

## 6. Conceptual Workflows & Qualitative Mechanics

*(Note: Configuration Management and Git workflows are **qualitative process and graph mechanics** rather than numerical formulas. Below we trace an exact step-by-step Git + CR workflow and conflict scenario.)*

### 6.1 Concrete Git + Annotated Release Workflow (Day 24 §7 & §10)
```bash
# 1. Start from clean updated main baseline
git status
git switch -c feature/capacity-lock-check

# 2. Edit domain rule & unit/concurrency tests, then inspect changes
git diff
git add src/services/CapacityService.js tests/capacity.bva.test.js
git diff --staged

# 3. Commit atomically with traceable requirement/issue ID
git commit -m "FR-04/FR-05: Enforce 150-guest Large Team boundary and row lock"
git push -u origin feature/capacity-lock-check

# 4. After PR review & passing tests, merge to main and tag release
git switch main
git merge --no-ff feature/capacity-lock-check
git tag -a v1.0.0 -m "CaterPro Release 1 baseline (M4 System Live)"
git push origin main v1.0.0
```
*(Notice Semantic Versioning `[Supplementary SE Standard]`: `MAJOR.MINOR.PATCH`, e.g., `v1.0.0` → Release 1 internal launch; `v1.1.0` → backwards-compatible feature; `v2.0.0` → Release 2 Customer Portal major milestone!)*

---

## 7. Practical Examples

### 7.1 General Non-CaterPro Example (Payroll Tax Rule Change)
A payroll app updates income-tax brackets for a new fiscal year. Rather than SSHing into the production server and editing `tax.py` live (`Risk!`), the team logs `CR-2026-04` (**Step 1**), confirms `NFR` accuracy & regression test scope (**Step 2**), gets Finance Lead approval (**Step 3**), creates branch `feature/fy26-tax-slabs` (**Step 5**), attaches unit boundary tests (**Step 6**), merges via PR review (**Step 7**), and tags `v2.3.1` with audit evidence (**Step 8**).

### 7.2 College Note Running Example: CEMS (Day 24 pp. 1–4)
In Day 24, the **CEMS** team illustrates every SCM principle:
- **Waitlist Change Request (p. 1, p. 6):** Adding a waitlist when an event fills up touches Requirements (`SRS`), Design, Registration Service, Tests, Schedule, and Docs.
- **Branching Workflow (p. 3):** Developer switches to `feature/registration-validation`, edits `src/registration.js` and `tests/registration.test.js`, inspects `git diff --staged`, commits `"Add registration validation"`, pushes, and opens a Pull Request.
- **Tagging Release (p. 4):** `git tag -a v1.0.0 -m "CEMS first release"`, verified via `git show v1.0.0`—reminding students that a Git tag marks a commit reference, **not** a substitute for running the release checklist or taking backups!

### 7.3 Direct CaterPro Case Study 130 Application
*(Aligned with `01_SRS_CaterPro.md` §5.2, `DECISION_LOG.md`, and `06_Risk_Register_and_Closure_Note.md`)*

#### A. CaterPro Configuration Items (CIs) & Baselines
1. **Documentation & Modeling CIs (Current Package):**
   - Requirements Baseline: `01_SRS_CaterPro.md` (`CATERPRO-SRS-v1.0`), `REQUIREMENTS_TRACEABILITY.md`, `RTM_CaterPro.xlsx`.
   - Design Baseline: Editable PlantUML sources `01_use_case_caterpro.puml` through `07_architecture_layered_caterpro.puml` + SVG/PNG exports.
   - Planning & QA CIs: `03_Project_Plan_and_Schedule.md`, `CPM_Schedule_and_WBS.xlsx`, `05_Test_Plan_and_Evidence.md`, `Test_Cases_and_Defect_Log.xlsx`, `Risk_and_Issue_Register.xlsx`.
2. **Proposed Software Implementation CIs (`ASM-07`):**
   - `MasterData` (`PriceSchedule` schema/seed scripts), `QuotationService`, `CapacityService`, `BookingService`, `PaymentService`, `ChecklistService`, BVA/Decision-Table test suites, and environment config templates (secrets excluded via `.gitignore`!).
3. **CaterPro Baselines:** `M0` Charter Baseline (`DEC-02`) → `CATERPRO-SRS-v1.0` → `M1: Master Data Ready` (Day 13) → `M2` Core Build Complete (Day 23) → `M4: System Live` (`v1.0.0-caterpro`, Day 32).

#### B. CaterPro 8-Step Change Workflow Example (`CR-01` vs. `CR-02`)
- **Real Project Example — `CR-01`: Owner Requests Online Customer Portal (`ISS-03` / `DEC-02`):**
  1. *Record CR:* Owner asks for customers to browse menus and quote themselves online.
  2. *Analyze Impact:* Impacts SRS (`FR-EXT-01`), Architecture (public API security/PII/CSRF), Schedule (**+25 dev days**, inflating 32d by ~78%!), Risk (`R-05`), and Staff Adoption (`R-02`).
  3. *Decision:* **Defer to Release 2 (`Won't Have This Time`)** approved by Owner + PM (`DEC-02`).
  4. *Record Status:* Logged in `DECISION_LOG.md` (`DEC-02`), `01_SRS_CaterPro.md` (§1.2, §4), and `04_Business_Case_and_Scope_Decision.md` (§5). *(Release 1 `32-day` baseline remains protected!)*
- **Hypothetical Implementation Example — `CR-02`: Owner Changes Large Team Threshold from `150` to `120` Guests:**
  - *Impacted CIs:* `ASSUMPTIONS_REGISTER.md` (`ASM-02`), `01_SRS_CaterPro.md` (`BR-02`), `CapacityService` config/logic, Guest BVA tests (`149/150/151 → 119/120/121`), Decision Table (`DT-R3..R8`). Notice that thanks to loose coupling (`ICapacityQuery`), `QuotationService` needs **zero edits**! Implemented on branch `feature/cr02-large-team-120`, peer-reviewed, regression-tested, merged, and recorded in `AuditLog` / Release Notes.

#### C. CaterPro Merge Conflict Scenario (Why Blind Resolution Breaks `NFR-05`)
Suppose during Days 18–23, **Dev-1** (`feature/checklist-auto-trigger`) and **Dev-2** (`feature/strict-capacity-lock`) both edit `BookingService.confirmBooking()`:
- **Dev-1** adds `ChecklistService.createChecklistForBooking()` after `confirmBooking()`.
- **Dev-2** wraps `CapacityService.validateRulesAndAllocate()` inside an ACID database transaction lock (`NFR-05`) and removes an old unsafe pre-check.
When Dev-2 merges after Dev-1, Git flags a conflict in `confirmBooking()`:
- If Dev-2 lazily clicks *"Accept Current Changes"*, **event checklist auto-generation (`FR-08`) disappears**!
- If Dev-2 blindly clicks *"Accept Incoming Changes"*, **the ACID double-booking lock (`NFR-05`) vanishes—allowing Large Kitchen Team double-bookings again!**
- Applying Day 24 §9's 5-step resolution: Dev-1 and Dev-2 combine *both* cleanly (acquire ACID lock + confirm booking first, *then* generate checklist inside/after commit), remove conflict markers, run `TC-NFR05-01` (100-thread race) + `TC-FR08-01`, and commit cleanly.

---

## 8. Comparisons, Advantages & Limitations

### 8.1 Version Control vs. Change Management (Day 24 §11, p. 4)
| Aspect | Change Management / SCM Process | Git (Version-Control Tool) |
|---|---|---|
| **Primary Role** | Defines how changes are requested, evaluated, approved, tracked, and released | Records source-file diffs, commits, branches, merges, and tags |
| **Scope of Artefacts** | Requirements, UML, budgets, contracts, test plans, code, infrastructure, docs | Primarily text/code files inside repositories |
| **Governance** | Enforces impact analysis, CCB/Owner approval, and traceability audits | Implements technical branching, PR hooks, and history logs |
| **Key Takeaway** | **Process & Governance** | **Enabling Tool (Not the whole SCM process!)** |

### 8.2 Benefits & Limitations
- **Advantages:** Parallel isolated development (`feature/` branches), full audit trail of *who/when/why*, safe rollback of regressions, elimination of `final_v2_REAL` file chaos (`ISS-04` pattern).
- **Limitations (Day 24 §4 & §13):** Git does **not** replace backups (a deleted remote without backups loses data), does **not** replace testing (broken code commits cleanly!), and should **never** store passwords, API keys, private certificates, or customer PII.

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake 1: Saying *"We use Git, so we already have full Configuration Management."***
   - *Correction:* Git tracks code commits; SCM additionally governs requirements baselines, CR impact analysis across schedule/budget/security, formal approvals (`DEC-02`), configuration status accounting, and release audits (Day 24 §11, p. 4).
2. **Mistake 2: Treating `git add` as saving permanently to history, or `git commit` as pushing to the remote server.**
   - *Correction:* `git add` only copies changes into the **Staging Area**; `git commit` saves to your **Local Repository**; `git push` transfers commits to the **Remote Repository** (Day 24 §5, p. 2).
3. **Mistake 3: Thinking a Merge Conflict means Git crashed or lost your code.**
   - *Correction:* A merge conflict simply means two commits edited the same lines differently, and Git safely asks a human to choose the right combined business rule (`Day 24 §9, p. 3`).
4. **Mistake 4: Committing database passwords, `.env` secrets, or compiled `node_modules` / PDF temp outputs.**
   - *Correction:* Use a proper `.gitignore` and inject credentials via environment/secret managers (`Day 24 §8, §13, pp. 3–4`).

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Why Modularity Reduces Git Merge Conflicts:** Earlier in Module III ([Chapter 15](15_software_design_modularity_cohesion_coupling.md)), we designed `Quotation`, `BookingCapacity`, `Payment`, and `Checklist` as loosely coupled modules (`ICapacityQuery`). In Module V, that architectural decision pays an immediate Git dividend: Developer 1 working on `Quotation (C)` and Developer 2 working on `Booking & Capacity (D)` during Days 6–23 rarely touch the same files, cutting merge conflicts dramatically!
2. **Every Unversioned Spreadsheet Is an SCM Failure Waiting to Happen:** Notice CaterPro's Issue `ISS-04` (*3 conflicting unversioned price spreadsheets*): that wasn't just a catering quirk—it is the classic `PriceList_final_new_v2.xlsx` anti-pattern from Day 24 §4! Moving prices into `PriceSchedule` with `effectiveFrom` dates, `AuditLog`, and `OWNER`-only RBAC brings formal configuration control directly to catering master data.
3. **Traceable Commits Power Fast Root-Cause Audits:** Formatting commits as `[FR-05] Add ACID lock on (teamId, eventDate)` links Git history directly back to SRS requirements and Test Cases—making Configuration Audits effortless.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Limitation**)*

### Q1. "Wait—if a team already uses GitHub and branches, why do we still need formal Change Management or a Change Workflow?"
1. **Define:** **Git** is a version-control tool storing file snapshots, branches, and merges; **Change Management (SCM)** is the engineering governance process evaluating *whether* a proposed change should be made and ensuring all linked artefacts update consistently.
2. **Explain How:** Git happily commits changes that blow up a 32-day schedule, violate security policies, or leave the SRS, UML diagrams, and Test Plan outdated. The 8-step change workflow forces impact analysis across schedule, cost, requirements, security, and tests *before* coding starts.
3. **Apply to CaterPro:** When the Owner raised the `+25`-day Online Customer Portal (`ISS-03`), Git could easily create a `feature/portal` branch—yet Change Control stopped us, evaluated the `+78%` schedule blow-up (`R-05`), and formally deferred it to Release 2 via `DEC-02`, keeping `01_SRS_CaterPro.md` and `03_Project_Plan_and_Schedule.md` aligned at 32 working days.
4. **Justify / Limitation:** Lightweight teams should calibrate approval rigor to risk (`Day 24 p. 2`)—requiring formal approval for baseline/scope shifts (`DEC-02`) while letting developers iterate freely on internal feature branches within approved specs.

### Q2. "Explain Git's four areas and trace what happens step by step if a developer resolves a merge conflict in `CapacityService` blindly."
1. **Define:** Git's **four areas** are the **Working Tree** (edited files on disk), **Staging Area/Index** (changes queued for commit), **Local Repository** (local commit graph), and **Remote Repository** (shared team server); a **merge conflict** occurs when Git cannot auto-combine overlapping branch edits.
2. **Explain How:** Edits start in the Working Tree, move via `git add` to Staging, record via `git commit` into Local Repo, and sync via `git push/pull` with Remote. During `git merge`, conflicting lines are bracketed with `<<<<<<<`, `=======`, and `>>>>>>>` markers.
3. **Apply to CaterPro:** If Dev-1 edits `CapacityService` to adjust Standard Team guest limits (`149`) while Dev-2 adds ACID transaction locking (`NFR-05`) on adjacent lines, merging flags a conflict. Blindly hitting *"Keep Mine"* deletes the concurrency lock—re-opening CaterPro to Large Kitchen Team double-bookings! Instead, Day 24 §9 requires reading both edits, combining them, running `TC-BVA-G04/G05` and `TC-NFR05-01`, staging, and committing.
4. **Justify / Limitation:** Automated CI test gates (`protected main branch`) add an extra safety layer—ensuring even if a developer resolves a conflict poorly, failing `NFR-05` tests block merging into `main`.

### Q3. "How would you trace a defect reported in CaterPro Release `v1.0.0` back to the exact change request, requirement, code edit, and test evidence?"
1. **Define:** **Configuration Traceability** (combining Configuration Status Accounting, Git tags/commits, and RTM links) connects a deployed release back through its historical baselines and verification evidence.
2. **Explain How:** Annotated tags (`git tag -a v1.0.0`) point to an immutable release commit SHA; commit messages reference Requirement/CR IDs; PRs link code diffs to automated test logs and updated RTM rows.
3. **Apply to CaterPro:** If a production defect surfaces in `v1.0.0-caterpro`, `git show v1.0.0` identifies the exact deployed commit; `git log` traces the offending `CapacityService` or `QuotationService` commit message back to `FR-04` / `FR-05`, which connects via `REQUIREMENTS_TRACEABILITY.md` to `02_class_diagram_caterpro.puml` and test cases `TC-BVA-G05` / `TC-NFR05-01` for rapid root-cause inspection and regression patching.
4. **Justify / Limitation:** Traceability breaks down immediately if developers squash unrelated changes into giant commits titled `"misc fixes"` or tag releases manually before running `G` tests (`Day 24 §13, pp. 4–5`).

---

## 12. Chapter Summary & Quick Revision Notes

- **6 SCM Concepts:** Configuration Item (CI), Version, Baseline, Change Request (CR), Status Accounting, Configuration Audit.
- **8-Step Change Workflow (Day 24 §3):** Record CR → Impact Analysis (8 areas!) → Approve/Reject/Defer → Update work items/CIs → Branch & Implement → Review & Test → Merge & Release → Record version, release notes & evidence.
- **Git's 4 Areas:** `Working Tree` → (`git add`) → `Staging Area` → (`git commit`) → `Local Repo` ↔ (`git push`/`pull`) ↔ `Remote Repo`.
- **Merge Conflicts:** Not data loss! Resolve in 5 steps: Read both → Discuss → Edit & remove markers → Test & `git diff` → Stage & commit. **Never resolve blindly.**
- **Golden Rule:** **Git ≠ Complete SCM/Change Management.** Git is the tool; SCM is the governance process across *all* project artefacts.

---

## 13. Practice Questions with Full Solutions

### Question 1 (Git Commands & Areas Mapping)
A developer modifies `PriceSchedule.js` and `README.md`, accidentally stages `.env` containing database passwords via `git add .`, notices it before committing, and wants to commit *only* `PriceSchedule.js` onto a new feature branch `feature/price-dates`. Explain what areas the files occupy and what mistakes must be fixed.

**Solution:**
1. Right now, `.env`, `PriceSchedule.js`, and `README.md` are all in the **Staging Area** (nothing is committed to the Local Repo yet!).
2. **Never commit `.env` secrets (`Day 24 §13, p. 4`)!** Unstage `.env` (`git reset HEAD .env` or `git restore --staged .env` `[Supplementary SE Standard]`) and add `.env` to `.gitignore`.
3. Also unstage `README.md` if it is unrelated (*small, focused commits*, Day 24 §8).
4. Create and switch to the isolated branch (`git switch -c feature/price-dates`), verify with `git status` and `git diff --staged`, then run `git commit -m "FR-01: Validate effectiveFrom/effectiveTo dates on PriceSchedule"`.

### Question 2 (8-Step Change Impact Analysis on CaterPro)
Suppose after `CATERPRO-SRS-v1.0` is baselined, the Catering Owner requests adding **SMS/WhatsApp automated balance reminders (`FR-11` enhancement)** to Release 1, estimated at `4 extra days` inside Activity `E (Payment tracking)`. Perform Step 2 (Impact Analysis) and Step 3 (Recommendation) using Day 24 §3.

**Solution:**
- **Step 2 (Impact Analysis across Day 24 dimensions):**
  - *Requirements & Design:* Updates `FR-07`/`FR-11`, `01_use_case_caterpro`, `PaymentService` interface (`NotificationGateway`), and `AuditLog`.
  - *Schedule (`CPM` Impact!):* `Payment tracking (E)` sits directly on **Critical Path 2 (`CP-2`, `TF = 0`)**! Adding `4 days` to `E` (`6d → 10d`) shifts `EF_E` from `23` to **`27`**, pushing `Testing (G)` (`27→33`) and `System Live (H)` from **Day 32 to Day 36** (`+4 working days` slip)!
  - *Cost, Security & Testing:* Requires third-party WhatsApp/SMS API fees, API key management (`.gitignore` / secrets), retry tests, and phone-number PII handling.
- **Step 3 (Recommendation):** **Defer to Release 2** alongside the Customer Portal (just like `DEC-02`)—or keep purely as internal dashboard alerts (`FR-10`/`FR-11` zero external API dependency) so Release 1 launches on Day 32!

---

## 14. Source Traceability Log

| Concept / Data Point | Source Type | Exact Reference (File, Section, Page) |
|---|---|---|
| SCM definition & 6 SCM concepts (CI, Version, Baseline, CR, Status Accounting, Audit) | `[College-Sourced]` | `Day_24_Configuration_Management_Git_Version_Control_and_Change_Management_Student_Book.pdf`, §1–2, p. 1 |
| 8-step Controlled Change Workflow & proportionate rigor | `[College-Sourced]` | `Day_24_..._Student_Book.pdf`, §3, pp. 1–2 *(reinforced by `Day_14` §9, pp. 4–5)* |
| Version control comparison, Git's 4 areas, 15 commands, typical workflow, 5 branching practices | `[College-Sourced]` | `Day_24_..._Student_Book.pdf`, §4–8, pp. 2–3 |
| 5-step merge conflict resolution, safety warning, annotated tags, Change Management vs. Git, 7 common mistakes | `[College-Sourced]` | `Day_24_..._Student_Book.pdf`, §9–13, pp. 3–5 |
| Commit DAG, 3-way merge intuition, Semantic Versioning (`MAJOR.MINOR.PATCH`), formal CCB term | `[Supplementary SE Standard]` | Standard Git & IEEE SCM engineering concepts extending Day 24 |
| CaterPro CIs, baselines (`M0–M4`), `DEC-02` portal CR, `ISS-03`/`ISS-04`, `NFR-05` protection | `[Project Deliverable / Decision]` | `01_SRS_CaterPro.md` §5.2; `DECISION_LOG.md` (`DEC-02`); `06_Risk_Register_and_Closure_Note.md` §5 |
