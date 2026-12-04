# Comprehensive Software Engineering & Project Management Syllabus Viva Bank

**Document ID:** `CATERPRO-SYLVIVA-v1.0`  
**Scope:** All 5 Official Syllabus Modules (`Modules I–V`) + Supplementary Lecture Topics (`BDD`, `Jira`, `Quality Audit`)  
**Format:** 40 Structured Viva Questions (Basic → Intermediate → Engineering Judgement) with Model Answers & Examiner Follow-Ups

---

## Module I — Introduction to Software Engineering & Process Models

1. **Q: Why is software said to be "developed, not manufactured," and does software "wear out"?**  
   *Model Answer:* Software engineering costs sit in design, coding, and testing rather than factory replication (`Day 8 §5.1`). Software doesn't suffer physical friction, *but* it degrades operationally when environments, dependencies, security certificates, or hasty bug fixes inject technical debt (`Day 8 §5.2`).  
   *Follow-Up:* How does CaterPro control change cost? Via loose `ICapacityQuery` coupling (`Ch 15`).

2. **Q: Distinguish Iterative vs. Incremental development.**  
   *Model Answer:* *Incremental* delivers usable subsets in staged chunks (e.g., Internal CaterPro Rel 1 → Customer Portal Rel 2). *Iterative* refines and improves an existing capability across repeated feedback cycles (`Day 7 §5`). Agile combines both.

3. **Q: When is Waterfall still justified over Agile?**  
   *Model Answer:* When requirements are stable, regulatory/contractual phase-gate approvals are required upfront, and rework risks are low (`Day 3 §9`). When uncertainty is high, Prototype (`Day 6`), Spiral (`Day 5`), or Agile (`Day 7`) outperforms rigid Waterfall.

4. **Q: What distinguishes Throwaway vs. Evolutionary Prototyping?**  
   *Model Answer:* *Throwaway* builds quick mockups strictly to clarify requirements/UI and discards the code before production engineering; *Evolutionary* iteratively hardens the prototype into the final system (`Day 6 §6`). Warning: shipping rushed throwaway prototype code causes technical debt!

5. **Q: Name the 4 quadrants of Boehm's Spiral Model.**  
   *Model Answer:* (1) Determine objectives & alternatives, (2) Identify & resolve risks (often via prototyping), (3) Develop & verify next product level, (4) Plan next cycle (`Day 5 §4`).

6. **Q: Explain Separation of Concerns vs. Modularity vs. Information Hiding.**  
   *Model Answer:* *Separation of Concerns* splits distinct responsibilities (UI vs. business rules vs. DB). *Modularity* packages cohesive functions into bounded units. *Information Hiding* conceals internal data structures behind stable interfaces (`Day 8`, `Day 15`).

---

## Module II — Requirements Engineering

7. **Q: Contrast Requirements Verification vs. Validation.**  
   *Model Answer:* Verification asks *"Did we write the requirements clearly, uniquely, and consistently?"* Validation asks *"Do these requirements describe the right system for stakeholders?"* (`Day 14 §2`).

8. **Q: Why are interviews AND existing document analysis stronger together than interviews alone?**  
   *Model Answer:* Stakeholders forget edge rules or use different words in interviews, whereas inspecting real Word quotes, office diaries, and spreadsheets uncovers exact fields, stale rates, and hidden workarounds (`Day 11 §8, §11`).

9. **Q: What makes a Non-Functional Requirement unacceptable in an engineering SRS?**  
   *Model Answer:* Subjective adjectives like *"fast, easy, secure, always available"* without workload, metric, threshold, and verification method (`Day 10 §5`, `SWE PS 2.png`).

10. **Q: Walk through the 5 Feasibility dimensions.**  
    *Model Answer:* Technical, Economic, Operational, Schedule, and Legal/Policy (`Day 14 §6`). In CaterPro, Customer Portal fails Schedule feasibility (`+25d` breaks `32d` baseline) and Operational feasibility (staff demand internal stability first).

11. **Q: What are the 4 MoSCoW categories, and how does "Won't Have This Time" differ from "Rejected"?**  
    *Model Answer:* Must / Should / Could / Won't Have This Time (`Day 12 §7`). *Won't Have This Time* explicitly defers an agreed feature out of the current release (e.g., Portal → Release 2) rather than permanently deleting it.

12. **Q: What is a Requirements Baseline and Change Control Flow?**  
    *Model Answer:* An approved SRS version (`v1.0`) forming a controlled reference (`Day 13 §11–12`). Changes don't freeze forever; they pass through: Raise CR → Clarify → Impact Analysis (scope, design, tests, CPM schedule) → Decide → Update Version & RTM → Communicate (`Day 14 §9`).

---

## Module III — Software Design & UML

13. **Q: List the 7 levels of Cohesion from worst to best.**  
    *Model Answer:* Coincidental → Logical → Temporal → Procedural → Communicational → Sequential → **Functional** (best — every part serves one clear task, like `CapacityService`, `Day 15 §10`).

14. **Q: List the 7 levels of Coupling from worst to best.**  
    *Model Answer:* Content (worst — mutating internals) → Common (shared globals) → External → Control (flag switching) → Stamp (passing whole object when one field suffices) → **Data** (explicit minimal params) → **Message** (`Day 15 §11`).

15. **Q: Why can Layered Architecture still become tightly coupled if misused?**  
    *Model Answer:* If Presentation UI calls Database tables directly or controllers accumulate business rules (`Day 16 §3.1, §8`), layering collapses.

16. **Q: In Use-Case diagrams, contrast `<<include>>` vs. `<<extend>>`.**  
    *Model Answer:* `<<include>>` is mandatory reused behavior (Confirm Booking *must* include Capacity Lock); `<<extend>>` is conditional optional behavior (Owner Discount Override extends Quotation only `[if override requested]`, `Day 17 §4`).

17. **Q: Contrast Aggregation vs. Composition with concrete examples.**  
    *Model Answer:* Aggregation (`o--`) allows parts to survive parent deletion (`MenuPackage o-- MenuItem`); Composition (`*--`) ties part lifecycle strictly to parent (`Quotation *-- QuotationLineItem`, `Day 17 §2.5`).

18. **Q: When should you draw a Sequence Diagram vs. an Activity Diagram vs. a State-Machine Diagram?**  
    *Model Answer:* Sequence = time-ordered message calls across specific objects; Activity = step-by-step workflow decisions & parallel swimlanes; State Machine = valid states & guarded transitions of ONE entity (`Day 17 §6–8`).

---

## Module IV — Software Testing & Quality Assurance

19. **Q: Explain the Error → Defect → Failure causal chain.**  
    *Model Answer:* Human **Error** (misreading `>=150`) introduces a **Defect** in code, which causes an observable **Failure** (double-booking Large Team) when executed (`Day 18 §2`).

20. **Q: Why can't passing all unit tests prove zero defects?**  
    *Model Answer:* Exhaustive testing of all input combinations and timing interleavings is impossible, and unit tests using mocks can miss integration/DB concurrency failures (`Day 18 §1, §4`).

21. **Q: Why combine Equivalence Partitioning with Boundary Value Analysis?**  
    *Model Answer:* EP picks one representative per class (catching missing rule branches), while BVA hammers boundary edges (`min-1, min, min+1` — e.g., `149, 150, 151`) where `<` vs `<=` coding slips concentrate (`Day 19 §2–3`).

22. **Q: When is a Decision Table superior to simple BVA?**  
    *Model Answer:* Whenever multiple interacting conditions combine (`Guest Tier × Date Lead × Team Free × Advance ≥ 25%`) to select distinct actions (`Day 19 §4`).

23. **Q: Contrast Statement Coverage vs. Branch Coverage.**  
    *Model Answer:* Statement coverage checks every line ran at least once; Branch coverage checks both `true` and `false` outcomes of every `if/else` ran (`Day 19 §6`). `100%` branch coverage implies `100%` statement coverage, not vice versa.

24. **Q: Contrast QA, QC, and Testing.**  
    *Model Answer:* QA = process prevention (standards, templates, audits); QC = product inspection (SRS checklists, code reviews); Testing = executing/exercising software to uncover defects (`Day 20 §2`).

25. **Q: Define Defect Density and DRE mathematically.**  
    *Model Answer:* $\text{Defect Density} = \text{Defects} \div \text{KLOC}$ (`Day 20 §6`); $\text{DRE} = \frac{E}{E+D} \times 100\%$ (`[Supplementary]`). Explain why raw defect counts should never rank individual programmers (`Day 20 §5.3`).

26. **Q: Distinguish the 4 types of Software Maintenance.**  
    *Model Answer:* Corrective (fix defects), Adaptive (new OS/SSO/tax rules), Perfective (new features/speed), Preventive (refactor tech debt before failure, `Day 20 §7`).

---

## Module V & Supplementary Topics — Project Management, Agile, BDD & Viva

27. **Q: What is the WBS "100% Rule"?**  
    *Model Answer:* A WBS must include 100% of approved scope—PM, testing, training, deployment, documentation—not just coding (`Day 21 §6`).

28. **Q: Why does Forward Pass use `MAX` at merge nodes while Backward Pass uses `MIN` at burst nodes?**  
    *Model Answer:* A downstream task cannot start until *every* prerequisite finishes (`MAX`); an upstream task cannot finish later than its *tightest* downstream deadline (`MIN`, `Day 22 §4–5`).

29. **Q: Compare CPM vs. PERT.**  
    *Model Answer:* CPM uses single deterministic durations to manage float & critical paths; PERT uses three-point estimates ($O, M, P$) to model uncertainty via $T_E = (O+4M+P)/6$ and variance $\sigma^2 = ((P-O)/6)^2$ (`Day 22 §7–8`).

30. **Q: Compare Crashing vs. Fast-Tracking.**  
    *Model Answer:* Crashing adds resources/cost to critical-path tasks (only reduces duration if ALL parallel critical paths shrink); Fast-tracking overlaps sequential tasks, raising rework risk (`Day 22 §9`).

31. **Q: Distinguish Size, Effort, Duration, and Cost in COCOMO.**  
    *Model Answer:* Size = KLOC; Effort = person-months ($a \cdot \text{KLOC}^b$); Duration = calendar months ($c \cdot E^d$); Cost = Effort × monthly rate + non-labour costs. Doubling staff rarely halves duration due to communication & dependencies (`Day 23 §2`).

32. **Q: How does a Risk differ from an Issue, and what are the 4 Risk Responses?**  
    *Model Answer:* Risk = uncertain future event (`Cause → Event → Effect`); Issue = current/past actual problem (`Day 23 §8`, `Day 29 §6`). Responses: **Avoid, Mitigate, Transfer/Share, Accept**.

33. **Q: Trace a file across the 4 Git areas and explain how to resolve a merge conflict safely.**  
    *Model Answer:* Working Tree → `git add` → Staging Index → `git commit` → Local Repo → `git push` → Remote (`Day 24 §5–6`). Merge conflict: inspect both changes, merge intended logic, strip markers, run tests before committing—never blindly accept one branch (`Day 24 §9`).

34. **Q: Name Scrum's 3 Accountabilities, 5 Events, and 3 Artefacts + Commitments.**  
    *Model Answer:* Accountabilities: PO, Scrum Master, Developers. Events: Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective. Artefacts → Commitments: Product Backlog → Product Goal; Sprint Backlog → Sprint Goal; Increment → Definition of Done (`Day 25 §4–6`).

35. **Q: Distinguish Sprint Review vs. Sprint Retrospective.**  
    *Model Answer:* Review inspects the **product Increment** with stakeholders to adapt the Backlog; Retrospective inspects **team process & quality** to improve how the team works (`Day 25 §5`).

36. **Q: Distinguish Jira Epic, Story, Task, and Bug, and why does Jira "Done" not prove quality?**  
    *Model Answer:* Epic = broad capability; Story = user-value requirement + AC; Task = technical work; Bug = defect (`Day 26 §4–5`). Moving a card to "Done" means nothing unless the **DoD** (reviews, tests, integration) is verified (`Day 26 §7`).

37. **Q: Contrast BDD vs. TDD vs. Traditional Testing, and explain Three Amigos.**  
    *Model Answer:* BDD aligns business/dev/QA early using `Given–When–Then` examples; TDD drives internal code unit-by-unit (`Red-Green-Refactor`); Traditional tests verify built behavior (`Day 27 §2`). Three Amigos unites Product + Dev + QA before coding to uncover edge rules (`Day 27 §11`).

38. **Q: Distinguish Severity vs. Priority during Defect Triage.**  
    *Model Answer:* *Severity* = technical/business impact of failure; *Priority* = urgency to fix (`Day 29 §5`). A typo on the homepage is Low Severity / High Priority before launch; an edge crash in an unused admin page may be High Severity / Low Priority.

39. **Q: Distinguish Project Review, Quality Audit, Final Demo, and Retrospective.**  
    *Model Answer:* Project Review checks progress/results vs. plan; Quality Audit checks process/standards conformance with objective evidence; Final Demo shows representative user journeys; Retrospective improves team collaboration (`Day 29 §2`).

40. **Q: What is the Day 30 4-Part Viva Answer Pattern, and how should you handle a question you don't know?**  
    *Model Answer:* Pattern: **1. Define → 2. Explain How → 3. Apply to Project → 4. Justify / Limitation** (`Day 30 §4`). If unsure, never fabricate: state what is known, isolate the uncertainty, and explain how you would verify it (`Day 30 §5`).
