# Chapter 06 — The Prototype Model

| Field | Details |
|---|---|
| **Chapter Number** | `06` of `32` |
| **Syllabus Module & Topics** | **Module I: Introduction to Software Engineering** — *1.10 Prototype Model* |
| **Primary College Source PDF(s)** | `Day_6_Prototype_Model_Student_Book.pdf` (pp. 1–7) |
| **Related CaterPro Deliverables** | [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (`NFR-03`, `FR-02`, `FR-03`) · [02_UML_and_Design_Package.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/02_UML_and_Design_Package.md) · [06_Risk_Register_and_Closure_Note.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/06_Risk_Register_and_Closure_Note.md) (`R-02`) |

> **Progressive Learning Arc:** Sections **1–3** establish everyday intuition for learning by showing rather than guessing (**Level 1**); Section **4** defines exact prototyping terms including *wireframes*, *mock-ups*, and *throwaway vs. evolutionary* (**Level 2**); Sections **5–6** unpack the 6-step prototyping cycle, task-based user observation, and rework-avoidance economics (**Level 3**); Sections **7–9** apply prototyping to Library Search, CEMS Registration, CaterPro `NFR-03`/`R-02`, and expose common exam traps (**Level 4**); Sections **10–13** master architectural boundary decisions and External Viva defence (**Level 5**).

---

## 1. Learning Objectives *(Level 1 — Starting Line)*

By the end of this chapter, you will be able to:

1. **Define** a **software prototype** and explain why the **Prototype Model** replaces guesswork with tangible, testable learning.
2. **Trace** the **6-step Prototype Development Cycle** and explain why **task-based user evaluation** beats asking *"Do you like this screen?"*
3. **Distinguish** clearly between **Throwaway (Rapid) Prototyping** and **Evolutionary Prototyping**, including their exact benefits, maintenance hazards, and quality controls.
4. **Apply** prototyping to sharpen vague user statements (*"make registration easy"*) into concrete, testable requirements and acceptance criteria (demonstrated on **CEMS**, **Library Search**, and **CaterPro**).
5. **Justify** why **CaterPro** selects **Throwaway UI Prototyping** during early activities to mitigate `R-02` (Staff Resistance) and verify `NFR-03` (`≤ 3 min` quoting) rather than evolving rushed prototype code into production.

---

## 2. Prerequisite Knowledge *(Level 1 — Entry Assumptions)*

- **Chapter 03 (`03_waterfall_model.md`):** Understand why waiting until Phase 4/5 to show screens to users creates expensive late surprises.
- **Chapter 05 (`05_spiral_model.md`):** Know the distinction between a *prototype built to learn* and a *production-ready release* (`Day 5 §7, p. 4`).

---

## 3. Absolute Beginner Explanation & Real-World Analogy *(Level 1 — Intuition First)*

### 3.1 Why Words Alone Mislead Users and Developers
Suppose a catering salesperson or college student tells you: *"The registration or quotation page should be really simple and easy to use."*
Read that sentence ten times—and notice how much it leaves unanswered (`Day 6 §2, p. 2`):
- What exact details must sit on the screen before the user clicks *Submit*?
- Where does the availability warning appear?
- How does the user know for certain that the registration or quote succeeded?
- What happens if no seats or kitchen teams remain?

People are terrible at imagining invisible workflows from abstract paragraphs—yet the instant you hand them a rough sketch or clickable mock-up, they immediately point and say: *"Oh! That tax box shouldn't be editable by clerks—and show the guest-tier warning right next to the guest count field!"*

### 3.2 Real-World Analogy: Tailoring a Wedding Sherwani or Architect's Cardboard Model
Before a tailor cuts expensive silk fabric—or an architect pours steel and concrete for a hotel lobby—they build a **cheap, modifiable model first**:
- A tailor pins inexpensive cotton cloth (**a paper/wireframe prototype**) onto you so you can test sleeve length and pocket placement before cutting the real silk. Nobody expects to wear the pinned cotton test suit to the wedding (**Throwaway Prototype**)!
- Similarly, a movie director sketches storyboards before hiring a 200-person camera crew for an action scene.

In software, a **Prototype** is that inexpensive trial model: a **learning tool** (`Day 6 §3, p. 2`) that makes invisible software concrete so users and engineers discover missing rules *before* investing weeks in full database and backend coding.

---

## 4. Technical Definitions & Core Problem Solved *(Level 2 — Foundational Precision)*

| Core Term | Precise Definition | Source Attribution |
|---|---|---|
| **Prototype** | An early, simplified representation of a proposed software system or feature (e.g., paper sketch, wireframe, clickable mock-up, limited working slice, or PoC) built to understand requirements, explore designs, or verify feasibility. | `[College-Sourced]` `Day 6 §3, p. 2; §13, p. 7` |
| **Prototype Model** | A software process model in which an early prototype is rapidly constructed, evaluated with representative users, and refined across feedback rounds to finalize requirements/design before (or while) building the actual system. | `[College-Sourced]` `Day 6 §3–4, pp. 2–3` |
| **Wireframe** | A simplified, low-detail structural sketch showing the layout, fields, and information hierarchy of a screen without visual styling or backend logic. | `[College-Sourced]` `Day 6 §13, p. 7` |
| **Mock-up** | A visual representation of a user interface (often clickable across linked screens) demonstrating look and flow without full production functionality. | `[College-Sourced]` `Day 6 §13, p. 7` |
| **Throwaway (Rapid) Prototyping** | Building a quick prototype solely to learn requirements or validate workflows, **discarding it afterward**, and building the production product cleanly from clarified specs and sound architecture. | `[College-Sourced]` `Day 6 §6.A, p. 4; §13, p. 7` |
| **Evolutionary Prototyping** | Starting with a functional working prototype and iteratively refining, refactoring, and expanding it directly into the final production software. | `[College-Sourced]` `Day 6 §6.B, pp. 4–5; §13, p. 7` |
| **Scope Creep** | Uncontrolled expansion in project features triggered when successive prototype reviews invite endless unprioritized wishlists. | `[College-Sourced]` `Day 6 §8, p. 5; §13, p. 7` |

### Core Problem Solved by the Prototype Model
Prototyping solves the **Requirements Discovery & Communication Gap** (`Day 6 §2 & §7, pp. 2, 5`):
- Stakeholders struggle to articulate complete UI workflows and edge states purely from written text.
- Developers misinterpret vague words (*"simple"*, *"user-friendly"*) and build the wrong screens.
- Prototyping creates a **shared concrete artefact** both sides can click, critique, and refine rapidly while change costs are pennies instead of days of backend rework.

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles *(Level 3 — Engineering Mechanics)*

### 5.1 The Common Prototype Development Cycle (`Day 6 §4, p. 3`)

```mermaid
flowchart TD
    S1["1. Gather Initial Requirements\n(Identify users, goals & key unanswered questions)"] --> S2["2. Create a Quick Design\n(Sketch wireframe or linked screens; focus on questions, not polish)"]
    S2 --> S3["3. Build the Prototype\n(Sample data / minimal logic for target workflow or PoC)"]
    S3 --> S4["4. Evaluate with Users\n(Observe realistic tasks; record hesitation & confusion)"]
    S4 --> S5{"5. Refine & Decide\nKey questions resolved?"}
    S5 -->|"No — update prototype"| S2
    S5 -->|"Yes — finalize agreed SRS"| S6["6. Finalize Requirements & Develop Actual System\n(Discard throwaway OR architecturally harden evolutionary)"]
```

#### Deep Mechanics of Each Step (`Day 6 §4, p. 3` & `§9, p. 5`)
1. **Golden Rule Before Starting (`Day 6 §9, p. 5`):** State the **exact question** the prototype must answer *before* drawing a single box—for example: *"Can first-year students register without help?"* or *"Can CaterPro Sales Staff build a 5-item quote and verify capacity in under 3 minutes?"*
2. **Step 1 — Gather Initial Requirements:** Don't stall trying to get 100% detail upfront; capture key roles, goals, and ambiguities.
3. **Step 2 — Quick Design:** Focus on information architecture and interaction logic—**skip visual polish** (`Day 6 §4, p. 3`). Fancy gradients distract reviewers into debating shades of blue instead of missing validation rules!
4. **Step 3 — Build Prototype:** Use sample/mock data (no real DB needed for a UI prototype) or isolate a single tough technical task for a PoC.
5. **Step 4 — Evaluate with Users (Task-Based Observation!):** Give representative users **realistic tasks** (*"Find the Robotics Workshop and register"*, or *"Quote 220 guests for Feb 14 and check Large Team availability"*) and watch quietly where they **hesitate, click the wrong link, misunderstand a label, or expect feedback**. As `Day 6 §4 (p. 3)` highlights, **observing tasks uncovers real defects far better than asking *"Do you like it?"***
6. **Step 5–6 — Refine & Finalize:** Iterate until key uncertainties settle, write down crisp agreed requirements/acceptance criteria, and transition into disciplined engineering build.

### 5.2 Throwaway vs. Evolutionary Prototyping (`Day 6 §6, pp. 4–5`)

| Dimension | Throwaway (Rapid) Prototyping | Evolutionary Prototyping |
|---|---|---|
| **Fate of Prototype Code** | **Discarded completely** after learning goals are met. | **Retained & continuously refined** into the final system. |
| **Primary Goal** | Fast, zero-regret exploration of unclear UI, workflows, or requirements. | Incrementally growing working functionality when requirements emerge through real use. |
| **Speed & Shortcuts Allowed** | Can use paper sketches, static clickable mocks, or hard-coded dummy JSON safely because none of it enters production. | Must maintain **clean architecture, modularity, DB integrity, and refactoring** from Day 1 (`Day 6 §6.B, p. 5`). |
| **Core Hazard** | **Unrealistic expectations:** Stakeholders see a clickable demo and assume *"It's 90% done—ship it tomorrow!"* | **Weak architecture / Technical debt:** Rushed early code survives into production without proper security, error handling, or decoupling (`Day 6 §8, p. 5`). |

> **Mandatory Control (`Day 6 §6, p. 5`):** Neither Throwaway nor Evolutionary prototyping **ever removes the need for formal testing, documentation, security controls, and quality verification**.

---

## 6. Mathematical Formulas & Step-by-Step Worked Examples *(Level 3 — Quantitative Perspective)*

> **Topic Nature Declaration:** The **Prototype Model** is fundamentally a **qualitative, learning-oriented requirements & design validation model** (`Day 6 pp. 1–7`)—there is no universal formula defining how to draw a wireframe. However, engineers evaluate prototyping pragmatically using: (1) **Usability Task Completion Metrics** (how we objectively grade prototype evaluations, matching `NFR-03`), and (2) **Prototype ROI / Stopping-Criterion Checks** (ensuring prototype cost stays well below the rework cost it prevents, `Day 6 §8–9, p. 5`).

### Formula 1 — Prototype Usability Evaluation Rate (Task-Based Testing)
$$\text{Task Success Rate (\%)} = \frac{\text{Trial Users Completing Target Task Within Target Time } T \text{ & Error Limit}}{\text{Total Representative Trial Users Tested}} \times 100\%$$

### Formula 2 — Prototype Economic Sanity Check (`Day 6 §9, p. 5`)
`Day 6 §9` explicitly cautions: *"It is less useful to build elaborate prototypes for every well-understood feature when the cost exceeds the expected learning."* That yields a clear sanity gate:

$$\text{Build Prototype If: } C_{\text{prototype}} \ll \text{Expected Rework Saved } (P_{\text{misunderstanding}} \times C_{\text{late\_rework}})$$

---

### Worked Example 1 (General Non-CaterPro) — Testing CEMS Registration Prototype (`Day 6 §5 & §9`)
Suppose the CEMS team wants to verify the question (`Day 6 §9, p. 5`): *"Can 10 first-year students register for a workshop cleanly in $\le 60$ seconds without help?"*
- **Round 1 Clickable Mockup (Cost: `0.5` designer-days):**
  - 10 first-year students attempt the task. Only **5 out of 10 (`50%`)** finish within 60s; 3 students cannot tell if registration succeeded (`Confirmation Screen` unclear), and 2 miss the `Available Seats = 0` status until clicking Submit!
- **Round 2 Refined Mockup (Cost: `0.5` designer-days):**
  - Team adds seat counts onto Event Cards (`Event Card` feedback) and creates an explicit `Registration Confirmed` screen + explicit `Event Full — Waitlist` state (`Day 6 §5, p. 4`).
  - Re-testing 10 fresh students yields **10 out of 10 (`100%`)** completing in avg `38 seconds` with zero help!
- **Engineering Win:** `1` day of cheap UI prototyping prevented rebuilding frontend screens, confirmation APIs, and waitlist states during late Integration Testing (`5+` days of backend/frontend rework avoided).

---

### Worked Example 2 (Direct CaterPro Case Study 130) — Validating `NFR-03` Usability & Preventing `R-02` Staff Resistance
Consider CaterPro's measurable Usability requirement (`01_SRS_CaterPro.md` §3.3 **`NFR-03`**) and Risk **`R-02`** (`Exposure = 16`):
- **Target (`NFR-03`):** **`≥ 90%`** of representative Sales Staff and Kitchen Leads complete the standard flow (*create 5-item quote → check capacity → record `≥ 25%` advance → confirm booking*) in **`≤ 3 minutes`** with **`≤ 1` recoverable validation error** and zero facilitator intervention.
- **Throwaway Prototype Simulation During Activity `A` (Days 3–4, `~1.5` days effort within `A`'s 5-day budget):**
  1. **Trial Goal:** Test whether Sales Staff—accustomed to copying Word templates—understand read-only master prices (`FR-02`), guest-tier switches (`149` vs. `150`), and the `≥ 25%` confirmation gate (`FR-07`) without calling the Kitchen Lead.
  2. **Mock Observation (`10` simulated staff trials):**
     - Suppose initial prototype shows `7/10 = 70%` completing in `≤ 3 min` (3 staff get confused why the `Confirm` button stays locked after entering a `20%` partial deposit!).
     - Refinement: Add an explicit inline progress cue (*"Advance Logged: ₹20,000 / ₹25,000 min (25%) required to Confirm"*), plus live advisory `Large Kitchen Team Available / Conflict` badge beside `guestCount`.
     - Re-test (`10` trials): **`10/10 = 100%` (`≥ 90%` SLA passed!)** in avg `2 min 10 sec`.
  3. **Stopping Criterion (`Day 6 §8, p. 5`):** Once `NFR-03` layout rules are written into the SRS at Day 5, **discard the throwaway mock-up** and build clean `QuotationService` & `CapacityService` code inside `C` and `D`—protecting both `NFR-05` ACID locking and the **32-day** schedule!

---

## 7. Practical Examples *(Level 4 — Real-World & Case Study Applications)*

### 7.1 General Example (Non-CaterPro): Library Book Search & Reservation (`Day 6 §11, p. 6`)
In `Day 6 §11`, pairs rapidly sketch **three paper/wireframe screens** for a campus library search tool:
1. **Screen 1 (Search Results):** Book title, author, edition, and immediate availability badge (`Available / Waitlist`).
2. **Screen 2 (Book Details):** Copy count, branch shelf location, loan duration, and clear `Reserve Copy` button.
3. **Screen 3 (Reservation Confirmation):** Confirmation code, pickup deadline (e.g., *"Hold expires in 24 hours"*), and cancel option.
When a partner attempts *"Find a book and reserve it"*, observing hesitation immediately catches missing rules—such as whether students can see *when* a currently checked-out copy is due back!

### 7.2 College Note Running Example: Event Registration Prototype (`Day 6 §5, p. 4`)
College Notes `Day 6 §5` gives a masterclass showing how a clickable prototype transforms a vague statement (*"Students should be able to find an event and register easily"*) into **five concrete engineering discoveries**:

| Prototype Element | Evaluation Question | Observed User Feedback |
|---|---|---|
| **Event Card** | Can students spot relevant events fast? | Must show **date, venue, organiser, available seats**, and clear title upfront. |
| **Event Details Screen** | Is enough info shown before committing? | Add **eligibility criteria, schedule, capacity, and registration closing time**. |
| **Register Button** | Is the next action unmistakable? | Use explicit action text (`Register Now`) and show a confirmation step. |
| **Confirmation Screen** | Does the student trust it succeeded? | Display **confirmation reference, event summary, and cancellation deadline/rules**. |
| **Full Event State** | What happens when `0` seats remain? | Explicitly explain registration is closed and offer an optional **waitlist** action. |

**Resulting Testable Requirement (`Day 6 p. 4`):** *"When a student selects an event with available seats and completes registration, the system shall display a confirmation containing the event name, date, and registration status."*

### 7.3 Direct CaterPro Case Study 130 Application — Throwaway Prototyping for Internal UX & Future Release 2 Preview
1. **Why Throwaway Prototyping Is Ideal During Release 1 Activity `A` (Requirements):**
   - Sales Staff previously relied on unstructured Microsoft Word layouts (`SWE PS 1.png`), creating high risk of **Staff Resistance (`R-02`, Exposure = `16`)** if CaterPro feels slower or clunkier than copy-pasting Word.
   - Sketching and testing 4 throwaway clickable screens during Activity `A` (`Master Price Editor`, `Quotation Builder + Advisory Capacity Badge`, `Booking & Payment Gate`, `Kitchen Prep Checklist`) lets Sales and Kitchen Lead refine field order, PDF layout (`FR-03`), and inline error copy *before* Developers spend `10d + 12d` coding `C` and `D`!
   - **Why Discard (Throwaway) Instead of Evolve (Evolutionary)?** If developers hacked a quick UI prototype straight into production (`Evolutionary`), browser-side price calculations and unsynchronized JSON booking saves would endanger **`NFR-01` (`0%` stale prices)** and **`NFR-05` (`0` Large Team double-bookings)**. Discarding the prototype preserves clean layered separation (`DEC-06`: `IPriceLookup`, `ICapacityQuery`, server-side ACID locks).
2. **Future Application in Release 2 (Customer Portal, `DEC-02`):**
   - Before committing the full **`+25` development days** to building the public Online Customer Portal in Release 2, the team should run a **2-day Throwaway Prototype** with actual catering customers to verify menu filtering, mobile responsiveness, and inquiry clarity—preventing wasted public-portal rework!

---

## 8. Comparisons, Advantages, Limitations & When to Use *(Level 4 — Critical Analysis)*

### 8.1 Comparing All Four Models Covered So Far (`Day 6 §10, p. 6`)

| Process Model | Main Idea | Typical Strength | Main Engineering Concern |
|---|---|---|---|
| **Waterfall** *(Ch. 03)* | Sequential project phases. | Clear phase outputs & auditability when requirements are stable. | Late feedback; costly late rework if rules change. |
| **Incremental** *(Ch. 04)* | Deliver functionality in successive usable portions. | Early business value & staged feedback between releases. | Architecture seams, integration & regression risk. |
| **Spiral** *(Ch. 05)* | Repeated cycles explicitly driven by risk analysis. | Confronts fatal technical, security, or load risks early. | Risk-analysis expertise, management overhead & schedule cost. |
| **Prototype** *(Ch. 06)* | Build early tangible representation to learn & refine requirements/design. | Makes unclear UX/workflows concrete, visible & testable early. | **Users mistake rough mock-up for finished app; scope creep; weak architecture if evolved blindly.** |

### 8.2 Advantages & Limitations/Risks of the Prototype Model (`Day 6 §7–8, p. 5`)

| Advantages (`Day 6 §7, p. 5`) | Limitations & Risks (`Day 6 §8, p. 5`) |
|---|---|
| **1. Clarifies Ambiguous Requirements:** Users react to concrete screens instead of guessing from text. | **1. Unrealistic Expectations:** Stakeholders see clickable buttons and think *"It's almost done—why does building take 20 more days?"* |
| **2. Early Usability Feedback:** Confusing steps and missing states surface before backend coding. | **2. Scope Expansion (Creep):** Demo sessions spark *"Can we also add X, Y, Z?"* every meeting. |
| **3. Shared Stakeholder Understanding:** Owner, Sales, Kitchen, and Devs point at the same visual flow. | **3. Weak Architecture Risk:** Evolving a thrown-together prototype into production causes unmaintainable technical debt. |
| **4. Low-Cost Alternative Exploration:** Compare two navigation/layout options in hours instead of weeks. | **4. Incomplete Quality:** Prototypes typically omit security (`NFR-06`), concurrency locking (`NFR-05`), error handling, and load scaling (`NFR-04`). |
| **5. Reduces Expensive Rework:** Resolves misunderstandings during Requirements/Design instead of Testing. | **5. Unbounded Time & Cost:** Without stopping rules, teams polish mock-ups endlessly without shipping. |

### 8.3 When Is Prototyping Appropriate—and When Is It Waste? (`Day 6 §9, p. 5`)
- **Use Prototyping when:** User-interface workflows are unclear, stakeholders disagree on processes, requirements are incomplete (`"make it simple"`), or a small technical experiment must answer a specific feasibility question.
- **Avoid Elaborate Prototyping when:** Behaviour is already deterministic and well-understood (e.g., standard batch tax formulas or CRUD admin tables where building a detailed prototype costs more than coding the simple screen directly).

---

## 9. Common Misconceptions & Examination Mistakes *(Level 4 — Examiner Pitfalls)*

| Misconception / Trap | Why Examiners Deduct Marks | Accurate Engineering Concept |
|---|---|---|
| **"If the prototype already clicks through the registration screens, just connect it to a database and ship it next week!"** | Classic **Throwaway vs. Production** error (`Day 6 §6 & §8, pp. 4–5`). | A prototype skips ACID concurrency locks, RBAC checks, validation, audit logs, error recovery, and maintainability. Shipping a throwaway mock-up invites production outages and security breaches. |
| **"Throwaway prototyping is a waste of time because you throw the code away."** | Confuses *lines of code* with *validated knowledge* (`Day 6 §3 & §6.A, pp. 2, 4`). | You throw away the rough sketch/HTML **after harvesting priceless requirements clarity** that saves days/weeks of expensive backend rework—and keeps the production architecture clean! |
| **"Evolutionary prototyping doesn't need architecture or testing since it evolves organically."** | Directly contradicts `Day 6 §6.B, p. 5`. | Evolutionary prototyping *still* requires sound modular architecture, continuous refactoring, automated tests, and documentation—otherwise it rots into unmaintainable spaghetti. |
| **"During prototype testing, ask users 'Do you like the colors and layout?'"** | Misses task-based evaluation (`Day 6 §4, p. 3`). | Watch users complete **concrete tasks** without help and log where they hesitate, misread labels, or miss critical validations. |
| **"Prototyping replaces the SRS and Test Plan."** | Confuses *discovery* with *contractual baseline*. | Prototyping **feeds into** clearer SRS requirements and acceptance criteria (`Day 6 §5, p. 4`); you still need the SRS, architecture, and systematic tests (`BVA`, `Decision Tables`, `NFRs`). |

---

## 10. Engineering-Level Insights & Judgement *(Level 5 — Senior Architect Thinking)*

1. **Expectation Management Is Half the Job When Presenting a Prototype:**  
   When showing a CaterPro clickable prototype to the Catering Owner, *never* make it look too slick without an explicit banner: **`PROTOTYPE ONLY — NO REAL PRICING OR CONCURRENCY LOCKS`**. Why? If a wireframe looks like finished software, business sponsors instantly ask why `D (12d)`, `C (10d)`, `E (6d)`, and `G (6d)` still take 27 more days (`Day 6 §8, p. 5`)! Keeping UI prototypes deliberately low-to-mid fidelity prevents stakeholder confusion and focuses discussion on workflow rules rather than fonts.
2. **Prototyping Is the Secret Weapon Inside Plan-Driven Projects:**  
   Many students think the 5 process models are mutually exclusive prisons (*"Pick Waterfall OR Prototype"*). In reality, **CaterPro uses a hybrid discipline**: a deterministic 32-day CPM dependency schedule for construction (`A–H`), **Incremental** release splitting (`Release 1 vs. Release 2`), **Spiral** top-3 risk focus (`R-01..R-03`), and **Throwaway Prototyping** during Activity `A` to validate `NFR-03` and defeat `R-02`!
3. **Define Exit / Stopping Criteria Before Drawing Screen #1 (`Day 6 §9, p. 5`):**  
   Prototyping can trap perfectionist teams in infinite polish loops (`Day 6 §8, p. 5`). Always specify: *(a) the exact question to answer*, *(b) max timebox (e.g., `1.5` days inside `A`)*, and *(c) exit gate* (e.g., *"Owner, Sales Lead, and Kitchen Lead confirm all 4 core screens satisfy `NFR-03` tasks"*).

---

## 11. Difficult Viva Questions & Detailed Model Answers *(Level 5 — Day 30 4-Part Defence)*

> **4-Part Pattern Applied (`Day 30 §4, p. 2`):** *(1) Define → (2) Explain How It Works → (3) Apply to CaterPro → (4) Justify / Limitation.*

### Q1. *"Compare Throwaway Prototyping and Evolutionary Prototyping. If you used a prototype for CaterPro, which type should you choose and why?"*
1. **Define:** **Throwaway (Rapid) Prototyping** builds a quick model solely to clarify requirements or workflows and then discards it before constructing the real system, whereas **Evolutionary Prototyping** builds a functional base and repeatedly refines that same codebase into the final production product (`Day 6 §6, pp. 4–5`).
2. **Explain How It Works:** Throwaway prototypes intentionally avoid database optimization, full security, and clean module decoupling to answer user questions within hours/days without infecting the final architecture. Evolutionary prototypes retain code across iterations, meaning teams must invest in clean architecture and refactoring from day one or watch technical debt spiral.
3. **Apply to CaterPro:** For **CaterPro Release 1**, we recommend **Throwaway UI Prototyping** during Activity `A (Requirements, Days 1–5)` to validate the Quotation Builder, Capacity Warning badge, and `≥ 25%` Payment Confirmation screen with Sales Staff and Kitchen Lead—then **discarding** the mock-up so Developers implement clean, modular layered services (`MasterData`, `Quotation`, `BookingCapacity`, `Payment`, `Checklist`) in `C` and `D`.
4. **Justify / Limitation:** Throwaway prototyping directly mitigates `R-02` (Staff Resistance) and helps achieve `NFR-03` (`≥ 90%` staff completing quote-to-booking in `≤ 3 min`) **without** jeopardizing `NFR-05` ACID database locking or `IPriceLookup`/`ICapacityQuery` loose coupling. Its limitation is that the Owner might mistake a clickable demo for nearly finished code (`Day 6 §8, p. 5`), requiring clear communication that production logic still needs 27 more days of engineering and testing (`B–H`).

### Q2. *"The Catering Owner sees your clickable CaterPro prototype on Day 4 and says: 'It already works! Let's skip the next 20 days of backend work and launch on Monday.' How do you defend why that prototype cannot go live?"*
1. **Define:** A **Prototype** is a learning tool built with simplified or simulated data to test usability and requirements, whereas a **production release** must guarantee correctness, security, concurrency safety, error recovery, and maintainability (`Day 6 §3 & §8, pp. 2, 5`).
2. **Explain How It Works:** A UI mock-up uses sample JSON or unvalidated forms—it hides all the invisible engineering that prevents real-world disasters (`Day 1 §1, p. 3; Day 6 §8, p. 5`). Without server-side logic, relational constraints, RBAC, and boundary testing, the app breaks immediately under real multi-user traffic.
3. **Apply to CaterPro:** Launching the Day 4 CaterPro prototype would leave every real business leak wide open: (a) no real versioned `PriceSchedule` preventing the `₹9,72,000/yr` stale-price leak (`NFR-01`), (b) no server-side ACID DB row lock preventing two staff from double-booking the sole Large Kitchen Team (`NFR-05`), (c) no RBAC preventing clerks from editing base dish rates (`NFR-06`), and (d) no automated `EventChecklist` (`FR-08`) or `AuditLog` (`FR-09`).
4. **Justify / Limitation:** Explaining these exact invisible risks respectfully protects the Owner's business reputation while keeping the 32-day plan on track. The preventative lesson (`Day 6 §6.A, p. 4`) is setting explicit upfront expectations before any prototype review so nobody confuses a dummy mock-up with engineered software.

### Q3. *"How do you conduct a prototype evaluation session so it actually produces useful engineering requirements instead of vague compliments?"*
1. **Define:** **Task-Based Prototype Evaluation** is a structured observation technique (`Step 4` of the Prototype Cycle) where representative end users attempt realistic scenarios on a prototype while engineers record friction, misunderstandings, and missing rules (`Day 6 §4, p. 3`).
2. **Explain How It Works:** Simply asking *"Do you like this screen?"* triggers polite, shallow feedback (*"Looks nice!"*). Instead, engineers first state a testable hypothesis (`Day 6 §9, p. 5`), ask typical users to perform concrete domain tasks unassisted, observe every hesitation or misclick, and translate observations into verifiable SRS requirements and acceptance criteria (`Day 6 §5, p. 4`).
3. **Apply to CaterPro:** For CaterPro (`NFR-03`), we ask two Sales Staff to take a sample 220-guest wedding inquiry and perform: *look up Royal Veg Thali → generate quote → check Large Team availability → log `₹25,000` (below 25% of `₹1,20,000`) → notice block → add ₹5,000 → confirm*. Watching where they pause reveals exactly where inline messages (`"₹5,000 more needed to reach 25% advance"`) or `149 vs. 150` tier alerts must sit—producing measurable SRS criteria.
4. **Justify / Limitation:** Task-based prototype reviews catch UX defects weeks before UAT (`G`), protecting `NFR-03`. One limitation (`Day 6 §8, p. 5`) is **scope creep**: staff may ask for extra bells and whistles during feedback, so the BA/PM must filter requests through MoSCoW (`FR-01`–`FR-11` vs. Release 2).

### Q4. *"What is the relationship between Prototyping in Day 6 and Requirements Elicitation in Module II?"*
1. **Define:** **Requirements Elicitation** discovers stakeholder needs and constraints using multiple techniques—one of which is **Prototypes and Scenarios** (`Day 6 §2, p. 2`; `Day 11 §10, p. 5`).
2. **Explain How It Works:** Interviews tell you what stakeholders *think* they want or official policies; existing forms tell you current fields; **Prototypes** reveal tacit operational expectations and edge cases (`Day 6 §5, p. 4` full-event state) that stakeholders forget to mention until they see an actual screen.
3. **Apply to CaterPro:** Alongside interviewing the Owner, Sales Staff, and Kitchen Lead and inspecting CaterPro's old Microsoft Word quotes and paper booking diary (`SWE PS 1.png`), a quick screen mock-up validates *how* `FR-03` PDF quotes, `FR-04` capacity conflict alerts, and `FR-08` kitchen checklists work cleanly together before freezing `A (Day 5)`.
4. **Justify / Limitation:** Using prototypes inside elicitation makes requirements testable early (`Day 6 §5, p. 4`). However, prototyping **cannot** replace studying legacy forms or negotiating hard constraints—it complements them inside a disciplined Requirements Engineering workflow.

---

## 12. Chapter Summary & Quick Revision Notes *(Level 5 — High-Yield Cheat Sheet)*

- **Prototype Core Idea (`Day 6 p. 2`):** An early simplified model (paper sketch, wireframe, clickable mock-up, PoC) used as a **learning tool** to clarify requirements, explore designs, or verify feasibility.
- **6-Step Prototyping Cycle (`Day 6 p. 3`):** Gather initial reqs → Quick design → Build prototype → **Task-based evaluation with users** → Refine & repeat until key questions resolved → Finalize reqs & build actual system.
- **Throwaway vs. Evolutionary (`Day 6 pp. 4–5`):**
  - *Throwaway:* Built to learn, **discarded**; clean production code written afterward; risk = unrealistic sponsor expectations.
  - *Evolutionary:* Continuously refined into final system; risk = weak architecture / technical debt if not refactored properly.
  - *Rule:* **Neither** replaces testing, security, or documentation!
- **5 Advantages (`Day 6 p. 5`):** Clarifies reqs, early feedback, better communication, explores design options, reduces costly rework.
- **5 Risks (`Day 6 p. 5`):** Unrealistic expectations, scope creep, weak architecture, incomplete quality (security/reliability/error handling), runaway cost/time if no stopping rule.
- **Golden Practice (`Day 6 p. 5`):** Always state the **exact question** a prototype must answer *before* building it.
- **CaterPro Connection:** Throwaway UI prototypes in Activity `A` validate `NFR-03` (`≤ 3 min` quote-to-confirm) and curb `R-02` (Staff Resistance) while keeping production code cleanly layered (`DEC-06`) and ACID-safe (`NFR-05`); also recommended before investing `+25` days in Release 2's Customer Portal.

---

## 13. Practice Questions with Full Solutions *(Level 5 — Exam & Interview Drills)*

### Question 1 (Short Answer — 4 Marks)
*Why is asking users "Do you like this prototype?" during evaluation usually ineffective compared to task-based testing? Suggest two concrete tasks for evaluating a Food-Ordering Prototype (`Day 6 §4 & §14`).*

**Model Solution:**
Asking *"Do you like it?"* produces vague subjective politeness (*"Yeah, looks cool"*) while missing broken workflows, confusing button labels, and missing exception states (`Day 6 §4, p. 3`). Observing users perform **concrete tasks unassisted** shows exactly where they hesitate, misclick, or get stuck.
- **Two Concrete Tasks for a Food-Ordering Prototype:**
  1. *"Search for a vegetarian biryani under ₹300, customize spice level, add 2 plates to cart, and verify the delivery fee before checkout."*
  2. *"Attempt to apply an expired promo code, then cancel a recently placed order and verify how confirmation/refund timeline appears."*

### Question 2 (Classification & Decision Analysis — 5 Marks)
*A startup builds a rough weekend hackathon prototype for a medical prescription tracker with no password encryption, hard-coded patient IDs, and zero automated tests. Investors love the demo and urge: "Just deploy this exact codebase to 50 clinics next week!" Identify whether this fits Throwaway or Evolutionary prototyping, name THREE specific risks (`Day 6 §8`), and state the safe engineering decision.*

**Model Solution (`Day 6 §6 & §8, pp. 4–5`):**
- **Classification:** The hackathon app is a **Throwaway (Rapid) Prototype** (built purely to prove the UX idea fast without production architecture). Forcing it live without redesign treats it improperly as Evolutionary.
- **Three Risks:**
  1. **Incomplete Quality (`Day 6 §8`):** Missing encryption, RBAC, and error handling expose private patient prescriptions!
  2. **Weak Architecture Risk:** Hard-coded patient IDs and messy hackathon code cannot scale safely across 50 clinics.
  3. **Unrealistic Expectations:** Investors mistake a clickable visual demo for production-ready software.
- **Safe Engineering Decision:** Keep the demo strictly for learning/investor validation (**discard hackathon code**), write crisp SRS & security requirements, and rebuild cleanly with proper authentication, encryption, database constraints, and full testing.

### Question 3 (Requirement Refinement Exercise — 5 Marks)
*Transform this vague stakeholder wish (`"Staff should easily check if a kitchen team is free and finish booking"`) into TWO specific prototype evaluation questions and TWO testable post-prototype requirements for CaterPro.*

**Model Solution (`Day 6 §5, p. 4` + CaterPro):**
- **Prototype Evaluation Questions:**
  1. *Can Sales Staff immediately see which Kitchen Team tier (`Standard` vs. `Large`) applies when entering `149` vs. `150` guests without checking a manual chart?*
  2. *When a booking has `< 25%` advance paid, do Sales Staff clearly understand why the booking stays `Provisional` instead of `Confirmed`?*
- **Testable Post-Prototype Requirements:**
  1. *"Upon entering a valid `guestCount` (`20–1,000`) and `eventDate` (`3–365` days ahead), the system shall display the required team tier (`Standard` or `Large`) and real-time slot count free within `≤ 2.0 seconds`."*
  2. *"When cumulative verified payments are `< 25%` of `totalAmount`, the system shall disable final confirmation, maintain `Provisional` status (48h hold), and display the exact remaining rupee deposit required to confirm."*

### Question 4 (Model Comparison — 6 Marks)
*A student team has 4 weeks to build a college club portal. Compare how **Waterfall**, **Incremental**, **Spiral**, and **Prototype** models differ in: (a) primary focus, (b) main strength, and (c) greatest risk (`Day 6 §10, p. 6`).*

**Model Solution (`Day 6 §10, p. 6`):**
- **Waterfall:** *(a)* Sequential phase completion; *(b)* Clear milestones/docs when requirements are stable; *(c)* Late feedback & costly late rework.
- **Incremental:** *(a)* Successive usable functional deliveries; *(b)* Early user value & staged feedback; *(c)* Cross-increment integration & regression defects.
- **Spiral:** *(a)* Risk-driven repeated cycles; *(b)* Tackles severe technical/security/load uncertainties early; *(c)* Management & risk-analysis overhead.
- **Prototype:** *(a)* Early tangible model to learn & refine unclear UI/needs; *(b)* Makes vague needs visible and testable fast; *(c)* Stakeholders mistaking prototype for production software & scope creep.

---

## 14. Source Traceability Log

| Concept / Fact / Figure | Source Classification | Exact Source Reference |
|---|---|---|
| Learning objectives & Key idea (making ideas tangible) | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§1. Learning Objectives` (p. 2) |
| Why prototypes are useful (ambiguous *"registration page should be simple"* example); Prototype definition & *"learning tool"* reminder | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§2. Why Are Prototypes Useful?` & `§3. What Is the Prototype Model?` (p. 2) |
| 6-step Prototype Development Cycle, Fig. 1, & **Task-based evaluation** (`Step 4`) | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§4. Common Prototype Development Cycle` (p. 3) |
| Worked Example: CEMS Event Registration Prototype (`Event card, Event details, Register button, Confirmation, Full state`) & refined requirement | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§5. Worked Example: Event Registration Prototype` (p. 4) |
| **Throwaway (Rapid) vs. Evolutionary Prototyping**, benefits, cautions & `Compare the two` box | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§6. Types of Prototyping` (pp. 4–5) |
| 5 Advantages, 5 Limitations/Risks, When appropriate & `Good practice` (state question before prototyping) | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§7`–`§9` (p. 5) |
| 4-Model comparison table (`Waterfall, Incremental, Spiral, Prototype`), Library Search Activity, Knowledge Check, Key Terms, Homework | `[College-Sourced]` | `Day_6_Prototype_Model_Student_Book.pdf` — `§10`–`§14` (pp. 6–7) |
| Cross-reference to Prototype as a formal Requirements Elicitation technique | `[College-Sourced]` | `Day_11` (§10, p. 5) *(referenced cleanly without inventing quotes)* |
| CaterPro `NFR-03` (`≥ 90%` complete in `≤ 3 min`, `≤ 1` error), `R-02` Staff Resistance (`Exposure = 16`), `NFR-05` ACID locking, `DEC-02`/`DEC-06` architecture protection | `[Project-Specific CaterPro Data/Assumptions]` | `01_SRS_CaterPro.md`, `06_Risk_Register_and_Closure_Note.md`, `DECISION_LOG.md` |
