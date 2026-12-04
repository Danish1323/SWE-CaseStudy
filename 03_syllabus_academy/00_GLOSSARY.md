# Consolidated Software Engineering & Project Management Glossary

**Sources:** Aggregated from College Notes Glossaries (`Day_1`–`Day_30`) + CaterPro Domain Terms (`SRS`, `Design`, `QA`, `PM`). *(Terms marked `[Supplementary SE Standard]` clarify syllabus/case-study concepts not defined identically by acronym in the college books.)*

---

| Term | Module | Concise, Exam-Ready Definition |
|---|---|---|
| **Abstraction** | III (`Day 8, 15`) | Focusing on essential behaviour at the current level while hiding unnecessary implementation detail. |
| **Acceptance Criteria** | II/IV/V (`Day 9, 25, 27`) | Observable, testable conditions an item or system must satisfy to be accepted by stakeholders. |
| **Acceptance Testing (UAT)** | IV (`Day 18`) | Testing conducted with customers/users against agreed criteria to validate fitness for business use. |
| **Activity Diagram** | III (`Day 17`) | Behavioral UML diagram showing workflow actions, guarded decisions, and parallel fork/join paths. |
| **Aggregation** | III (`Day 17`) | Weak UML whole–part association (`o--`) where parts can exist independently of the whole (`MenuPackage` → `MenuItem`). |
| **Agile Model** | I/V (`Day 7, 25`) | Iterative, incremental approach emphasizing customer collaboration, frequent usable increments, and adapting to change. |
| **Architecture Decision Record (ADR)** | III (`Day 16`) | Short document capturing architectural Context, Decision, Reasons, Consequences, and Alternatives. |
| **Association** | III (`Day 17`) | Structural UML link showing objects communicate or relate with specified multiplicities. |
| **Assumption** | II (`Day 12, 13`) | A belief treated as true for planning until confirmed; must be logged separately from verified facts (`ASM-01`–`ASM-09`). |
| **Availability** | II/IV (`Day 10, 20`) | Percentage of scheduled operational time a service remains usable, excluding defined maintenance windows. |
| **Backward Pass** | V (`Day 22`) | Right-to-left CPM pass computing Latest Finish ($LF$) and Latest Start ($LS$) for every activity. |
| **Baseline** | II/V (`Day 14, 24`) | Approved reference version of an artefact (e.g., SRS v1.0) serving as the controlled basis for future changes. |
| **Behaviour-Driven Development (BDD)** | IV/V (`Day 27`) | Collaborative practice defining expected externally visible behavior through concrete `Given–When–Then` examples. |
| **Black-Box Testing** | IV (`Day 19`) | Testing based on specifications and inputs/outputs without inspecting internal source code structure. |
| **Boundary Value Analysis (BVA)** | IV (`Day 19`) | Test design method targeting values at, just below, and just above numeric/date partition edges (`min-1, min, min+1`). |
| **Branch Coverage** | IV (`Day 19`) | White-box metric checking whether both `true` and `false` outcomes of every decision point executed. |
| **Change Control** | II/V (`Day 14, 24`) | Formal workflow to raise, impact-analyse, approve/defer/reject, implement, and verify baseline modifications. |
| **Class Diagram** | III (`Day 17`) | Static UML structural diagram depicting classes, attributes, operations, visibilities, and relationships. |
| **COCOMO** | V (`Day 23`) | Constructive Cost Model; parametric equation estimating effort ($a \cdot \text{KLOC}^b$) and development time ($c \cdot E^d$). |
| **Cohesion** | III (`Day 15`) | Degree to which elements *inside* a single module belong together; **Functional Cohesion** (highest) is optimal. |
| **Composition** | III (`Day 17`) | Strong UML whole–part relationship (`*--`) where part lifecycle depends strictly on the whole (`Quotation` → `LineItem`). |
| **Configuration Item (CI)** | V (`Day 24`) | Any project artefact (SRS, source module, UML file, test suite) placed under formal version and change control. |
| **Constraint** | II/V (`Day 12, 16, 21`) | Mandatory boundary limiting design or scope choices (e.g., 32-day fixed timeline, ACID locking). |
| **Contingency Plan** | V (`Day 23`) | Pre-planned fallback response executed *if* an identified risk actually triggers (`RMMM` Management). |
| **Coupling** | III (`Day 15`) | Degree of dependency *between* distinct modules; **Data / Message Coupling** (lowest) is optimal. |
| **Crashing** | V (`Day 22`) | Compressing project schedule by adding resources/cost to critical-path tasks. |
| **Critical Path** | V (`Day 22`) | Longest dependency-constrained path through a project network; activities on it have zero Total Float. |
| **Cyclomatic Complexity** | IV (`Day 20`) | Metric estimating the number of linearly independent paths through control flow. |
| **Decision-Table Testing** | IV (`Day 19`) | Black-box technique mapping combinations of business conditions to exact expected actions (`DT-R1`–`DT-R8`). |
| **Defect / Bug** | IV (`Day 18`) | A flaw in a requirement, design, or code product caused by a human error; triggers a Failure when executed. |
| **Defect Density** | IV (`Day 20`) | Ratio of defects found to defined software size ($\text{Defects} \div \text{KLOC}$). |
| **Defect Removal Efficiency (DRE)** | IV `[Supplementary SE Standard]` | Percentage of total defects caught prior to release: $\frac{E}{E+D} \times 100\%$. |
| **Definition of Done (DoD)** | V (`Day 25, 28`) | Shared quality checklist an Increment must pass to be considered usable and complete. |
| **Deployment Diagram** | III (`Day 17`) | Structural UML diagram showing runtime hardware/execution nodes, artefacts, and network protocols. |
| **Encapsulation** | III (`Day 17`) | Bundling object data and behavior while restricting direct external mutation of internal state. |
| **Equivalence Partitioning (EP)** | IV (`Day 19`) | Dividing input ranges into classes expected to behave identically and testing one representative per class. |
| **Fast-Tracking** | V (`Day 22`) | Overlapping sequential activities to save calendar time, accepting higher rework risk. |
| **Feasibility Study** | II (`Day 9, 14`) | Evaluating whether a proposed solution is viable across Technical, Economic, Operational, Schedule, and Legal/Policy dimensions. |
| **Float (Total / Free Slack)** | V (`Day 22`) | Total Float ($LS - ES$) is how long a task can slip without delaying project end; Free Float without delaying next task's $ES$. |
| **Forward Pass** | V (`Day 22`) | Left-to-right CPM calculation finding Earliest Start ($ES$) and Earliest Finish ($EF$) for every activity. |
| **Functional Requirement (FR)** | II (`Day 10`) | A concrete behavior, service, or rule the software system must execute (`FR-01`–`FR-11`). |
| **Gantt Chart** | V (`Day 21`) | Horizontal bar timeline showing task durations, start/finish dates, dependencies, and zero-duration milestones. |
| **Gherkin** | IV/V (`Day 27`) | Structured plain-English syntax (`Feature`, `Scenario`, `Given`, `When`, `Then`) for BDD specifications. |
| **IEEE 830** | II `[Supplementary SE Standard]` | Classic standard structure for Software Requirements Specifications (`Intro`, `Overall Description`, `Specific Requirements`). |
| **Incremental Model** | I (`Day 4`) | Delivering working software capabilities in staged functional releases (e.g., Internal Rel 1 before Portal Rel 2). |
| **Information Hiding** | III (`Day 15`) | Keeping internal data representations/logic private behind stable interfaces so changes stay localized. |
| **Integration Testing** | IV (`Day 18`) | Testing interactions, contracts, and data flow across connected modules/services. |
| **Issue** | V (`Day 23, 29`) | A real problem that has *already occurred* (tracked separately from uncertain future *Risks*). |
| **Milestone** | V (`Day 21`) | A zero-duration checkpoint marking completion of a major deliverable or phase gate (`M1` Day 13, `M4` Day 32). |
| **Modularity** | I/III (`Day 8, 15`) | Decomposing a system into discrete, well-bounded components with clear interfaces. |
| **MoSCoW Prioritisation** | II (`Day 9, 12`) | Ranking requirements into *Must Have*, *Should Have*, *Could Have*, and *Won't Have This Time*. |
| **Non-Functional Requirement (NFR)** | II (`Day 10`) | Measurable quality attribute or constraint (accuracy, availability, usability, performance, security, reliability). |
| **PERT** | V (`Day 22`) | Program Evaluation & Review Technique using three-point estimates ($O, M, P$) to model uncertain durations. |
| **Power–Interest Matrix** | II (`Day 11`) | 2×2 grid mapping stakeholder influence against interest to tailor communication and engagement. |
| **Prototype Model** | I (`Day 6`) | Rapidly building throwaway or evolutionary mockups to validate unclear requirements/UI early. |
| **Quality Assurance (QA)** | IV (`Day 20`) | Process-oriented preventive activities (standards, checklists, audits) ensuring defects are less likely. |
| **Quality Control (QC)** | IV (`Day 20`) | Product-oriented verification/inspection checking whether deliverables meet quality criteria. |
| **Regression Testing** | IV (`Day 19, 28`) | Re-running tests after code/config changes to ensure existing working functionality did not break. |
| **Requirements Traceability Matrix (RTM)** | II (`Day 9, 13`) | Bidirectional table linking requirements to stakeholder sources, design modules, and test cases. |
| **Risk** | V (`Day 23, 29`) | Uncertain future condition (`Cause → Uncertain Event → Effect`) scored as Probability × Impact. |
| **RMMM** | V `[Supplementary SE Standard]` | Risk Mitigation, Monitoring, and Management — structured action plan for top-ranked project risks. |
| **Scrum** | V (`Day 25`) | Lightweight Agile framework using cross-functional teams, fixed Sprints, 3 Accountabilities, 5 Events, and 3 Artefacts. |
| **Separation of Concerns** | I/III (`Day 8, 15`) | Placing UI, business logic, data access, and security in distinct layers/modules. |
| **Sequence Diagram** | III (`Day 17`) | Behavioral UML diagram tracing time-ordered messages and `alt`/`loop`/`opt` frames across lifelines. |
| **Software Crisis** | I (`Day 1`) | Historical pattern of late, over-budget, buggy, unmaintainable software motivating disciplined SE. |
| **Spiral Model** | I (`Day 5`) | Iterative SDLC model driven explicitly by risk analysis and prototyping in every cycle. |
| **SRS** | II (`Day 13`) | Software Requirements Specification — authoritative agreed baseline describing required behavior and qualities. |
| **State-Machine Diagram** | III (`Day 17`) | Behavioral UML diagram defining legal lifecycle states and guarded transitions for one entity (`EventBooking`). |
| **Unit Testing** | IV (`Day 18`) | Testing individual functions, methods, or classes in isolation with mock dependencies. |
| **Use-Case Diagram** | III (`Day 17`) | UML diagram showing external actors and their functional goals inside a named system boundary. |
| **Verification vs. Validation (V&V)** | II/IV (`Day 14, 18`) | Verification = *"Are we building the product right?"* (conformance to spec); Validation = *"Are we building the right product?"* (fitness for user need). |
| **Waterfall Model** | I (`Day 3`) | Sequential SDLC model flowing phase-by-phase with formal sign-offs when requirements are stable. |
| **White-Box Testing** | IV (`Day 19`) | Testing informed by internal code structure (statement, branch, path coverage). |
| **Work Breakdown Structure (WBS)** | V (`Day 21`) | Deliverable-oriented hierarchical decomposition capturing 100% of approved project work. |
