# Chapter 30 — Behaviour-Driven Development (BDD), Gherkin, and Testable Acceptance Criteria

| Field | Detail |
|---|---|
| **Chapter** | 30 of 32 |
| **Syllabus Module & Topics** | **Extra Lecture Topic `E4`**: *Behaviour-Driven Development (BDD), Gherkin & Three Amigos* (`SYLLABUS_COVERAGE_MATRIX.md` §3 — bridging **Module II: Requirements Engineering** & **Module IV: Software Testing & QA**) |
| **Primary College Source PDF** | `Day_27_Behaviour_Driven_Development_BDD_Gherkin_Student_Book.pdf` (pp. 1–5, §1–§14) |
| **Supporting College PDFs** | `Day_10_Functional_and_Non_Functional_Requirements_Student_Book.pdf` (§9, p. 5), `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf` (pp. 1–4), `Day_25` (p. 3), `Day_26` (p. 3–4) |
| **Related CaterPro Deliverables** | [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (`FR-01`–`FR-11`, `BR-01`–`BR-06`), [05_Test_Plan_and_Evidence.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/05_Test_Plan_and_Evidence.md) (`BVA`, `DT-R1`–`DT-R8`, `TC-NFR05-01`), [REQUIREMENTS_TRACEABILITY.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/REQUIREMENTS_TRACEABILITY.md) |

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Explain **Behaviour-Driven Development (BDD)** and why discussing concrete examples *before* coding prevents expensive requirement misunderstandings.
2. Contrast **BDD**, **Test-Driven Development (TDD)**, and **Traditional Testing**, showing how they complement rather than replace one another.
3. Convert vague requirements into crisp, observable **Gherkin (`Given–When–Then`)** scenarios using `Feature`, `Rule`, `Scenario`, `Given`, `When`, `Then`, `And`, and `But`.
4. Parameterize repetitive boundary checks cleanly using **Scenario Outlines** and **Examples** tables without losing readability.
5. Diagnose weak scenarios (vague inputs, UI/database implementation leakage, unobservable `"it works"` outcomes) and rewrite them into strong acceptance specifications.
6. Distinguish **Acceptance Criteria**, **BDD Scenarios**, **Test Cases**, and **Automated Checks**—understanding clearly that Gherkin text is *not* automatically executed without step-definition automation code.
7. Conduct a **Three Amigos** specification session and apply BDD/Gherkin directly to **CaterPro (Case Study 130)** pricing, capacity boundaries, and concurrency rules.

---

## 2. Prerequisite Knowledge

To get the most from this chapter, ensure you understand:
- **Testable Requirements** ([Chapter 10](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/10_functional_and_non_functional_requirements.md)): avoiding vague statements like *"shall work correctly"*.
- **Black-Box Test Design (EP, BVA & Decision Tables)** ([Chapter 21](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/21_black_box_white_box_and_test_design.md)): identifying boundaries (`min-1, min, min+1`) and multi-condition rules.
- **User Stories & Jira Traceability** ([Chapter 28](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/28_agile_pm_scrum_and_sprint_planning.md), [Chapter 29](file:///Users/danishshaikh1423/SWE%20Case%20Study/03_syllabus_academy/29_project_documentation_presentation_and_jira.md)).

---

## 3. Absolute Beginner Explanation & Real-World Analogy *(Level 1: Absolute Beginner)*

### 3.1 The Intuition: Why Abstract Requirements Cause Costly Surprises
Imagine an owner tells a developer: *"Build a catering booking system that handles kitchen capacity properly."*
Now watch what happens in three separate heads:
- The **Owner** thinks *"proper"* means blocking two big weddings on the same day—unless she enters an override code.
- The **Developer** thinks *"proper"* means showing a polite yellow popup warning—while still letting Sales save both bookings!
- The **Tester** assumes *"proper"* means max 100 guests per wedding.

When they finally look at the finished screen 3 weeks later, everyone blames everyone else—and fixing the misunderstood database locking costs 5x more than clarifying it upfront. **Behaviour-Driven Development (BDD)** stops this misunderstanding on **Day 1** by forcing everyone to agree on **concrete real-world examples** (*"Given 1 Large Team is already booked on Feb 14, When Sales tries to confirm a 250-guest wedding on Feb 14, Then the system rejects confirmation and keeps only the first booking"*).

### 3.2 Real-World Analogy: Explaining Traffic Rules Through Driving Scenarios
Suppose you are teaching a self-driving car—or a new driver—what *"drive safely at an intersection"* means. Saying *"be safe"* is uselessly vague. Instead, you write three concrete **Given–When–Then** cards:
- **Card 1:** *Given* the traffic light is green and the crosswalk is empty, *When* the car approaches at 40 km/h, *Then* it drives smoothly across.
- **Card 2:** *Given* the traffic light is red, *When* the car approaches the stop line, *Then* it brakes completely before the line.
- **Card 3:** *Given* the light is green *And* a pedestrian steps onto the zebra crossing, *When* the car approaches, *Then* it stops immediately and waits until the crossing clears.

Every person—driver, safety inspector, engineer—understands those three examples identically, and a driving examiner can test every single one objectively!

---

## 4. Technical Definitions & Core Problem Solved *(Level 2: Foundational Definitions)*

### 4.1 Core Problem Solved
Between business requirements (written by analysts/owners) and software tests/code (written by engineers/QA), there is a classic **translation gap**:
- Requirements documents often stay abstract (*"manage capacity correctly"*), hiding edge cases and failure modes until coding is finished.
- Unit tests and test scripts often use technical jargon (`assertEquals(409, res.status)`), locking out non-technical business stakeholders from verifying whether business rules match intent.

**BDD + Gherkin (`Day 27 §1, §4, pp. 1–2`)** creates a **single shared specification language** readable by business owners, developers, and testers alike—serving simultaneously as **living documentation** and (when linked to automation) **executable acceptance checks**.

### 4.2 Essential Technical Definitions (`Day 27 §1–4, §9, §11, §13, pp. 1–5`)

| Term | Precise Engineering Definition |
|---|---|
| **Behaviour-Driven Development (BDD)** | A collaborative approach to specifying and verifying expected software behaviour through concrete examples before implementation begins. |
| **Test-Driven Development (TDD)** | An internal developer coding cycle (`Red → Green → Refactor`): write a failing automated unit test, implement minimal code to pass, then clean up structure. |
| **Gherkin** | A structured, plain-text readable language using standardized keywords (`Feature`, `Rule`, `Scenario`, `Given`, `When`, `Then`, `And`, `But`) to express behaviour examples cleanly. |
| **Given** | Establishes the initial context or preconditions before the tested event occurs. |
| **When** | Specifies the single user action or system trigger under test. |
| **Then** | Specifies the observable, verifiable outcome expected after the action completes. |
| **Scenario Outline** | A reusable parameterized scenario pattern backed by an `Examples:` data table so multiple data values can be verified without duplicating steps. |
| **Three Amigos** | A collaborative pre-implementation conversation bringing together **Business/Product**, **Development**, and **Testing** perspectives to discover edge cases and write concrete examples. |

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles *(Level 3: Engineering Mechanics)*

### 5.1 The 6-Step "Requirement → Scenario" Pipeline (`Day 27 §3, pp. 1–2`)
Consider a vague requirement: *"The system must manage event registration correctly."* Day 27 defines six disciplined steps to transform it:
1. **Identify the user goal:** Who wants what outcome? (*A student wants to reserve a seat.*)
2. **Clarify the important rules:** Which constraints govern success or rejection? (*Published event, seats left, no duplicates.*)
3. **Agree on concrete examples with stakeholders:** Walk through real numbers (e.g., 10 seats, 4 reserved, 1 remaining).
4. **Write scenarios using understandable domain language:** Keep out internal SQL table names, controller names, or CSS selectors!
5. **Review scenarios across Three Amigos (PO, Dev, QA):** Challenge assumptions and catch unresolved policy gaps (e.g., *"Can a cancelled customer re-register?"*).
6. **Implement and verify:** Verify every scenario manually or through automation step definitions.

### 5.2 Complete Gherkin Syntax Reference (`Day 27 §4–7, pp. 2–3`)

```gherkin
Feature: Capability title (groups related business behaviour)
  Rule: High-level business rule illustrated by the scenarios below

  Scenario: One specific concrete behaviour example
    Given some initial precondition or business state
    And another precondition (continues Given)
    When a single user action or system event occurs
    Then an observable business outcome must result
    And another observable result holds
    But an unwanted side effect does NOT occur
```

- **`Scenario Outline` + `Examples` (`Day 27 §7, p. 3`):**
  Use `<column_name>` placeholders when the steps and business meaning remain **identical** across multiple input cases. *Rule of thumb:* If two rows trigger completely different business branches or explanations, keep them as separate clear `Scenario:` blocks rather than forcing an unreadable mega-table!

### 5.3 Four-Tier Hierarchy: AC vs. BDD Scenarios vs. Test Cases vs. Automated Checks (`Day 27 §9, pp. 3–4`)
Students frequently confuse these four artefacts in exams. Day 27 explicitly separates them:

| Artefact | Primary Purpose | Concrete Example (`Day 27 §9`) | Who Reads / Writes It? |
|---|---|---|---|
| **1. Acceptance Criteria (AC)** | High-level checklist of rules a Story must satisfy | *"A student cannot create duplicate registration for one event."* | Product Owner + Team |
| **2. BDD Scenario** | Concrete `Given–When–Then` example illustrating one path | *Given a confirmed registration exists, When the student registers again, Then no second registration is created.* | **Three Amigos** (PO + Dev + QA) |
| **3. Test Case** | Specific executable procedure with exact IDs, inputs, steps & expected results | *Sign in as `Student A`; register for `Event 101`; repeat; verify count = 1.* | QA Engineer / Tester |
| **4. Automated Check** | Code script / step-definition runner executing scenarios repeatedly | Cucumber/Behave/Playwright runner asserting the duplicate check passes | Developer / Automation QA |

> [!WARNING]
> **Critical Truth (`Day 27 §5, §9, §12`):** **Gherkin text does NOT execute automatically!** Plain English `Given–When–Then` is only a readable specification until engineers write matching **step definition glue code**, test databases, and CI test runners—or until a human tester executes it manually.

### 5.4 Diagnosing Strong vs. Weak Scenarios (`Day 27 §8, p. 3`)

| Weak Pattern (`Day 27 §8`) | Why It Fails | How to Fix It |
|---|---|---|
| `Given the user is valid` | `"Valid"` is ambiguous (signed in? active? correct role?) | State exact condition: *Given Sales Staff "Priya" is signed in with role `SALES`.* |
| `When the system processes the request` | Action is invisible and generic | Specify exact user/API action: *When Sales clicks Confirm Booking with ₹50,000 advance.* |
| `Then it works correctly` | Zero observable verification target | State exact observable output: *Then status becomes `CONFIRMED` and checklist is created.* |
| `Given row 42 in table tbl_alloc has flag=1` | Leaks internal DB schema; breaks on refactor & confuses Owner | Use domain state: *Given the sole Large Kitchen Team is already locked for `2027-02-14`.* |
| `One giant scenario tests quote, payment, cancel, and email` | Couples 4 rules together; hard to diagnose failure | Split into focused single-behaviour scenarios! |

### 5.5 Connecting BDD with Jira & Three Amigos (`Day 27 §10–11, p. 4`)
Day 27 defines the complete **end-to-end BDD traceability chain**:
$$\text{Product Requirement} \rightarrow \text{Epic / Story} \rightarrow \text{Acceptance Criteria} \rightarrow \text{BDD Scenarios} \rightarrow \text{Test Evidence} \rightarrow \text{Defect (if failed)}$$

And the **Three Amigos** practice (`Day 27 §11, p. 4`) brings three complementary minds together **before coding**:
1. **Business / Product (`Owner / BA`):** Explains user goal & business policy.
2. **Development (`Engineer`):** Surfaces architectural constraints, race conditions, and ambiguity.
3. **Testing (`QA`):** Challenges hidden assumptions (`"What if guestCount = 149 vs 150?"`, `"What if two clicks arrive simultaneously?"`).
**Rule 7 (`Day 27 §11`):** *Record unresolved policy questions instead of silently guessing business rules!*

---

## 6. Quantitative Analysis: Scenario Coverage & Outline Expansion *(Level 3 Continued)*

*(Note: BDD/Gherkin syntax itself is a **qualitative specification language**. However, engineers measure **Scenario Outline expansion count** and **Rule/Boundary Coverage %** quantitatively when planning acceptance suites `[Supplementary SE Standard]`.)*

1. **Executable Run Count of a `Scenario Outline`:**
   $$N_{\text{runs}} = \sum_{k=1}^{m} R_k$$
   where $R_k$ is the number of data rows in the `Examples:` table of Outline $k$.
2. **Decision-Rule / Boundary Coverage Percentage:**
   $$\text{Rule Coverage \%} = \frac{N_{\text{covered rules/boundaries}}}{N_{\text{total defined rules/boundaries}}} \times 100\%$$

### Worked Example — Compressing CaterPro's 9 Guest Count BVA Points into Gherkin
In `05_Test_Plan_and_Evidence.md` §4.1, CaterPro defines **9 Guest Count BVA points** across `ASM-02` (`[20–149]` Standard, `[150–1,000]` Large):
- Without `Scenario Outline`, writing 9 separate Gherkin scenarios ($9 \times 5\text{ lines} = 45$ lines) creates copy-paste clutter.
- With **1 `Scenario Outline` + 9 `Examples` rows**, we execute **$N_{\text{runs}} = 9$ distinct boundary checks** (`19, 20, 21, 149, 150, 151, 999, 1000, 1001`) achieving:
  $$\text{Guest BVA Coverage} = \frac{9}{9} \times 100\% = \mathbf{100\%}$$
- Pairing that with **8 scenarios** covering `DT-R1` through `DT-R8` achieves $\frac{8}{8} \times 100\% = \mathbf{100\%}$ coverage of CaterPro's Kitchen-Capacity Decision Table!

---

## 7. Practical Examples *(Level 4: Real-World Application)*

### 7.1 General Non-CaterPro Example — Library Book Issue (`Day 27 §14 Homework Domain`)
```gherkin
Feature: Library Book Borrowing
  Rule: Active members may hold at most 5 borrowed books

  Scenario: Successful book issue when member is under limit
    Given member "M-102" has an active membership and 2 currently borrowed books
    And book copy "ISBN-978-01" is available on the shelf
    When the librarian issues "ISBN-978-01" to member "M-102"
    Then the loan is recorded with a 14-day due date
    And member "M-102" now has 3 active borrowed books

  Scenario: Book issue rejected when member already holds 5 books
    Given member "M-102" already has 5 active borrowed books
    When the librarian attempts to issue another available book
    Then the book issue is rejected
    And a clear message explains that the 5-book borrowing limit is reached
```

### 7.2 College Lecture Example — CEMS Registration & Concurrency (`Day 27 §5–7, pp. 2–3`)
Day 27's CEMS `Event registration` feature demonstrates why BDD shines on boundary and race-condition requirements:
- **Happy Path:** *Given an event is published and has available seats, And student is signed in, When student registers, Then registration is confirmed and a unique registration reference is displayed.*
- **Duplicate Prevention:** *Given student already has a confirmed registration, When student attempts to register again, Then no second registration is created and a clear message appears.*
- **Concurrent Capacity Boundary (`Day 27 p. 3`):** *Given an event has exactly 1 seat remaining, When 2 students attempt to register at nearly the same time, Then at most 1 new confirmed registration is created and the other student is informed no seat remains.*
- **Scenario Outline (`p. 3`):** Checks `| status | result |` across `| draft | rejected |` and `| closed | rejected |`.

### 7.3 Direct CaterPro Application (Case Study 130)
Below are **specification-grade Gherkin features** directly expressing CaterPro's core requirements (`FR-01`–`FR-07`, `NFR-01`, `NFR-05`, `ASM-02`–`ASM-04`). *(Per `DEC-01`, these are specification/designed acceptance suites—not executed automation runs.)*

#### Feature 1: Menu-Based Quotation & Snapshot Locking (`FR-02`, `FR-03`, `NFR-01`)
```gherkin
Feature: Menu-Based Quotation Accuracy and Price Snapshot Locking
  Rule: Draft quotes always pull active master prices; issued quotes stay price-locked

  Scenario: Draft quotation pulls current master price automatically
    Given Owner has set "Royal Veg Thali" active price to ₹650 per plate in PriceSchedule
    And Sales Staff is signed in
    When Sales Staff creates a draft quotation for 200 guests selecting "Royal Veg Thali"
    Then the quotation line item populates ₹650 per plate automatically
    And base unit price cannot be manually edited by Sales Staff

  Scenario: Updating master price does not alter an already issued quotation
    Given Quotation "Q-2027-015" was ISSUED to Customer A with "Royal Veg Thali" at ₹650
    When Owner updates "Royal Veg Thali" active master price to ₹720
    Then Quotation "Q-2027-015" keeps frozen unitPriceSnapshot at ₹650
    But any newly created draft quotation uses ₹720
```

#### Feature 2: Kitchen-Capacity Booking, Advance Gate & Concurrency Protection (`FR-04`, `FR-05`, `FR-07`, `NFR-05`)
```gherkin
Feature: Kitchen-Capacity Booking and Double-Booking Prevention
  Rule: Confirmed Large Team bookings (150-1000 guests) require >=25% advance and exclusive date lock

  Scenario: Provisional booking blocked from confirming below 25% advance (DT-R6)
    Given a Provisional booking of ₹1,00,000 for 300 guests on "2027-02-14"
    And the sole Large Kitchen Team is free on "2027-02-14"
    When Sales Staff records ₹24,999 payment (24.99%) and requests confirmation
    Then the confirmation is rejected with a message requiring at least 25% advance
    And the booking remains in Provisional state

  Scenario: Simultaneous confirmations for sole Large Kitchen Team allow at most one winner (TC-NFR05-01)
    Given the sole Large Kitchen Team is currently free on "2027-02-14"
    And Booking B1 (250 guests) and Booking B2 (400 guests) both have >=25% advance verified
    When two Sales Staff submit confirmation for B1 and B2 on "2027-02-14" simultaneously
    Then exactly one booking transitions to Confirmed with CapacityAllocation LOCKED
    And the second booking is rejected with a Large Team capacity conflict alert

  Scenario Outline: Guest count boundary validation routes teams accurately (ASM-02)
    Given Sales Staff is logged in and eventDate is 30 days ahead
    When Sales Staff checks availability for <guestCount> guests
    Then the availability decision is "<decision>" and assigned tier is "<tier>"

    Examples: Guest Count BVA (TC-BVA-G01 through TC-BVA-G09)
      | guestCount | decision | tier     |
      | 19         | Rejected | None     |
      | 20         | Accepted | Standard |
      | 21         | Accepted | Standard |
      | 149        | Accepted | Standard |
      | 150        | Accepted | Large    |
      | 151        | Accepted | Large    |
      | 999        | Accepted | Large    |
      | 1000       | Accepted | Large    |
      | 1001       | Rejected | None     |
```

---

## 8. Comparisons, Advantages & Limitations *(Level 4: Critical Analysis)*

### 8.1 BDD vs. TDD vs. Traditional Test Execution (`Day 27 §2, p. 1`)

| Dimension | BDD (Behaviour-Driven) | TDD (Test-Driven) | Traditional Test Execution |
|---|---|---|---|
| **Primary Emphasis** | Shared understanding of externally visible behaviour using concrete examples | Driving clean internal code design via `Red → Green → Refactor` unit cycles | Checking an already-built system against test cases |
| **Language Used** | Business domain terms (`Given–When–Then` Gherkin) | Programming language (`JUnit`, `pytest`, etc.) | Structured test steps, inputs, expected outputs |
| **Primary Timing** | **Before coding** (Three Amigos discovery) + acceptance check | **During coding** (micro-loop before writing each function) | **After coding** (System / Integration / UAT phases) |
| **CaterPro Illustration** | *"Given Large Team is locked on Feb 14, When Sales confirms 250-guest wedding, Then reject with conflict."* | Unit test for `KitchenTeam.supportsGuestCount(150) == LARGE` written before coding method | QA Engineer executing `TC-DT-08` & `TC-NFR05-01` in Activity `G` |

### 8.2 Advantages & Limitations of BDD & Gherkin

| Advantages | Limitations & Traps |
|---|---|
| Eliminates ambiguity *early* (`Three Amigos`), when fixing misunderstandings is cheapest. | Writing Gherkin *after* coding purely to tick a checklist wastes effort and loses BDD's collaboration benefit (`Day 27 §1`). |
| Creates living documentation readable by non-technical stakeholders (Owner, Sales, Kitchen Lead). | Maintaining hundreds of automated step definitions adds software maintenance overhead (`Day 27 §9`). |
| Naturally ensures both happy paths and failure/boundary/concurrency paths get discussed. | Cannot replace exploratory testing, performance load profiling (`NFR-04`), or usability studies (`NFR-03`) (`Day 27 §2`). |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake: *"Writing a `.feature` file in Gherkin automatically runs automated tests."***
   - *Correction (`Day 27 §5, §9, §12 Q5`):* **False.** Plain Gherkin is passive text. To execute automatically, engineers must implement matching step-definition code, test fixtures, and test runners.
2. **Mistake: *"BDD replaces TDD and manual QA testing."***
   - *Correction (`Day 27 §2, p. 1`):* BDD, TDD, and exploratory/risk-based testing complement one another. BDD specifies outside-in behaviour; TDD builds clean internal units; QA checks security, load, and edge cases.
3. **Mistake: *"Include SQL queries, HTTP status JSON keys, and button CSS IDs in `Given–When–Then` steps so developers know what to code."***
   - *Correction (`Day 27 §3, §8, pp. 2–3`):* Implementation details (`"Given table tbl_menu row 5"`) obscure business meaning and break every time UI/DB code is refactored. Describe business state!
4. **Mistake: *"Put every variation into one giant `Scenario Outline` even when rules differ."***
   - *Correction (`Day 27 §7, p. 3`):* Use `Scenario Outline` **only** when the flow and meaning are identical and only data values vary. Different rules deserve distinct named `Scenario` blocks.
5. **Mistake: *"Three Amigos is a mandatory Scrum ceremony like Sprint Planning."***
   - *Correction (`Day 27 §11, p. 4`):* Three Amigos is a recommended **collaborative practice** (PO/Business + Dev + QA), not an official Scrum Guide event.

---

## 10. Engineering-Level Insights & Judgement *(Level 5: Professional Engineering Judgement)*

1. **Why Concurrency Scenarios Must Appear Explicitly in BDD:**
   If a Three Amigos session only writes sequential happy-path scenarios (*"Book Wedding 1, then try Wedding 2"*), the developer may implement an unsynchronized `if (isTeamFree()) insertBooking()` check—which passes every sequential test yet **still double-books** under simultaneous clicks! By writing Day 27's concurrent boundary scenario (`"When two Sales Staff confirm at the exact same time"`), Three Amigos forces architectural locking (`NFR-05`) *before* a single line of buggy code is written!
2. **Traceability Bridges Business Intent to Defect Containment:**
   Notice how clean CaterPro's chain is: `FR-05 / NFR-05` $\rightarrow$ `Jira Story CAT-12` $\rightarrow$ `AC: Block double-book` $\rightarrow$ `BDD Scenario: Simultaneous confirmations` $\rightarrow$ `Test Case TC-NFR05-01` $\rightarrow$ `Defect DEF-06 (illustrative)`. When a defect fails, the team knows immediately which business guarantee is broken.

---

## 11. Difficult Viva Questions & Detailed Model Answers *(Level 5: Day 30 4-Part Pattern)*

### VQ-30.1: *"How do BDD, TDD, and your BVA/Decision Table test cases fit together without duplicating work?"*
1. **Define:** **BDD** aligns Product, Dev, and QA on externally observable behaviour using concrete `Given–When–Then` examples; **TDD** drives internal unit design via failing unit tests; **BVA & Decision Tables** systematically derive minimal high-yield boundary and rule inputs (`Day 27 §2`, `Day 19 §3–4`).
2. **Explain How:** Three Amigos runs *before* coding to clarify rules using BDD scenarios; BVA and Decision Tables feed clean `Examples:` tables into `Scenario Outline` specifications; developers then use TDD inside modules to satisfy those scenarios cleanly.
3. **Apply to CaterPro:** For CaterPro's Guest Count rules (`ASM-02`), Three Amigos agrees on the `149 vs. 150` Standard-to-Large boundary via a `Scenario Outline` (`Examples: 19, 20, 21, 149, 150, 151, 999, 1000, 1001`). Inside `BookingCapacity`, the developer uses TDD to test `KitchenTeam.supportsGuestCount(150)` returning `LARGE`.
4. **Justify / Limitation:** Combining them prevents *both* requirement drift (caught by BDD) and internal edge-case bugs (caught by TDD/BVA); *limitation:* writing full BDD automation for trivial CRUD forms adds needless maintenance cost, so reserve automation for high-risk logic like pricing (`NFR-01`) and locking (`NFR-05`).

### VQ-30.2: *"Your `05_Test_Plan_and_Evidence.md` already has Test Cases (`TC-FR03-01`, `TC-NFR05-01`). Why bother writing BDD Scenarios too?"*
1. **Define:** **Acceptance Criteria** define required conditions, **BDD Scenarios** express business behaviour collaboratively in domain language, and **Test Cases** specify detailed execution setup, test data, and steps (`Day 27 §9, pp. 3–4`).
2. **Explain How:** Owners and Sales Staff rarely read 40-row QA technical test matrices, yet they easily spot flawed assumptions inside plain-English `Given–When–Then` stories during Three Amigos review *before* code is written.
3. **Apply to CaterPro:** If `01_SRS_CaterPro.md` simply said *"Handle advance payments,"* Sales and Owner might disagree on partial payments (`24.99%`). A 5-line Gherkin scenario showing `₹24,999 on ₹1,00,000 keeps booking Provisional` confirms the exact rule with the Owner on Day 3 before Activity `D` or `E` is coded!
4. **Justify / Limitation:** Early shared clarity prevents rework on critical path `D→E`; *trade-off:* if no automation framework (like Cucumber) is used in a short 32-day internal build, keep Gherkin concise for Three Amigos alignment and execute directly via `05_Test_Plan_and_Evidence.md` cases.

### VQ-30.3: *"Spot every flaw in this Gherkin scenario: `Given valid user, When API endpoint /book runs SQL INSERT, Then it works.`"*
1. **Define:** Strong Gherkin uses clear, domain-level preconditions (`Given`), specific actions (`When`), and observable outcomes (`Then`) without leaking internal code or vague assertions (`Day 27 §8, p. 3`).
2. **Explain How:** There are **three fatal flaws** per Day 27 §8: (a) `"valid user"` is undefined (which role? active?); (b) `"runs SQL INSERT"` leaks database implementation details; (c) `"it works"` provides zero observable result a human or runner can verify.
3. **Apply to CaterPro:** Rewritten properly for CaterPro: *`Given Sales Staff "Rohan" is signed in and the sole Large Kitchen Team is free on "2027-02-14", When Rohan confirms a 300-guest booking with 25% advance verified, Then the booking status changes to Confirmed and an EventChecklist is generated.`*
4. **Justify / Limitation:** Now the Owner can validate the business rule and QA can verify exact observable outputs (`Confirmed` status + `EventChecklist`), while developers remain free to change SQL schemas internally without rewriting specs.

---

## 12. Chapter Summary & Quick Revision Notes

- **BDD Purpose (`Day 27 §1`):** Discuss concrete examples **before coding** across Product, Dev, and QA (**Three Amigos**) so misunderstandings are caught cheaply.
- **Gherkin Keywords (`Day 27 §4`):** `Feature`, `Rule`, `Scenario`, `Given` (precondition), `When` (action), `Then` (observable outcome), `And` / `But`.
- **Scenario Outline (`Day 27 §7`):** Parameterized scenario + `Examples:` table when steps/rules stay identical and only data varies.
- **Golden Distinction (`Day 27 §9`):** `Acceptance Criteria` (what must hold) $\neq$ `BDD Scenario` (Given-When-Then behaviour example) $\neq$ `Test Case` (exact data/steps) $\neq$ `Automated Check` (executable code). Gherkin requires step definitions to execute!
- **Traceability Chain (`Day 27 §10`):** `Requirement → Epic/Story → AC → BDD Scenario → Test Evidence → Defect`.

---

## 13. Practice Questions with Full Solutions

### PQ-30.1 *(Critique & Rewrite — Day 27 §8)*
**Question:** Identify why this scenario is weak and rewrite it cleanly for CaterPro:  
`Scenario: Check quote -> Given database table PriceSchedule has row 12 -> When user clicks button -> Then price is good.`  
**Solution:**  
- **Flaws:** (1) Leaks internal DB table/row ID (`row 12`); (2) `"user"` role and `"clicks button"` are ambiguous; (3) `"price is good"` is unobservable and vague.  
- **Rewritten Scenario:**  
```gherkin
Scenario: New draft quotation applies latest active master dish price
  Given Owner updated "Paneer Tikka Platter" active master price to ₹450 per plate
  And Sales Staff is signed in
  When Sales Staff adds "Paneer Tikka Platter" to a new draft quotation for 100 guests
  Then the quotation line item unit price displays ₹450
  And the line subtotal equals ₹45,000
```

### PQ-30.2 *(Scenario Design — Happy, Boundary & Failure Paths)*
**Question:** Write three distinct Gherkin scenarios for CaterPro's **Event Date Lead-Time Rule (`ASM-03`: `3` to `365` days ahead)**: (1) just below minimum, (2) exact minimum, and (3) just above maximum.  
**Solution:**  
```gherkin
Feature: Event Date Lead-Time Validation
  Rule: Event dates must be between 3 and 365 calendar days from today

  Scenario: Reject event date with fewer than 3 days lead time (TC-BVA-D01)
    Given today's system date is 2027-01-10
    When Sales Staff enters eventDate 2027-01-12 (2 days ahead)
    Then the quotation/booking is rejected with "Minimum 3 days lead time required"

  Scenario: Accept event date at exact 3-day minimum boundary (TC-BVA-D02)
    Given today's system date is 2027-01-10 and a matching KitchenTeam is free
    When Sales Staff enters eventDate 2027-01-13 (3 days ahead)
    Then the event date validation passes and capacity availability is returned

  Scenario: Reject event date exceeding 365-day booking horizon (TC-BVA-D06)
    Given today's system date is 2027-01-10 (non-leap year)
    When Sales Staff enters eventDate 2028-01-11 (366 days ahead)
    Then the request is rejected with "Cannot book beyond 365 days ahead"
```

---

## 14. Source Traceability Log

| Section / Concept | Primary Source File & Exact Heading / Page | Attribution Classification |
|---|---|---|
| BDD definition, early collaboration & BDD vs. TDD vs. Traditional Testing | `Day_27_Behaviour_Driven_Development_BDD_Gherkin_Student_Book.pdf` — `§1`–`§2` (p. 1) | `[College-Sourced]` |
| 6-step Requirement-to-Scenario conversion & Gherkin keywords | `Day_27_..._Student_Book.pdf` — `§3`–`§4` (pp. 1–2) | `[College-Sourced]` |
| CEMS Scenarios (happy, full, duplicate, draft, concurrent last-seat) & Scenario Outlines | `Day_27_..._Student_Book.pdf` — `§5`–`§7` (pp. 2–3) | `[College-Sourced]` |
| Strong vs. Weak Scenarios & AC vs. Scenarios vs. Test Cases vs. Automated Checks | `Day_27_..._Student_Book.pdf` — `§8`–`§9` (pp. 3–4) | `[College-Sourced]` |
| Connecting BDD with Jira traceability chain & Three Amigos classroom protocol | `Day_27_..._Student_Book.pdf` — `§10`–`§11` (p. 4) | `[College-Sourced]` |
| Scenario Outline run counting & rule/boundary coverage percentage formulas | Quantitative test-coverage sizing formulas (`N_runs`, `Rule Coverage %`) | `[Supplementary SE Standard]` |
| CaterPro Gherkin features, BVA (`19..1001`, `3..365d`), `25%` advance & concurrency | `01_SRS_CaterPro.md`, `05_Test_Plan_and_Evidence.md`, `ASSUMPTIONS_REGISTER.md` (`ASM-02`–`04`) | `[Case Study Fact, Assumption & Deliverable]` |
