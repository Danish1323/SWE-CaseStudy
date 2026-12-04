# Chapter 16: Software Architecture, Architectural Styles, Quality Attributes, and ADRs

**Chapter:** 16 of 32  
**Syllabus Module & Topic:** Module III — Software Design (Topic 3.4: *Architectural Design*)  
**Primary College Source PDF:** `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` (pp. 1–7)  
**Supporting References:** Bass, Clements & Kazman *Software Architecture in Practice* (Quality Attribute Scenarios); Nygard Architecture Decision Records `[Supplementary SE Standard]`  
**Related CaterPro Deliverables:** [02_UML_and_Design_Package.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/02_UML_and_Design_Package.md) (§1, §8) | [Layered Architecture Diagram](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/07_architecture_layered_caterpro.svg) | [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) (`DEC-06`, `DEC-02`) | [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md) (`ASM-07`) | [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (§2.4, §3.3)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Define **Software Architecture**, contrast it cleanly with **Detailed Design**, and identify its **four core building blocks** (*Components, Connectors, Interfaces, Constraints*).
2. Explain and compare **five common architectural styles**: **Layered**, **Client–Server**, **Model–View–Controller (MVC)**, **Repository**, and **Pipe-and-Filter**.
3. Select and combine architectural styles systematically based on project constraints, team size, and **seven core Quality Attributes** expressed as measurable scenarios.
4. Explain why **architecture decisions are trade-offs**—especially why small-to-medium systems benefit from a clean **Modular Layered Client–Server Monolith** instead of premature microservices.
5. Document architectural choices professionally using a 5-field **Architecture Decision Record (ADR)** and avoid the **seven classic architectural mistakes**.
6. Defend CaterPro's **`DEC-06` Layered Client–Server Architecture**—including server-side database locking, failure recovery, and the Release 2 Customer Portal extension seam—in an external viva.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **Software Requirements & Measurable NFRs** ([Chapter 10](10_functional_and_non_functional_requirements.md) & [Chapter 13](13_software_requirements_specification_srs.md)): Architecture exists primarily to satisfy system constraints and non-functional quality attributes (`NFR-01`–`NFR-06`).
- **Design Concepts, Cohesion & Coupling** ([Chapter 15](15_software_design_modularity_cohesion_coupling.md)): High-Level Design (HLD), Separation of Concerns, Information Hiding, and Modularity govern how components inside an architecture interact cleanly.

---

## 3. Level 1: Absolute Beginner Explanation & Real-World Analogy

Imagine constructing a **three-storey hotel and banquet hall** (`Day 16` §1, p. 1):
- **Software Architecture** is the **master structural blueprint** drawn *before* buying tiles or hanging chandeliers. It answers big, expensive-to-reverse questions: *Where do load-bearing concrete pillars stand? How do kitchen freight lifts avoid guest lobbies? Where do water mains and electrical breaker rooms sit? Can a 4th floor be added next year without tearing down the ground floor?*
- **Detailed Design** is choosing **inside each room**: *Which exact tile pattern goes in Kitchen 2? What bolt size attaches the oven hood? What exact latch locks Door 204?*

Notice two crucial truths:
1. Even the prettiest wallpaper and tile pattern (**Detailed Design / UI polish**) cannot rescue a building whose plumbing runs through the electrical transformer room (**bad Architecture**).
2. Conversely, drawing the master floor plan (**Architecture**) does *not* finish the rooms—you still need detailed class, method, and database logic (**Detailed Design**) inside the structural walls (`Day 16` p. 1).

> **Important (`Day 16` p. 1):** *Architecture does not replace detailed design. It provides the structure within which detailed design and coding take place.*

---

## 4. Level 2: Technical Definitions & Core Problem Solved

### 4.1 Formal Definitions (`Day 16` §1–2, §5, §11, pp. 1–2, 4, 6–7)

- **Software Architecture:** The high-level structural blueprint of a software system, specifying its major subsystems/components, the responsibilities assigned to each, how they communicate, and the guiding constraints and rules (`Day 16` §1, §11).
- **Component:** A major modular unit of the system performing a well-defined runtime or logical responsibility (e.g., Web UI, Authentication Filter, Quotation Service, Relational Database).
- **Connector:** The communication mechanism linking components together (e.g., HTTPS REST request, in-process method call, SQL database connection, message queue).
- **Interface:** The explicit set of operations, endpoints, or message contracts a component exposes to external callers (`Day 16` §2.3).
- **Architectural Constraint:** An externally imposed policy, security, hosting, schedule, or legacy rule that limits valid architectural options (e.g., *"Must finish in 32 working days"* or *"Enforce server-side locking"*).
- **Quality Attribute:** A non-functional system property—such as maintainability, performance, scalability, security, availability, testability, or usability—that architecture shapes directly.
- **Trade-off:** An engineering decision that improves certain quality attributes or costs while intentionally sacrificing or complicating others (`Day 16` p. 4, p. 7).
- **Architecture Decision Record (ADR):** A concise structured log capturing **Context, Decision, Reasons, Consequences, and Alternatives Considered** so future engineers know *why* a structural choice was made (`Day 16` §7, p. 5).

### 4.2 Architecture vs. Detailed Design (`Day 16` §1, p. 1)

| Aspect | Software Architecture | Detailed Design |
|---|---|---|
| **Primary Focus** | Major subsystems, module boundaries, communication protocols, deployment tiers, trust boundaries. | Specific classes, method signatures, algorithms, validation rules, SQL columns/indexes. |
| **Typical Question (`Day 16` p. 1)** | *"Should Quotation and Capacity be isolated behind interfaces? Should browser talk to an API server?"* | *"How should `validateRulesAndAllocate()` compute `149` vs. `150` guests and acquire row locks?"* |
| **Main Audience** | Architects, tech leads, developers, DevOps/operations, project sponsors. | Developers and QA engineers building and testing individual classes. |
| **Typical Artefacts** | System context diagram, layered/component diagram, deployment view, **ADRs**. | Class diagram (`02_class_diagram`), sequence contracts (`03`/`04_sequence`), pseudocode, test conditions. |

### 4.3 The 4 Questions Every Architecture Description Must Answer (`Day 16` §2, p. 2)
1. **What are the parts?** *(Components)*
2. **What does each part own?** *(Responsibilities & data ownership)*
3. **How do the parts communicate?** *(Connectors & Interfaces)*
4. **What rules must the design satisfy?** *(Constraints & Quality Attributes)*

---

## 5. Level 3: Deep Conceptual Mechanics, Reasoning & Principles

### 5.1 Five Common Architectural Styles (`Day 16` §3.1–3.5, pp. 2–3)

#### 1. Layered Architecture (`§3.1, p. 2`)
Organizes the system into a horizontal stack where each layer offers services strictly to the layer immediately above it:
$$\text{User / Browser} \rightarrow \text{Presentation Layer} \rightarrow \text{Application / Business Logic Layer} \rightarrow \text{Data Access Layer} \rightarrow \text{Database}$$
- **Strengths:** Clear separation of concerns, easy developer onboarding, highly testable business rules independent of UI screens.
- **Limitations:** Excessive thin pass-through layers add boilerplate overhead; careless developers can accidentally let Presentation leak SQL queries directly (bypassing rules).

#### 2. Client–Server Architecture (`§3.2, p. 3`)
Splits responsibilities between **Clients** (browsers, desktop/mobile UIs requesting actions) and a **Central Trusted Server** (validating authentication, enforcing business rules, coordinating concurrent transactions, persisting data).
- **Strengths:** Centralized business rules and single source of truth; multiple staff terminals stay synchronized in real time (`Sales` + `Kitchen` + `Owner`).
- **Limitations:** Network drops or overloaded servers affect all clients; **crucial security rule (`Day 16` p. 3):** *Security and locking must ALWAYS be enforced on the trusted server, NEVER solely in browser JavaScript!*

#### 3. Model–View–Controller (`MVC` — `§3.3, p. 3`)
Separates user-facing interaction cleanly into three collaborating roles:
- **Model:** Domain data and core business rules (`EventBooking`, `Quotation`, `CapacityService`).
- **View:** Formatted output displayed to the user (HTML screen, PDF export).
- **Controller:** Accepts user HTTP/form inputs, invokes the Model, and returns the appropriate View/JSON response (`BookingController`).
- **Important Synergy (`Day 16` §12 Q2, p. 7):** *MVC and Layered Architecture are NOT mutually exclusive!* In modern web backends, Presentation + Controllers sit in the top tiers while Domain Services + Repositories form the Model/Data layers underneath.
- **Caution (`Day 16` p. 3):** MVC does *not* automatically guarantee clean design—if developers cram 500 lines of SQL and capacity math into "fat Controllers," separation of concerns collapses!

#### 4. Repository Architecture (`§3.4, p. 3`)
Multiple independent functional modules (`Event Catalogue`, `Booking`, `Reporting`, `Checklists`) read and write a **shared central data repository** through well-defined data interfaces.
- **Strengths:** Consistent single-source data (stops scattered Excel spreadsheets!) and straightforward cross-module operational reporting.
- **Risks:** The central database can become a **performance bottleneck** or **single point of failure**, and allowing every module direct raw table access creates **tight schema coupling**.

#### 5. Pipe-and-Filter Architecture (`§3.5, p. 3`)
Data flows sequentially through independent transformation stages (**filters**) linked by **pipes**:
$$\text{Read CSV} \rightarrow \text{Validate Columns} \rightarrow \text{Check Duplicate IDs} \rightarrow \text{Normalize Dates} \rightarrow \text{Write DB}$$
- **Strengths:** Each filter stage is completely independent and easy to test/reuse in batch ETL pipelines (e.g., bulk importing CaterPro's initial menu price CSV during Activity `B`!).
- **Limitations:** Awkward for interactive multi-user web applications where users click screens, check live availability, and resolve branching dialogues.

### 5.2 Choosing Styles & Managing Trade-offs (`Day 16` §4, pp. 3–4)

| Need / Constraint (`Day 16` pp. 3–4) | Recommended Architectural Direction | Engineering Caution |
|---|---|---|
| Simple-to-medium business app with clear roles | **Layered** | Avoid unnecessary pass-through layers. |
| Multiple office users / browsers sharing live state | **Client–Server** | Enforce RBAC & concurrency locks on the **server**, not UI. |
| Interactive web UI framework | **MVC + Layered Domain Services** | Keep Controllers thin; put domain logic inside cohesive services. |
| Shared organizational records & reporting | **Repository** (guarded behind DAOs/services) | Prevent raw cross-module table joins; index hot queries. |
| Batch imports / sequential data cleanup | **Pipe-and-Filter** | Use for background ETL jobs, not live booking screens. |

> **Golden Architectural Law (`Day 16` p. 4):** *Architecture decisions are trade-offs. Every choice that improves one quality attribute makes another harder.* For example, splitting a small 32-day catering app into 6 independently deployed microservices might improve independent horizontal scaling—a property a single company running 600 events/year doesn't even need—while severely hurting **deployment simplicity, debugging speed, network latency, and distributed transactional locking (`NFR-05`)**!

### 5.3 Seven Quality Attributes & Measurable Scenarios (`Day 16` §5, p. 4)

An architecture is evaluated against **seven core Quality Attributes**, written as **concrete measurable scenarios** (never vague wishes):

| Quality Attribute | Core Question (`Day 16` p. 4) | Architectural Lever Used to Achieve It |
|---|---|---|
| **1. Maintainability** | How easily can rules or pricing logic be changed? | Modular separation of concerns + narrow interfaces (`ICapacityQuery`, `IPriceLookup`). |
| **2. Performance** | How fast does the system respond under expected load? | In-process service calls (no inter-service network hops), DB indexes on `(teamId, eventDate)`. |
| **3. Scalability** | How well does it handle peak workload spikes? | Stateless API controllers allowing server upgrade / connection pooling (`20` concurrent staff, `3,000+` rows). |
| **4. Security** | How well does it protect pricing, PII, and privileged edits? | Centralized server-side `RBAC Auth & Audit Filter` over `HTTPS (TLS 1.2+)`. |
| **5. Availability** | How reliably is it operational during work hours? | Clean single-monolith deployment, health probes (`/health`), scheduled non-peak maintenance, backups. |
| **6. Testability** | How easily can logic be tested without running everything? | Dependency inversion via `ICapacityQuery`/`IPriceLookup` lets unit tests stub dependencies cleanly. |
| **7. Usability** | How smoothly can staff complete tasks without confusion? | Role-tailored Presentation views with clear inline validation messages (`NFR-03`). |

### 5.4 Architecture Decision Records (ADRs) & 7 Mistakes to Avoid (`Day 16` §7–8, p. 5)

**5-Field ADR Structure (`Day 16` p. 5):**
1. **Context** (problem & constraints) $\rightarrow$ 2. **Decision** (chosen option) $\rightarrow$ 3. **Reasons** (why it fits) $\rightarrow$ 4. **Consequences** (obligations & trade-offs accepted) $\rightarrow$ 5. **Alternatives Considered** (rejected options & why).

**Seven Common Mistakes (`Day 16` §8, p. 5):**
1. Choosing fashionable buzzword tech before understanding requirements.
2. Drawing meaningless "boxes and arrows" without naming responsibilities or connectors.
3. Dumping business rules inside UI components or thin Controllers.
4. Trusting client-side browser validation/buttons for security or capacity locking!
5. Building microservices for a small system without genuine scaling/team independence need.
6. Ignoring deployment, automated backups, monitoring, failure recovery, and PII protection.
7. Treating the architecture diagram as carved in stone even when major scope shifts arrive.

---

## 6. Level 3 (Cont.): Quantitative Quality Attribute Budgets & Worked Analysis

*(Methodology Classification Note: Selecting architectural styles and writing ADRs are **qualitative trade-off decisions**. However, validating whether an architecture satisfies **Performance, Availability, and Concurrency Quality Attributes** requires **quantitative budgeting** `[Day 16 §5 + Supplementary SE Standard]`.)*

### 6.1 End-to-End Request Latency & Availability Budget Formulas

1. **Client–Server End-to-End Latency Budget (`Performance`):**
   $$T_{\text{total (p95)}} = T_{\text{network RTT}} + T_{\text{auth/controller}} + T_{\text{domain logic}} + T_{\text{DB query/lock}} \le T_{\text{SLA (p95)}}$$
2. **Failure-Surface / Hop Comparison (`Monolith vs. Microservices`):**
   In a **Modular Layered Client–Server Monolith**, cross-module calls (`QuotationService → ICapacityQuery`) occur **in-memory** ($T_{\text{hop}} \approx < 0.1\text{ ms}$, zero network serialization failure). In a **5-Microservice Architecture**, each cross-module call incurs an extra HTTP/JSON network round-trip + retry risk, increasing latency variance and requiring distributed saga/compensation logic when Booking + Payment + Checklist run together!

### 6.2 Step-by-Step Worked Example — Budgeting CaterPro's `NFR-04` (`p95 ≤ 2.0s`) Under `DEC-06`

Suppose CaterPro runs a `confirmBooking` or `createQuotation` call under `NFR-04`'s peak load (**`20` concurrent internal staff sessions**, **`≥ 3,000` historical bookings**):
1. **Step 1 — Target Budget (`NFR-04`):** $T_{\text{SLA (p95)}} = \mathbf{2,000\text{ ms}}$ (`2.0 seconds`).
2. **Step 2 — Component Latency Allocation inside `DEC-06` Layered Monolith:**
   - Browser $\leftrightarrow$ Office Server HTTPS RTT: $\approx 40\text{ ms}$
   - `RBAC Auth & Audit Filter` + Controller parsing: $\approx 15\text{ ms}$
   - `QuotationService` calling `IPriceLookup` + `ICapacityQuery` (**in-memory calls**): $\approx 10\text{ ms}$
   - Indexed PostgreSQL/MySQL query & row lock on `(teamId, eventDate)` + `AuditLog` insert: $\approx 60\text{ ms}$
   - Total internal execution estimate (excluding heavy PDF generation):
     $$T_{\text{estimated}} = 40 + 15 + 10 + 60 = \mathbf{125\text{ ms}} \ll 2,000\text{ ms}$$
   *(Note: These component millisecond figures are engineering latency-budget estimates illustrating why a single-DB layered monolith comfortably leaves a **>15× latency safety margin** under 20 staff users, whereas unnecessary multi-hop microservices or unindexed table scans would waste budget.)*

---

## 7. Level 4: Practical Examples (General, CEMS & CaterPro)

### 7.1 General Non-CaterPro Example — Hybrid Architecture in a Video Streaming & Billing Platform
Modern large systems often combine architectural styles thoughtfully (`Day 16` §4):
- **Client–Server + Layered API:** Mobile/TV clients talk over HTTPS to API services handling user profiles and subscriptions.
- **Pipe-and-Filter:** Newly uploaded studio video masters pass through an asynchronous transcoding pipeline (`Raw Upload → Format Validation → Audio Normalize → 4K/1080p/720p Encode → Watermark → CDN Publish`).
- **Why Hybrid?** Interactive billing needs transactional Client–Server consistency, whereas video transcoding is a classic sequential data-transformation pipeline!

### 7.2 CEMS College Note Example (`Day 16` §3, §6–7, pp. 2–5)
`Day 16` (§6, pp. 4–5) illustrates a concrete **Layered Client–Server Architecture** for CEMS:
```text
Student / Organizer browser or mobile interface
↓ HTTPS requests
Backend API / Controller layer
↓
Application services: Authentication • Event management • Registration • Attendance
↓
Data access interfaces
↓
Database: Users • Events • Registrations • Attendance
■ Notification adapter → Email/SMS provider
```
**Key Architectural Insights Taught in CEMS (`Day 16` p. 5):**
1. **Modular Monolith First:** *"In a small college project, these can be modules in one deployable application; they do not need to be separate microservices."* (`Day 16` p. 5 ADR table explicitly chooses *"Start with a layered monolithic application"* over separate microservices due to small team, moderate traffic, and simpler debugging!)
2. **Failure-Case Design (`Day 16` p. 5):**
   - If the event is full $\rightarrow$ return clear rejection and **do not** insert an invalid registration.
   - If the email/SMS provider fails *after* the registration DB commit succeeds $\rightarrow$ **do not roll back a valid registration or create duplicate registrations on retry**; retry notification cleanly via the Notification adapter!

### 7.3 Direct CaterPro Case Study 130 Application (`DEC-06`)

![CaterPro Layered Client-Server Architecture](../01_project_deliverables/diagrams/07_architecture_layered_caterpro.svg)

*Figure 1: CaterPro Release 1 Modular Layered Client–Server Architecture (`07_architecture_layered_caterpro.puml`).*

#### A. Four-Tier Layered Breakdown & Responsibility Ownership (`02_UML_and_Design_Package.md` §1)
1. **Tier 1 — Presentation Layer (Client Browser UI):**
   - Contains three role-specific screens: `Owner / Admin Console`, `Sales Quotation & Booking UI`, and `Kitchen Schedule & Checklist UI`.
   - Performs friendly client-side input hygiene (e.g., instant warning if `guestCount = 15`), **never** trusted as the final guard for RBAC (`NFR-06`) or double-booking locks (`NFR-05`).
2. **Tier 2 — Application & API Gateway Layer (Trusted Server Boundary):**
   - Every HTTPS JSON command first passes through `RBAC Auth & Audit Filter` (`StaffUser` permission verification + immutable `AuditLog` capture) before reaching `API Controllers / Routes`.
   - Houses the **Release 2 Extension Seam (`DEC-02`)**: future `Online Customer Portal UI` (`+25` dev days) connects as a new client route into this API Gateway without rewriting domain modules!
3. **Tier 3 — Domain Services Layer (5 Cohesive Modules + Loose Interfaces):**
   - `MasterData Module` exposes `IPriceLookup` (`FR-01`).
   - `Quotation Module` builds quotes, consumes `IPriceLookup` (active rates) and `ICapacityQuery` (read-only advisory checks), locks `unitPriceSnapshot` on `ISSUED`, and delegates PDF generation (`FR-02`, `FR-03`).
   - `Booking & Capacity Module` exposes `ICapacityQuery`, enforces `20–149` Standard (2 teams) / `150–1,000` Large (1 team) & `3–365d` bounds, and runs transactional locks (`FR-04`–`FR-06`).
   - `Payment Module` enforces `≥ 25%` advance deposits (`FR-07`).
   - `Checklist Module` auto-creates preparation checklists upon confirmation (`FR-08`).
4. **Tier 4 — Persistence & Infrastructure Layer:**
   - **Single ACID Relational Database** (PostgreSQL / MySQL class) enforcing row-level / serializable locks and unique partial constraints on `(teamId, eventDate)` where `allocationStatus IN ('HELD', 'LOCKED')`, guaranteeing `0` Large Team double-bookings (`NFR-05`).
   - **PDF Generator & Alert Dispatcher** adapters isolate formatting and notifications from core domain transactions (matching `Day 16` p. 5 failure isolation!).

#### B. CaterPro Architecture Decision Record (`DEC-06` in `Day 16` §7 Format)
| ADR Field (`Day 16` p. 5) | CaterPro Record (`DEC-06`) |
|---|---|
| **Context** | Catering company handles ~600 events/year across Owner, Sales Staff, and Kitchen Lead; suffers `₹9,72,000/yr` Word stale-price losses and 2 Large Team diary double-bookings; fixed **32-working-day** Release 1 schedule with **2 developers** (`ASM-09`). |
| **Decision** | Adopt a **Modular Layered Client–Server Web Application (Modular Monolith)** backed by a single ACID relational database. |
| **Reasons** | Supports real-time multi-user concurrent access across office/kitchen terminals (`ASM-07`); enforces transactional row locks on `(teamId, eventDate)` cleanly inside one DB (`NFR-05`); avoids distributed microservices latency/ops complexity (`Day 16` p. 5); finishes reliably in 32 days. |
| **Consequences** | Developers must strictly respect module boundaries (`IPriceLookup`, `ICapacityQuery`) in code reviews so modules remain loosely coupled; future Release 2 Customer Portal (`+25` days) connects via API Gateway with zero domain rewrite. |
| **Alternatives Considered** | *(1) Standalone Desktop App:* Fails multi-user real-time concurrency (`Sales` + `Kitchen` sync) and central price control. *(2) Microservices (5 separate services):* Severe over-engineering for 600 events/yr and 2 devs; turns atomic Confirm+Payment+Checklist into fragile distributed transactions. |

#### C. Mapping CaterPro NFRs (`NFR-01`–`NFR-06`) to Day 16 Quality Attribute Scenarios
| Day 16 Quality Attribute | CaterPro SRS ID | Concrete Measurable Scenario Achieved by `DEC-06` Architecture |
|---|---|---|
| **Price Accuracy / Integrity** | `NFR-01` | `100%` of new quotes pull from `MasterData` via `IPriceLookup`; Owner price edits propagate to draft quotes in `≤ 5 seconds`. |
| **Availability** | `NFR-02` | `≥ 99.5%` uptime (`≤ 2.1 hrs` unscheduled downtime/month) during `08:00–22:00 IST`, aided by simple single-app deployment & backups. |
| **Usability** | `NFR-03` | `≥ 90%` staff finish Quote $\rightarrow$ Capacity Check $\rightarrow$ Confirm in `≤ 3 min` with `≤ 1` recoverable error via role-specific Presentation screens. |
| **Performance** | `NFR-04` | `p95 ≤ 2.0s` under `20` concurrent staff sessions over `3,000+` rows using in-memory module calls and indexed SQL tables. |
| **Reliability / Concurrency** | `NFR-05` | `0` Large Team double-bookings under `100` simultaneous confirmation requests via server-side ACID database locks. |
| **Security & Audit** | `NFR-06` | `100%` unauthorized API mutations rejected (`HTTP 403`) at server `RBAC Auth Filter` + `100%` transactional `AuditLog`. |
| **Maintainability & Testability** | *(Structural)* | `Quotation` unit tests run with mocked `ICapacityQuery` and `IPriceLookup` without launching DB or UI (`Day 16` p. 4). |

---

## 8. Level 4 (Cont.): Comparisons, Advantages & Limitations

### 8.1 Comparing Architectural Styles Side-by-Side
| Style | Best Problem Fit | Biggest Strength | Primary Risk / Weakness |
|---|---|---|---|
| **Layered** | Standard business/enterprise web apps (`CaterPro`) | Clean separation of concerns; isolated testing | Extra boilerplate if trivial pass-throughs multiply |
| **Client–Server** | Multi-user shared data & centralized security | Single source of truth; trusted server validation | Server outage or network loss blocks clients |
| **MVC** | Interactive UI web frameworks | Clean separation of display (`View`) from request routing (`Controller`) | Fat controllers if business logic leaks into Controller |
| **Repository** | Reporting-heavy, shared-record workflows | Strong data consistency; simple cross-domain queries | Central DB becomes contention bottleneck / tight coupling |
| **Pipe-and-Filter** | Batch CSV imports, compilers, media ETL pipelines | Independent, composable, testable stages | Poor fit for stateful interactive user forms |

### 8.2 Modular Monolith (`DEC-06`) vs. Microservices — Advantages & Limitations
- **Advantages of `DEC-06` Modular Layered Client–Server:** Simple single deployment and backup; **ACID multi-module transactions** (`Booking + CapacityLock + Payment + Checklist + AuditLog` commit or roll back together cleanly!); zero inter-service network serialization latency; matches a 2-developer, 32-day schedule (`ASM-09`).
- **Limitations:** Requires code discipline so developers don't bypass interfaces (`ICapacityQuery`); if CaterPro grew from 600 events/year into a 50,000-vendor nationwide marketplace years later, heavy public customer traffic (`Release 2+`) might eventually merit splitting read-heavy public browsing from internal operations—which modular boundaries make feasible later!

---

## 9. Common Misconceptions & Examination Mistakes

1. **Misconception: "Microservices are always better and more professional than a layered monolith."**
   - *Reality (`Day 16` p. 5 & Q9 p. 6):* Choosing microservices for a small 32-day, 2-developer catering system creates catastrophic deployment, monitoring, network-failure, and distributed-transaction overhead with zero business justification!
2. **Misconception: "Validation in browser JavaScript (like disabling a button when a team looks busy) prevents double-booking."**
   - *Reality (`Day 16` p. 3 & p. 5; `Day 28` p. 2):* Never trust the browser for security or concurrency! Two salespeople can load the page 5 seconds apart while the button looks enabled, and both click Submit simultaneously. Only **server-side ACID transactions** stop race conditions (`NFR-05`).
3. **Misconception: "MVC and Layered Architecture are two competing, mutually exclusive styles."**
   - *Reality (`Day 16` p. 7 Q2):* They complement each other—MVC governs UI/request-handling at the top, while Layered services and Data Access organize the backend underneath.
4. **Misconception: "An architecture diagram is just a picture of database tables or technology logos (`React`, `AWS`)."**
   - *Reality (`Day 16` p. 5):* An architecture must show **components, owned responsibilities, labelled connectors/interfaces, constraints, failure behavior, and trade-offs** (`ADRs`).

---

## 10. Level 5: Engineering-Level Insights & Judgement

1. **Trust Boundaries Are Architectural Decisions, Not Coding Details:**
   Draw an explicit security line between Tier 1 (*Untrusted Client Browser*) and Tier 2 (*Trusted Server Gateway*). Every business rule (`FR-02` non-editable base rates, `FR-05` capacity lock, `FR-07` `≥25%` advance, `FR-09` RBAC permissions) is re-verified inside Tier 2/3 **even if Tier 1 already ran client-side UX hints**. That single rule also protects CaterPro cleanly when **Release 2's external Customer Portal** connects to the exact same API Gateway!
2. **Transaction Boundaries vs. External Side Effects (`Day 16` p. 5):**
   Notice why `InfraPDF` (*PDF Generator & Alert Dispatcher*) sits alongside Persistence rather than wrapping external email/WhatsApp calls inside the database booking lock! If SMTP/WhatsApp takes 8 seconds or times out, holding a database row lock while waiting for external mail would stall other sales staff (`NFR-04`). Commit the DB transaction (`Booking + CapacityLock + Checklist + AuditLog`) fast, then generate PDFs / queue alerts safely without holding DB locks—and retry notifications idempotently if delivery fails (`Day 16` p. 5).
3. **Architecture Supports Evolution Through Seams (`DEC-02`):**
   Great architects design *for today's real constraints* (`32 days`, internal staff) while leaving a clean **extension seam** (`API Gateway` + narrow domain services) so tomorrow's Release 2 Customer Portal (`+25` days) plugs in cleanly without rewriting core business rules.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Trade-off**)*

### Q1. Why did you choose a Layered Client–Server Modular Monolith (`DEC-06`) for CaterPro instead of a Desktop App or Microservices?
1. **Define:** *Layered Client–Server Architecture* separates Presentation clients from a centralized trusted Server organizing Application/Gateway, Domain Business Services, and Data Access layers (`Day 16` §3.1–3.2).
2. **Explain How:** Clients submit requests over HTTPS to a centralized server that validates RBAC, applies cohesive domain rules, and executes ACID transactions against one shared relational database.
3. **Apply to CaterPro:** Under `DEC-06`, three browser interfaces (`Owner`, `Sales`, `Kitchen Lead`) call `API Controllers` gated by `RBAC Auth & Audit Filter`, routing to 5 in-process modules (`MasterData`, `Quotation`, `BookingCapacity`, `Payment`, `Checklist`) backed by PostgreSQL/MySQL row locks on `(teamId, eventDate)`.
4. **Justify / Limitation:** Compared to a *Standalone Desktop App*, Client–Server keeps Sales, Owner, and Kitchen synchronized in real time to prevent double-bookings. Compared to *5 Microservices*, it avoids premature distributed-systems complexity, meets the 32-day schedule with 2 developers (`ASM-09`), and allows single-transaction atomicity (`Confirm + Lock + Checklist + AuditLog`). *Trade-off:* All modules deploy together as one unit, requiring strict interface discipline (`ICapacityQuery`) in code reviews so modules don't degrade into tight coupling.

### Q2. Can Layered Architecture and MVC be used together, and how do they relate to Separation of Concerns?
1. **Define:** *Layered Architecture* organizes software vertically by technical abstraction (Presentation, Domain, Data Access, DB), whereas *MVC* separates user interaction horizontally into Model (data/domain rules), View (display), and Controller (request handling) (`Day 16` §3.1, §3.3).
2. **Explain How:** In web applications, the *View* and *Controller* operate at the Presentation/API Gateway tiers, while the *Model* delegates to the Application Domain Services and Data Access layers underneath (`Day 16` §12 Q2).
3. **Apply to CaterPro:** In `07_architecture_layered_caterpro`, Tier 1 browser screens and PDF templates act as **Views**, Tier 2 `API Controllers / Routes` act as **Controllers** (keeping them thin!), and Tier 3 (`QuotationService`, `CapacityService`, `EventBooking`) plus Tier 4 repositories implement the **Model**.
4. **Justify / Limitation:** Combining them keeps HTTP routing out of domain rules while keeping SQL locks out of UI screens. *Common Trap:* If developers write business validation inside Controllers ("fat controllers"), MVC degenerates and violates Separation of Concerns (`Day 16` §8).

### Q3. What happens in your architecture if the PDF Generator or Notification Dispatcher fails right after a booking is confirmed?
1. **Define:** *Architectural failure handling* defines explicitly how partial failures between internal transactional stores and external adapters behave without corrupting system invariants (`Day 16` §6, p. 5).
2. **Explain How:** Keep core ACID state transitions inside a local database transaction, and isolate non-transactional I/O (emails, SMS, heavy PDF exports) in decoupled adapters triggered after commit with safe retry semantics.
3. **Apply to CaterPro:** When `BookingService.confirmBooking()` verifies `≥25%` advance and locks `CapacityAllocation` (`LOCKED`), the database commits `EventBooking = Confirmed`, `EventChecklist`, and `AuditLog` together atomically (`04_sequence_confirm_booking`). If `InfraPDF / Alert Dispatcher` momentarily fails afterward, the booking stays validly **Confirmed** (preserving the Large Team lock!), and the alert/PDF can be retried safely without duplicating the booking or charging double deposits.
4. **Justify / Limitation:** Decoupling external adapters avoids holding database locks during slow I/O (`NFR-04` latency safety) and prevents inconsistent state. *Limitation:* Sales Staff should see an inline status warning if an automated alert failed so they know to resend manually if needed.

### Q4. Suppose the Catering Owner decides in Release 2 to add the Online Customer Portal (+25 dev days). How does your Release 1 architecture accommodate it without a rewrite?
1. **Define:** An *extensible architecture* isolates core business rules behind stable server interfaces (`API Gateway` + Domain Services) so new client channels can be added cleanly (`Day 16` §2, §6).
2. **Explain How:** Because all pricing, guest bounds, and locking rules reside inside Tier 3 server modules rather than Tier 1 UI screens, a new external web portal simply acts as another Presentation client consuming secured API endpoints.
3. **Apply to CaterPro:** As depicted in `07_architecture_layered_caterpro`, the deferred `Online Customer Portal UI` (`DEC-02`) connects via dashed arrow into `RBAC Auth & Audit Filter` / `API Controllers` in Release 2. It reuses `MasterData` (`IPriceLookup`), `QuotationService`, and `ICapacityQuery` directly—meaning the `20–149` / `150–1,000` guest rules and `0` double-booking locks stay in **one single place**.
4. **Justify / Limitation:** Prevents rewriting domain logic or duplicating pricing rules across two apps (`DRY`). *Limitation / Trade-off:* Release 2 *will* still require adding public customer authentication (`CUSTOMER` role), rate limiting, CSRF/anti-bot controls, and PII data separation at the API Gateway (`04_Business_Case` §5.3).

---

## 12. Chapter Summary & Quick Revision Notes

- **Architecture vs. Detailed Design:** Architecture = high-level structure, boundaries, connectors, constraints, ADRs; Detailed Design = classes, methods, algorithms, SQL schemas.
- **4 Building Blocks (`Day 16` §2):** **Components**, **Connectors**, **Interfaces**, **Constraints** — answering *What parts? What ownership? How communicate? What rules?*
- **5 Architectural Styles (`Day 16` §3):**
  1. **Layered** (Presentation → App/Business → Data Access → DB)
  2. **Client–Server** (Untrusted clients $\leftrightarrow$ Trusted server enforcing security & locks)
  3. **MVC** (Model, View, Controller — pairs naturally with Layered!)
  4. **Repository** (Shared central store — guard against tight schema coupling & bottlenecks)
  5. **Pipe-and-Filter** (Sequential transformation pipeline — ideal for batch CSV imports)
- **7 Quality Attributes (`Day 16` §5):** Maintainability, Performance, Scalability, Security, Availability, Testability, Usability — always specify as **measurable scenarios** (`NFR-01`–`NFR-06`).
- **ADR 5 Fields (`Day 16` §7):** **Context, Decision, Reasons, Consequences, Alternatives Considered**.
- **CaterPro `DEC-06`:** **Modular Layered Client–Server Web App** + single ACID relational DB (`(teamId, eventDate)` locks) + 5 cohesive domain modules + Release 2 Portal API Gateway seam.

---

## 13. Practice Questions with Full Solutions

### Question 1 (Select & Justify Architectural Styles — `Day 16` §3–4)
Identify the **most appropriate architectural style(s)** for each scenario and explain one caution:
1. A nightly utility reads raw Excel catering vendor invoices, strips currency symbols, validates GST tax rates, checks duplicate invoice numbers, and writes cleaned rows to PostgreSQL.
2. A 3-role internal clinic management web app (Doctor, Nurse, Billing Clerk) sharing patient appointments and billing records concurrently over an office network.

**Solution:**
1. **Pipe-and-Filter Architecture:** Data flows sequentially through independent transformation filters (`Read Excel → Strip Symbols → Validate GST → Deduplicate → DB Load`). *Caution:* Ensure each filter has explicit error logging so malformed rows don't silently vanish mid-pipe.
2. **Layered Client–Server Architecture (with thin MVC Controllers):** Centralizes appointment locking and HIPAA/privacy RBAC on a trusted server backed by an ACID Repository DB, while separating UI Views from Clinical/Billing Domain Services. *Caution:* Never enforce clinic privacy or double-appointment checks solely in browser UI code; enforce them inside server transactions.

---

### Question 2 (Write a Measurable Quality Scenario & ADR — `Day 16` §5, §7)
Convert the vague stakeholder statement *"The hospital lab report portal must be fast, reliable, and secure"* into **three measurable Quality Attribute Scenarios**, and draft a mini **5-field ADR** explaining why the clinic chose a **Modular Monolith** over **Microservices** for a 4-week project.

**Solution:**
1. **Measurable Quality Scenarios:**
   - *Performance:* `95%` (`p95`) of lab PDF report lookups shall return in `≤ 1.5 seconds` under `40` concurrent doctor/nurse sessions across `50,000` archived reports.
   - *Availability (Reliability):* The portal shall sustain `≥ 99.5%` uptime during clinical hours (`07:00–21:00`) per 30-day month (`≤ 2.1 hrs` unscheduled outage), and failed print requests shall never corrupt signed lab results.
   - *Security:* `100%` of patient lab mutations shall require authenticated `LAB_TECH` or `DOCTOR` RBAC roles on the server (`403` on unauthorized access) and log immutable audit trails.
2. **Mini 5-Field ADR:**
   - *Context:* Clinic needs lab reporting live in 4 weeks with 2 developers and strict ACID record accuracy.
   - *Decision:* Build a Modular Layered Client–Server Monolith backed by one ACID relational database.
   - *Reasons:* Meets 4-week timeline, avoids distributed network/retry bugs, keeps operational deployment and backups simple.
   - *Consequences:* Enforce clean module interfaces (`ILabQuery`) via code review so billing/lab modules stay loosely coupled for future growth.
   - *Alternatives Considered:* 4 separate microservices (rejected due to 4-week overhead and distributed ops complexity).

---

### Question 3 (Spot Architectural Anti-Patterns — `Day 16` §8)
A student submits an architecture diagram for CEMS showing: (a) browser React code querying the SQL database directly via embedded DB credentials, (b) `RegistrationController` validating capacity *only* inside an `onClick` JavaScript check, and (c) 7 separate Docker microservices for a 200-student college fest. Identify the **three architectural mistakes** from Day 16 §8 (`p. 5`) and prescribe fixes.

**Solution:**
1. **Bypassing Server Layers & Trusting the Client (`Day 16` p. 3, p. 5):** Browser code holding direct DB credentials exposes the entire database publicly! *Fix:* Enforce Client–Server boundary—browsers talk strictly via HTTPS to a server API/Gateway layer with server-side RBAC.
2. **Putting Business Logic / Concurrency in UI Code (`Day 16` p. 5):** JavaScript `onClick` checks cannot prevent two students from clicking simultaneously for the last auditorium seat. *Fix:* Enforce atomic capacity check and lock inside the server's `RegistrationService` + ACID DB transaction.
3. **Premature Microservices for a Small System (`Day 16` p. 5):** 7 microservices for a 200-student fest add massive deployment, network, and debugging overhead for zero real benefit. *Fix:* Consolidate into one **Modular Layered Monolith** (`Authentication`, `Event Management`, `Registration`, `Attendance` packages inside one server).

---

## 14. Source Traceability Log

| Concept / Fact in Chapter 16 | Exact Source Artefact | Section / Page | Classification Tag |
|---|---|---|---|
| Architecture definition, building analogy, Architecture vs. Detailed Design table | `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` | §1, p. 1 | `[College-Sourced]` |
| 4 Building Blocks (Components, Connectors, Interfaces, Constraints) & 4 questions | `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` | §2, pp. 1–2 | `[College-Sourced]` |
| 5 Architectural Styles (Layered, Client–Server, MVC, Repository, Pipe-and-Filter) | `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` | §3, pp. 2–3 | `[College-Sourced]` |
| Choosing a Style, Trade-offs, 7 Quality Attributes & measurable scenario examples | `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` | §4–5, pp. 3–4 | `[College-Sourced]` |
| CEMS High-Level Architecture, failure isolation, 5-field ADR schema, 7 Common Mistakes | `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` | §6–8, pp. 4–5 | `[College-Sourced]` |
| MVC + Layered compatibility & modular monolith vs. microservices criteria | `Day_16_Software_Architecture_and_Architectural_Design_Student_Book.pdf` | §10, §12, pp. 6–7 | `[College-Sourced]` |
| End-to-End Request Latency Budget & Bass/Clements/Kazman Quality Scenarios, Nygard ADRs | Standard Software Architecture Literature | — | `[Supplementary SE Standard]` |
| CaterPro `DEC-06` 4-tier Layered Client–Server design, `07_architecture_layered_caterpro`, `ASM-07`, `NFR-01`–`NFR-06` | `02_UML_and_Design_Package.md` (§1), `07_architecture_layered_caterpro.puml`, `DECISION_LOG.md`, `01_SRS_CaterPro.md` | Verified baseline | `[CaterPro Project-Specific]` |
