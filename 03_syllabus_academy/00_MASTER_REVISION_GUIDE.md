# Master Exam & Viva Revision Guide (Modules I–V)

**Purpose:** High-density, last-mile revision cheatsheet tying every syllabus module to its golden exam rules and CaterPro examples.

---

## Module I — Introduction & SDLC Models (`Ch 01–08`)
- **Software Crisis:** Budget/schedule overruns, stale specs, maintainability collapse.
- **Software Characteristics (`Day 8`):** Developed (not manufactured); doesn't wear out mechanically (degrades via change/dependencies); intangible & complex; changeable *at a cost*.
- **Model Selection Rule:**
  - *Waterfall:* Stable, well-understood requirements + formal gates.
  - *Incremental:* Deliver core value early in staged releases (CaterPro Rel 1 internal → Rel 2 Portal).
  - *Spiral:* High-risk projects needing explicit risk cycles (`Objectives → Risk/Prototype → Build → Plan`).
  - *Prototype:* Unclear UI/workflows (throwaway vs. evolutionary).
  - *Agile:* Evolving needs + frequent feedback + iterative increments.
- **8 Principles (`Day 8`):** Abstraction, Modularity, Separation of Concerns, KISS, Reuse/No Duplication, Traceability, Design for Change, Verify Early & Often.

## Module II — Requirements Engineering (`Ch 09–14`)
- **6 RE Stages:** Inception/Feasibility → Elicitation → Analysis & Negotiation → Specification (SRS) → Validation → Requirements Management.
- **FR vs. NFR:** FR = *what* the system does (`FR-01`–`FR-11`); NFR = *measurable* quality/constraint (`NFR-01`–`NFR-06` — NEVER write *"shall be fast"*).
- **6 Elicitation Methods (`Day 11`):** Interviews, Surveys, Observation, Document/Spreadsheet Analysis, Workshops, Prototypes.
- **5 Feasibility Dimensions (`Day 14`):** Technical, Economic, Operational, Schedule, Legal/Policy.
- **MoSCoW (`Day 12`):** Must / Should / Could / Won't Have This Time (`DEC-02` Customer Portal).

## Module III — Software Design & UML (`Ch 15–19`)
- **Cohesion (Internal focus — want HIGH):** Coincidental (worst) → Logical → Temporal → Procedural → Communicational → Sequential → **Functional (best)**.
- **Coupling (Between modules — want LOW):** Content (worst) → Common → External → Control → Stamp → **Data** → **Message (best)**.
- **5 Architecture Styles (`Day 16`):** Layered, Client–Server, MVC, Repository, Pipe-and-Filter.
- **UML Golden Rules (`Day 17`):**
  - *Use Case:* Actors outside boundary; `<<include>>` mandatory, `<<extend>>` conditional.
  - *Class:* `1`, `0..1`, `0..*`, `1..*`; `*--` Composition (owns lifecycle) vs `o--` Aggregation (shared).
  - *Sequence:* Top-to-bottom lifelines; include `alt` failure paths; method names MUST match Class Diagram.
  - *Activity:* Label decision guards (`[yes]`/`[no]`); swimlanes separate roles.
  - *State Machine:* Lifecycle of ONE entity (`Quoted → Provisional → Confirmed → InPreparation → Completed/Cancelled/Expired`).
  - *Deployment:* Physical runtime nodes & protocols.

## Module IV — Testing & SQA (`Ch 20–22`)
- **V&V (`Day 18`):** Verification (*"building it right?"* — static specs/code); Validation (*"building the right product?"* — dynamic user fit).
- **4 Levels:** Unit → Integration → System → Acceptance (UAT).
- **Black-Box Techniques (`Day 21 / Day 19`):** EP (valid/invalid classes), BVA (`min-1, min, min+1` / `max-1, max, max+1` — e.g. `19, 20, 21`, `149, 150, 151`), Decision Tables (`DT-R1`–`DT-R8`), State-Transition Tests.
- **White-Box:** Statement coverage vs. Branch coverage (both `true` and `false`).
- **QA vs. QC:** QA = preventive process; QC = product inspection.
- **4 Maintenance Types (`Day 20`):** Corrective (fix bug), Adaptive (new env), Perfective (improve/enhance), Preventive (refactor/reduce future risk).

## Module V — Project Management & Capstone (`Ch 23–32`)
- **WBS 100% Rule (`Day 21`):** Deliverable-oriented hierarchy capturing 100% of scope (PM, QA, Training, Docs included).
- **CPM (`Day 22`):** Forward (`ES=max EF_pred`), Backward (`LF=min LS_succ`), `TF = LS - ES`. Critical activities have `TF = 0`. CaterPro has **2 tied critical paths (32d)**; `F` has `1d` float.
- **COCOMO (`Day 23`):** Effort $= a(\text{KLOC})^b$; Dev Time $= c \cdot E^d$.
- **Risk vs. Issue (`Day 23, 29`):** Risk = uncertain future (`P×I`); Issue = already happened (separate log!). 4 strategies: Avoid, Mitigate, Transfer, Accept. Top 3 get RMMM.
- **Git 4 Areas (`Day 24`):** Working Tree → Staging (`git add`) → Local Repo (`git commit`) → Remote (`git push`).
- **Scrum (`Day 25`):** 3 Accountabilities (PO, SM, Devs), 5 Events (Sprint, Planning, Daily, Review, Retro), 3 Artefacts+Commitments (`Product Backlog → Product Goal`, `Sprint Backlog → Sprint Goal`, `Increment → DoD`).
- **BDD/Gherkin (`Day 27`):** `Given` (context) → `When` (action) → `Then` (observable outcome); Three Amigos = Business + Dev + QA.
- **Viva Pattern (`Day 30`):** **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Limitation**.
