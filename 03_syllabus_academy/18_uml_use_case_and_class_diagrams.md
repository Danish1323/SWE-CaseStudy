# Chapter 18: UML Use-Case & Class Diagrams

| Metadata Field | Details |
|---|---|
| **Chapter Number** | Chapter 18 (Module III — Software Design) |
| **Official Syllabus Topics** | `3.7 Use Case Diagram`; `3.8 Class Diagram` ([Module 3.png](../Syllabus/Module%203.png)) |
| **Primary College Source PDF(s)** | `Day_17_Object_Oriented_Design_and_UML_Diagrams_Student_Book.pdf` (§4 Use-Case Diagram, p. 2; §5 Class Diagram, p. 3; §11–14, pp. 5–6) |
| **Related CaterPro Deliverables** | [02_UML_and_Design_Package.md](../01_project_deliverables/02_UML_and_Design_Package.md) (§2, §3, §8, §9) · [01_use_case_caterpro.png](../01_project_deliverables/diagrams/01_use_case_caterpro.png) · [02_class_diagram_caterpro.png](../01_project_deliverables/diagrams/02_class_diagram_caterpro.png) |
| **Prerequisites / Next** | **Previous:** [Chapter 17: OOD & UML Overview](17_object_oriented_design_and_uml_overview.md) · **Next:** [Chapter 19: Sequence, Activity, State & Deployment Diagrams](19_uml_sequence_activity_state_deployment_diagrams.md) |

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. **Construct** a valid **Use-Case Diagram** with primary/secondary actors outside a named system boundary, distinct user goals, and semantically correct `<<include>>` and `<<extend>>` arrows.
2. **Draw** a three-compartment **Class Diagram** specifying class names, typed attributes, method signatures, visibility modifiers (`+`, `-`, `#`), interfaces, and relationships.
3. **Interpret and enforce** UML **multiplicities** (`1`, `0..1`, `0..*`, `1..*`) so domain rules—such as preventing double-bookings or unpriced quotes—are structurally visible before writing SQL or code.
4. **Trace** every use case and domain class back to SRS requirements (`FR-01`–`FR-11`) without actor drift or missing responsibilities.
5. **Analyze and defend** CaterPro's complete **Use-Case Diagram** (`UC-01`–`UC-11`, deferred `UC-EXT-01`) and **6-Package Class Diagram** in an external faculty viva.

---

## 2. Prerequisite Knowledge

- **Chapter 17 (OOD & UML Overview):** Classes vs. objects, encapsulation, abstraction, and the 5 UML relationship arrows (Association, Aggregation, Composition, Inheritance, Dependency).
- **Chapters 10–13 (Requirements & SRS):** Stakeholders/user classes, functional requirements (`FR-01`–`FR-11`), and scope decisions (`DEC-02`: Customer Portal deferred to Release 2).

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner Intuition)*

Imagine opening a brand-new restaurant. Before cooking a single dish, two completely different questions matter:

1. **Question A (The Restaurant Menu & Role Signpost → Use-Case Diagram):**
   *Who walks up to the counter, and what goals can they accomplish here?*
   - **Diners** walk in to *Browse Menu*, *Place Order*, and *Pay Bill*.
   - **Chefs** enter the kitchen to *View Orders* and *Mark Dish Ready*.
   - **Health Inspectors** do **not** get a self-service ordering kiosk; **Delivery Apps** act as an external helper that receives dispatch pings.
   - Notice: a menu signpost does **not** explain step-by-step recipes (`chop onions → heat oil → fry`). It draws a clear fence (**System Boundary**) showing **who** is allowed inside the restaurant's scope and **which services** exist.

2. **Question B (The Inventory & Recipe Blueprint → Class Diagram):**
   *What permanent things exist inside the restaurant, what facts does each remember, what can each do, and how many connect to each other?*
   - A `Table` has a `tableNumber` and `seatCapacity` (data) and can `reserve()` (action).
   - An `Order` contains **one or more** (`1..*`) `OrderItem` lines; each `MenuItem` can appear on **zero or many** (`0..*`) orders.
   - Nobody sees "time passing" on this blueprint—it is a **static X-ray** of the business structure.

In Software Engineering:
- The **Use-Case Diagram** is your **scope & goal map** (who gets what value from the system).
- The **Class Diagram** is your **static structural blueprint** (what data, behaviors, permissions, and cardinality rules govern the software).

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

### 4.1 Use-Case Diagram (`Day 17 §4, p. 2`)

**Definition:** A Use-Case Diagram shows **external actors** and the **functional goals (use cases)** they achieve with a system, enclosed inside a clearly named **system boundary**.

**Core Problem Solved:**
Without a clear Use-Case Diagram, teams suffer from **scope ambiguity** and **role confusion**: developers either build hidden screens nobody asked for (scope creep—like coding an unauthorized Customer Portal inside Release 1), forget secondary external triggers (like PDF generation or notification engines), or mix up which staff role owns which operation.

| Element | UML Visual | Exact Rule (`Day 17 §4, p. 2`) |
|---|---|---|
| **Actor** | Stick figure (or `<<System>>` stereotype for external software/devices) | Represents an **external role** interacting with the system. Always placed **outside** the boundary rectangle. |
| **System Boundary** | Large labeled rectangle enclosing ovals | Defines **what is inside vs. outside** system scope. Labeled with the exact system/release name. |
| **Use Case** | Oval with verb–noun goal phrase | Represents a **complete user-observable goal** (e.g., *"Register for Event"*), *not* a tiny UI click like *"Click Submit Button"*. |
| **Association** | Solid line connecting Actor ↔ Use Case | Indicates the actor participates in achieving that use case. |
| **`<<include>>`** | Dashed arrow from **Base → Included** use case | Represents **mandatory, reused behavior** that always executes as part of the base goal. |
| **`<<extend>>`** | Dashed arrow from **Extension → Base** use case | Represents **optional or conditional behavior** added *only* when an extension condition triggers. |

### 4.2 Class Diagram (`Day 17 §5, p. 3`)

**Definition:** A Class Diagram depicts the **static structure** of a software system: classes, their three compartments (**class name**, **attributes**, **operations**), **visibility**, **relationships**, and **multiplicities**.

**Core Problem Solved:**
In multi-developer projects, if Developer A stores prices as raw text inside `Quotation`, Developer B expects an immutable `unitPriceSnapshot`, and Developer C lets a single `KitchenTeam` attach to two `Confirmed` events on the same day, integration breaks catastrophically. A rigorous Class Diagram gives every developer **one shared structural contract**.

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 Mastering `<<include>>` vs. `<<extend>>` (And Arrow Direction!)

This is the single most common exam stumbling block in Use-Case Diagrams. Memorize the exact English sentence test:

1. **Test for `<<include>>` ("ALWAYS needs"):**
   - Read from tail to arrowhead: **Base Use Case `..>` Included Use Case** = *"Every time Base runs, it MUST execute Included."*
   - *CEMS Example (`Day 17 p. 2`):* `Register for Event ┈┈<<include>>┈┈> Validate Registration`. You can never register without validating capacity and deadline!
   - *CaterPro Example:* `UC-05: Create Provisional & Confirmed Booking ┈┈<<include>>┈┈> UC-04: Check Event Date & Kitchen Capacity Availability`. You cannot confirm a booking without checking capacity!

2. **Test for `<<extend>>` ("ONLY IF condition holds"):**
   - Read from tail to arrowhead (**REVERSED from include!**): **Extension Use Case `..>` Base Use Case** = *"Extension optionally plugs into Base ONLY when condition `[...]` is true; Base still works completely fine without Extension."*
   - *Why does the arrow point backward toward Base?* Because the Base use case is **independent**—it does not know or depend on optional extensions! Dependency points from the optional extension toward the base it modifies.
   - *CaterPro Example:* `UC-10: Approve Price Override or Capacity Exception ┈┈<<extend>>┈┈> UC-02: Create Menu-Based Quotation` with guard `[discount / override requested]`. A normal quote (`UC-02`) completes cleanly **without** `UC-10`; `UC-10` attaches conditionally only when a client asks for a special discount.

> ⚠️ **Day 17 Warning (`p. 2`):** *"Use these relationships carefully; do not add them simply to make the diagram look complex."* Every `<<include>>` or `<<extend>>` must represent genuine reused mandatory logic or real conditional overrides—never decorative clutter!

---

### 5.2 Class Box Anatomy & Visibility Modifiers (`Day 17 §5, p. 3`)

Every UML class box contains **three compartments**:

```text
+-----------------------------------+
|             Event                 |  <-- Compartment 1: Class Name (PascalCase)
+-----------------------------------+
| - eventId: String                 |  <-- Compartment 2: Attributes
| - title: String                   |      [visibility] name : Type
| - capacity: Integer               |
| - registrationOpen: Boolean       |
+-----------------------------------+
| + hasCapacity(): Boolean          |  <-- Compartment 3: Operations
| + publish(): void                 |      [visibility] method(params) : ReturnType
+-----------------------------------+
```

#### Visibility Symbols (`Day 17 §5, p. 3`)

| Symbol | Name | Who Can Access It? | Engineering Purpose |
|---|---|---|---|
| **`+`** | **Public** | Any external caller or class | Exposes safe service contracts & controlled operations (`+ issueQuote()`). |
| **`-`** | **Private** | Only code inside the *same* class | Enforces **Encapsulation** (`- unitPriceSnapshot`, `- state`). Prevents outside modules from sneaking around validation rules! |
| **`#`** | **Protected** | Same class + subclasses (if inheritance exists) | Controlled sharing within an inheritance family without exposing internals publicly. |

### 5.3 UML Multiplicities (`Day 17 §5, p. 3`)

Multiplicity specifies **how many instances** of Class B can be linked to **one instance** of Class A at any moment. Reading multiplicity backwards is a common mistake—always read **across** the line!

| Multiplicity | Meaning (`Day 17 p. 3`) | CEMS Example (`Day 17 p. 3`) | CaterPro Example (`02_class_diagram`) |
|---|---|---|---|
| **`1`** | **Exactly one** (mandatory) | A `Registration` belongs to `1` `Student` | Every `QuotationLineItem` belongs to `1` `Quotation`; every `PaymentRecord` belongs to `1` `EventBooking`. |
| **`0..1`** | **Zero or one** (optional) | A `Registration` has `0..1` cancellation timestamp | An `EventBooking` is converted from `0..1` `Quotation` (walk-in direct bookings have 0 quote; quote-converted bookings have 1). |
| **`0..*`** | **Zero or many** (optional collection) | An `Event` has `0..*` `Registration` records | A `Customer` receives `0..*` `Quotation` objects; a `KitchenTeam` schedules `0..*` `CapacityAllocation` records over time. |
| **`1..*`** | **One or many** (at least one required) | A team contains `1..*` members | A `Quotation` must contain `1..*` `QuotationLineItem` rows (cannot issue an empty quote with 0 items!); an `EventChecklist` contains `1..*` `ChecklistItem` tasks. |

---

## 6. Quantitative Checks & Multiplicity Verification

*(Qualitative Model with Cardinality Arithmetic)*

> [!NOTE]
> **Qualitative Nature of Topic:** Use-Case and Class Diagrams (`Day 17 §4–5`) are **structural/goal modeling notations** without pricing or scheduling formulas. However, engineers verify **multiplicity cardinality arithmetic** against real operational rules to catch impossible states before coding.

### Worked Cardinality Verification Example — Proving CaterPro Cannot Issue Empty Quotes or Double-Book a Team

Let's test three concrete business scenarios mathematically against CaterPro's Class Diagram multiplicities:

1. **Rule Check 1 (`Quotation "1" *-- "1..*" QuotationLineItem`):**
   - *Scenario:* Sales Staff opens a quotation, picks 0 dishes, and clicks `issueQuote()`.
   - *Multiplicity Verification:* The `1..*` lower bound on `QuotationLineItem` requires $\text{count}(\text{lineItems}) \ge 1$. Because $0 < 1$, the class model **structurally forbids issuing an empty zero-item quotation**.
2. **Rule Check 2 (`EventBooking "1" -- "0..1" CapacityAllocation` vs. `KitchenTeam "1" -- "0..*" CapacityAllocation`):**
   - *Scenario:* Two weddings (`EventBooking #B1` and `#B2`, both `300` guests) want `2027-02-14`, when only `1` Large Kitchen Team (`LARGE-1`) exists.
   - *Multiplicity Verification:* Over an entire year, `KitchenTeam "1" -- "0..*" CapacityAllocation` allows `LARGE-1` to serve **many (`0..*`) allocations across different dates** (`Feb 14`, `Feb 15`, `Mar 02`). Meanwhile, each `EventBooking` reserves at most **`0..1`** active allocation (`0` if cancelled/unallocated, `1` if `Provisional`/`Confirmed`), and `CapacityAllocation` enforces a **database uniqueness constraint on `(teamId, eventDate)` where `allocationStatus IN ('HELD', 'LOCKED')`**.
   - *Mathematical Result:* For fixed `teamId = LARGE-1` and `eventDate = 2027-02-14`, $\text{count}(\text{active Allocations}) \le 1$. Thus `#B1` gets `1`, `#B2` gets `0` (`CapacityConflictException`), structurally eliminating double-bookings!
3. **Rule Check 3 (`EventBooking "1" *-- "0..*" PaymentRecord` vs. `Confirm` Guard):**
   - *Why `0..*` instead of `1..*`?* Because when an `EventBooking` is newly created as **`Provisional`** (48-hour hold while the customer brings their cheque/UPI), it temporarily has **`0` verified `PaymentRecord` entries** (`0..*`)! The `≥ 25%` requirement (`ASM-04`) is a **transition guard** for moving `Provisional → Confirmed`, not a static birth requirement of `EventBooking`.

---

## 7. Practical Examples

*(Level 4: Real-World Application)*

### 7.1 General Example (Unrelated to CaterPro) — University Library System

From Day 17 §15 (p. 6) expanded rigorously:
- **Use-Case Diagram Actors:** `Student` (Primary), `Librarian` (Primary), `Library Admin` (Primary), `Overdue Email Gateway <<System>>` (Secondary).
  - Use Cases inside `"University Library System"` boundary: `Search Catalog`, `Borrow Book`, `Return Book`, `Reserve Unavailable Book`, `Pay Late Fine`, `Add / Retire Book Copy`.
  - `Borrow Book ┈┈<<include>>┈┈> Check Borrower Eligibility` (always checks if borrower has unpaid fines or `< max` loans).
  - `Pay Late Fine ┈┈<<extend>>┈┈> Return Book` `[daysOverdue > 0]` (optional—only runs if the book is returned late!).
- **Class Diagram (`Student`, `Book`, `Copy`, `Loan`, `Librarian`):**
  - Separating `Book` (`title`, `ISBN`) from `Copy` (`barcodeId`, `shelfStatus`) lets a library own `5` physical copies (`Book "1" *-- "1..*" Copy`) while tracking `Loan` (`loanDate`, `dueDate`, `returnDate`) per physical `Copy` (`Copy "1" -- "0..*" Loan`, `Student "1" -- "0..*" Loan`).

### 7.2 College Note Example — `CEMS` Use Case & Class Models (`Day 17 §4–5, pp. 2–3`)

From `Day 17` (§4–5, pp. 2–3):
- **Use-Case Sketch (`§4, p. 2`):**
  - **Actors (outside boundary):** `Student`, `Organizer`, `Notification Service <<System>>`.
  - **Use Cases (inside `"CEMS"` boundary):**
    - `Student` → `Browse Events`, `Register for Event`, `Cancel Registration`
    - `Organizer` → `Create / Update Event`, `View Attendees`, `Mark Attendance`
    - `Register for Event ..> Validate Registration <<include>>`
    - `System` → `Notification Service (Send Confirmation)`
- **Class Diagram (`§5, p. 3`):**
  - Core classes: `Student`, `Organizer`, `Event`, `Registration`, `AttendanceRecord`, `NotificationService`.
  - Notice Day 17's explicit modeling note (`p. 3`): *"Domain rules should determine whether Organizer is a subtype of User or a role associated with a User."* If a student club president can both organize Tech Fest and register as a participant in Coding Jam, **role association** wins over rigid inheritance!

### 7.3 Direct CaterPro (Case Study 130) Application

#### A. CaterPro Use-Case Diagram Analysis (`01_use_case_caterpro.png`)

![CaterPro Use Case Diagram](../01_project_deliverables/diagrams/01_use_case_caterpro.png)

*Figure 18.1: CaterPro Release 1 Use-Case Diagram ([01_use_case_caterpro.puml](../01_project_deliverables/diagrams/01_use_case_caterpro.puml)).*

1. **System Boundary (`CaterPro Release 1 — Internal Quotation & Booking System`):**
   - Strictly contains the **11 internal Release 1 use cases (`UC-01`–`UC-11`)**, mapping cleanly 1-to-1 with `FR-01`–`FR-11` (`01_SRS_CaterPro.md` §3.2).
   - Visually isolates **Deferred Scope — Release 2 (`DEC-02`)**: `Customer` (`Indirect in Rel 1; Portal Deferred +25d`) and `UC-EXT-01: Self-Service Online Customer Portal (Won't Have Rel 1)` sit completely **outside** the Release 1 system box.
2. **Actors (Exact Parity with SRS §2.3 & Activity Swimlanes):**
   - **`Owner / Manager`:** `UC-01` (Menu/Price Master Data), `UC-09` (Audit Trail & Alerts), `UC-10` (Price Override / Capacity Exception), `UC-11` (Calendar & Schedule Views).
   - **`Sales Staff`:** `UC-02` (Create Quotation), `UC-03` (Issue & Export PDF), `UC-04` (Availability Check), `UC-05` (Create Provisional/Confirmed Booking), `UC-06` (Reschedule/Cancel), `UC-07` (Record Payments), `UC-11` (View Calendar).
   - **`Kitchen Team Lead`:** `UC-04` (Check Availability), `UC-08` (Event Checklists), `UC-11` (Kitchen Team Schedule).
   - **`PDF & Notification Engine <<System>>`:** Secondary system actor triggered by `UC-03` (PDF generation) and `UC-09` (overdue/expiry alerts).
3. **Justified `<<include>>` & `<<extend>>` Links:**
   - `UC-02 ..> UC-04 <<include>>`: Advisory capacity check runs automatically during quoting.
   - `UC-03 ..> UC-02 <<include>>`: Issuing/exporting requires an existing quotation.
   - `UC-05 ..> UC-04 <<include>>`, `UC-05 ..> UC-07 <<include>>`, `UC-05 ..> UC-08 <<include>>`: Booking confirmation strictly requires team lock check (`UC-04`), `≥ 25%` advance verification (`UC-07`), and triggers checklist creation (`UC-08`).
   - `UC-10 ..> UC-02 <<extend>> [discount / override requested]` and `UC-10 ..> UC-05 <<extend>> [capacity exception]`: Only executes when exceptional Owner approval is requested.

#### B. CaterPro Domain & Service Class Diagram Analysis (`02_class_diagram_caterpro.png`)

![CaterPro Domain and Service Class Diagram](../01_project_deliverables/diagrams/02_class_diagram_caterpro.png)

*Figure 18.2: CaterPro 6-Module Domain & Service Class Diagram ([02_class_diagram_caterpro.puml](../01_project_deliverables/diagrams/02_class_diagram_caterpro.puml)).*

| Package / Module | Classes & Interfaces | Key Encapsulated Attributes & Operations | Critical Relationship & Design Rationale |
|---|---|---|---|
| **1. MasterData** | `MenuItem`, `MenuPackage`, `PriceSchedule`, `IPriceLookup <<interface>>`, `MasterDataService` | `PriceSchedule`: `- unitPrice`, `- effectiveFrom`, `- effectiveTo`, `+ getCurrentPrice()`, `+ updatePrice()` | `MenuPackage "0..*" o-- "1..*" MenuItem` (**Aggregation**: deleting a combo keeps individual dishes); `MasterDataService ..|> IPriceLookup` (realizes price contract). |
| **2. Quotation** | `Customer`, `Quotation`, `QuotationLineItem`, `QuotationService` | `Quotation`: `- status`, `- validUntil`, `+ issueQuote()`, `+ exportPDF()`; `QuotationLineItem`: `- unitPriceSnapshot`, `+ computeLineTotal()` | `Quotation "1" *-- "1..*" QuotationLineItem` (**Composition**: snapshot line items cannot exist outside their quote, preserving `NFR-01` immutability). |
| **3. Booking & Capacity** | `ICapacityQuery <<interface>>`, `KitchenTeam`, `CapacityAllocation`, `EventBooking`, `CapacityService`, `BookingService` | `KitchenTeam`: `+ supportsGuestCount()`; `CapacityAllocation`: `+ lock()`, `+ release()`; `CapacityService`: `+ validateRulesAndAllocate()` | `QuotationService ..> ICapacityQuery` (**Dependency**: read-only advisory query—zero shared tables or premature locking!); `EventBooking "0..1" --> "0..1" Quotation`. |
| **4. Payment** | `PaymentRecord`, `PaymentService` | `PaymentRecord`: `- amount`, `- referenceNo`, `- isAdvance`, `+ verifyMinimumAdvance(totalAmount)` | `EventBooking "1" *-- "0..*" PaymentRecord` (**Composition**: payments belong to one booking; `0..*` allows `Provisional` hold before payment arrives). |
| **5. Checklist** | `EventChecklist`, `ChecklistItem`, `ChecklistService` | `EventChecklist`: `+ generateFromBooking()`, `+ getCompletionPercent()`; `ChecklistItem`: `+ markComplete()` | `EventBooking "1" *-- "0..1" EventChecklist` and `EventChecklist "1" *-- "1..*" ChecklistItem` (**Composition**: prep checklist dies if parent booking disappears). |
| **6. Security & Audit** | `StaffUser`, `AuditLog` | `StaffUser`: `- role`, `+ hasPermission()`; `AuditLog`: `+ record()` | `StaffUser "1" -- "0..*" AuditLog`; `MasterDataService` & `BookingService` log immutable mutations (`NFR-06`). |

---

## 8. Comparisons, Advantages & Limitations

*(Level 4: Critical Analysis)*

### 8.1 Use-Case Diagram vs. Class Diagram

| Dimension | Use-Case Diagram (`Day 17 §4`) | Class Diagram (`Day 17 §5`) |
|---|---|---|
| **Primary Audience** | Business Sponsor (`Owner`), BA, Users (`Sales`, `Kitchen Lead`), QA | Software Architect, Backend/DB Developers, Integration Testers |
| **Core Focus** | **Scope, Actors, User Goals** (external view) | **Types, Data, Operations, Multiplicities** (internal static view) |
| **Does It Show Order / Loops?** | **No!** Only goal existence & include/extend dependencies | **No!** Shows structural rules, not runtime call sequence |
| **CaterPro Verification Role** | Proves Release 1 boundary excludes Customer Portal (`DEC-02`) | Proves `unitPriceSnapshot`, `ICapacityQuery`, and `CapacityAllocation` exist with exact method signatures |

### 8.2 Key Advantages & Limitations

| Advantages | Limitations |
|---|---|
| **Use Case:** Prevents scope creep visually by putting excluded portals outside the boundary rectangle (`UC-EXT-01`). | **Use Case:** Cannot depict UI navigation, edge validations (`20–1,000` guests), or database concurrency locks. |
| **Class:** Reveals cardinality bugs (`0..1` vs `1..*`) and coupling violations (`IPriceLookup`) *before* writing code or SQL schema. | **Class:** Cannot explain *when* `verifyMinimumAdvance()` runs relative to `validateRulesAndAllocate()`—you still need Sequence & State diagrams (`Chapter 19`). |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Reversing `<<extend>>` Arrows (`Day 17 §4`):**
   - *Trap:* Drawing `UC-02 (Create Quote) ┈┈<<extend>>┈┈> UC-10 (Owner Override)`. That falsely claims `UC-02` extends `UC-10`!
   - *Rule:* **`<<include>>`** points **Base → Included**; **`<<extend>>`** points **Extension → Base** (`UC-10 ┈┈> UC-02`).
2. **Putting Actors Inside the System Boundary (`Day 17 §4, p. 2`):**
   - *Trap:* Drawing `Sales Staff` or `PDF & Notification Engine` inside the big system box.
   - *Rule:* Actors are **always external** to the system boundary!
3. **Writing Use Cases Like Flowchart Steps (`Day 17 §11, p. 5`):**
   - *Trap:* Drawing `UC-01` → `UC-02` → `UC-03` arrows implying "do 1 then 2 then 3". Use Cases have no time arrows between them!
4. **Omitting Visibility (`+`/`-`) or Multiplicities (`1`, `0..*`) in Class Diagrams (`Day 17 §5, §11`):**
   - *Trap:* Leaving unlabeled solid lines between `Quotation` and `QuotationLineItem` (`Day 17 §11`: *"Forgetting multiplicity or leaving relationships ambiguous"*).
5. **Confusing Composition (`*--`) and Aggregation (`o--`):**
   - *Trap:* Making `MenuPackage *-- MenuItem` (Composition)—deleting one holiday package would erase `"Paneer Tikka"` from the entire catering catalog!
6. **Putting UI Screens (`QuoteFormPage`) Inside a Domain Class Diagram Without Purpose:**
   - Keep domain/service class diagrams focused on business entities, interfaces, and cohesive domain services (`QuotationService`, `CapacityService`); UI lifelines appear cleanly in Sequence Diagrams (`Chapter 19`).

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Interfaces on Class Diagrams Are the Architectural Shield:**
   Look at `IPriceLookup` and `ICapacityQuery` in CaterPro's Class Diagram (`02_class_diagram_caterpro.png`). Placing `<<interface>>` contracts directly in the Class Diagram operationalizes **Dependency Inversion & Low Data Coupling (`Chapter 15`)**. `QuotationService` depends *only* on `ICapacityQuery`—not on `CapacityService`'s concrete implementation or `CapacityAllocation` tables. If the catering company upgrades from 1 Large Kitchen Team to 2 Large Kitchen Teams in Release 2, `QuotationService` needs zero edits!
2. **Why Domain Entities Carry Behavior (`Rich Domain Model`) Instead of Dumb Bags of Getters:**
   Notice that `Quotation` carries `+ issueQuote()` and `+ calculateTotals()`, `PaymentRecord` carries `+ verifyMinimumAdvance()`, and `KitchenTeam` carries `+ supportsGuestCount()`. Putting domain invariants inside the domain classes alongside thin coordinating services prevents business rules from leaking into UI controllers (`Day 16 §8, p. 5`).
3. **Every Class Name and Method Signature Is a Contract for Sequence Diagrams:**
   In an examination viva, examiners often flip directly from your **Class Diagram** to your **Sequence Diagram** and point at a message arrow like `validateRulesAndAllocate()`. If that exact method name and parameter list don't exist in `CapacityService` on your Class Diagram, you lose marks for inconsistency (`Day 17 §11, p. 5`).

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Using the Day 30 4-Part Viva Defence Pattern)*

### Q1: *"Explain the difference between `<<include>>` and `<<extend>>` in your CaterPro Use-Case Diagram, and justify why `UC-05` uses `<<include>>` while `UC-10` uses `<<extend>>`."*
- **1. Define:** In UML Use-Case Diagrams (`Day 17 §4, p. 2`), `<<include>>` represents **mandatory, unconditionally reused behavior** invoked every time the base use case runs, whereas `<<extend>>` represents **optional or conditional behavior** triggered only under specific guard conditions.
- **2. Explain How:** `<<include>>` arrows point from Base → Included; `<<extend>>` arrows point from Extension → Base with an optional condition bracket `[...]`.
- **3. Apply to CaterPro:** Confirming a booking (`UC-05`) **always** must check capacity (`UC-04`), verify `≥ 25%` advance (`UC-07`), and auto-generate the checklist (`UC-08`)—so all three are `<<include>>`. By contrast, `UC-10` (*Approve Price Override or Capacity Exception*) happens *only* when a client asks for a special Owner discount or emergency short-notice slot—so `UC-10` `<<extend>>`s `UC-02` and `UC-05`.
- **4. Justify / Limitation:** Keeping overrides as `<<extend>>` avoids cluttering standard quotes with mandatory Owner approval bottlenecks; however, overusing `<<include>>/<<extend>>` creates unreadable spiderwebs (`Day 17 §4`), so we modeled only genuine mandatory invariants and conditional exceptions.
- **Examiner Follow-Up Trap:** *"Why isn't `Customer` connected to `UC-02` (Create Quotation) inside your Release 1 Use-Case Diagram?"* → Because `DEC-02` deferred the +25-day Customer Portal to Release 2 (`UC-EXT-01` outside boundary); in Release 1, `Sales Staff` directly interact with CaterPro on the customer's behalf.

### Q2: *"In CaterPro's Class Diagram, why is `Quotation *-- QuotationLineItem` a Composition while `MenuPackage o-- MenuItem` is an Aggregation? What breaks if you swap them?"*
- **1. Define:** **Composition (`*--`)** is a strong whole–part ownership where the part's lifecycle depends strictly on the whole; **Aggregation (`o--`)** is a weak whole–part grouping where parts exist independently (`Day 17 §2.5, p. 2`).
- **2. Explain How:** If a whole object in Composition is deleted, all its child parts must cascade-delete; in Aggregation, removing the container merely unlinks the references while keeping the parts intact.
- **3. Apply to CaterPro:** `QuotationLineItem` stores a frozen `unitPriceSnapshot` valid specifically for one `Quotation` (`FR-03`)—if Quote `#Q-105` is purged, its line items have zero standalone meaning (`1 *-- 1..*`). Conversely, `MenuPackage "Diwali Feast"` groups catalog dishes (`MenuItem`); retiring that package (`MenuPackage o-- MenuItem`) must leave `"Paneer Tikka"` untouched in the master catalog for other packages!
- **4. Justify / Trade-off:** Swapping them causes catastrophic bugs: making `MenuPackage *-- MenuItem` would accidentally wipe active dishes used in other menus when retiring one seasonal bundle, while downgrading `QuotationLineItem` risks orphaned line items floating without a parent header.

### Q3: *"Why is `EventBooking "1" -- "0..1" CapacityAllocation` set to `0..1` instead of `1`, and why does `EventBooking` have `0..*` `PaymentRecord`s if a 25% advance is mandatory?"*
- **1. Define:** UML **multiplicity** (`Day 17 §5, p. 3`) specifies the permissible minimum and maximum number of linked instances at *any* valid moment in an object's lifecycle.
- **2. Explain How:** Setting a lower bound of `1` means the link must exist from the very instant an object is created until deletion; setting `0..1` or `0..*` allows valid intermediate states before confirmation or after cancellation.
- **3. Apply to CaterPro:** First, a `Cancelled` or `Expired` `EventBooking` releases its `CapacityAllocation` (`FR-06`), leaving `0` active allocations while preserving booking history (`0..1`). Second, when a booking is first created in **`Provisional`** hold while awaiting customer deposit transfer, it temporarily holds **`0` `PaymentRecord`s** (`0..*`)—the `≥ 25%` requirement is enforced as a state-transition guard when confirming (`Provisional → Confirmed`), not at object birth.
- **4. Justify / Limitation:** Accurate `0..1` and `0..*` multiplicities allow clean historical audit retention (`NFR-06`) without deleting cancelled bookings; the trade-off is that `BookingService` and DB constraints must actively enforce the `≥ 25%` guard during confirmation rather than relying purely on a static `1..*` foreign key.

### Q4: *"Why did you include `IPriceLookup` and `ICapacityQuery` interfaces in the Class Diagram instead of letting `QuotationService` call `PriceSchedule` and `CapacityAllocation` directly?"*
- **1. Define:** An **Interface (`<<interface>>`)** declares a pure behavioral contract (method signatures without implementation) that decouples callers from concrete implementations (`Day 15 §7–11`, `Day 17 §5`).
- **2. Explain How:** By depending only on an abstract interface (`Dependency ..>`) rather than concrete repository/entity tables, the calling module relies solely on minimal DTOs (**Data Coupling**) and remains blind to internal database structures (**Information Hiding**).
- **3. Apply to CaterPro:** `QuotationService` calls `ICapacityQuery.checkAdvisoryAvailability(eventDate, guestCount)` to get an advisory status DTO without ever locking `CapacityAllocation` or reading `KitchenTeam` internals, and calls `IPriceLookup.fetchActivePrice(itemId, eventDate)` to get active master prices (`NFR-01`).
- **4. Justify / Trade-off:** Satisfies Case Study 130's explicit mandate to keep *quotation and capacity scheduling loosely coupled*; the small trade-off is slightly more initial interface boilerplate in design, which pays off immediately during unit testing (mocking `IPriceLookup`) and Release 2 scaling.

---

## 12. Chapter Summary & Quick Revision Notes

- **Use-Case Diagram (`Day 17 §4`):** External actors outside named system boundary rectangle + user goals inside.
  - `<<include>>`: Mandatory reuse (`Base ..> Included`).
  - `<<extend>>`: Conditional/optional plug-in (`Extension ..> Base [condition]`).
  - Never treat Use Cases as a sequential flowchart!
- **Class Diagram (`Day 17 §5`):** Static blueprint with 3 compartments (`Name`, `Attributes`, `Operations`).
  - Visibilities: `+` public, `-` private, `#` protected.
  - Multiplicities: `1` (exact), `0..1` (optional), `0..*` (zero or many), `1..*` (at least one).
- **CaterPro Consistency Check:**
  - `01_use_case_caterpro.png`: `Owner / Manager`, `Sales Staff`, `Kitchen Team Lead`, `PDF & Notification Engine <<System>>` (plus deferred `Customer` / `UC-EXT-01` outside Rel 1).
  - `02_class_diagram_caterpro.png`: 6 packages, `MenuPackage o-- MenuItem` (Aggregation), `Quotation *-- QuotationLineItem` (Composition), `IPriceLookup` & `ICapacityQuery` (Loose Coupling).

---

## 13. Practice Questions with Full Solutions

### Question 1 (Use-Case Arrow Direction — Beginner)
In an online flight booking system:
1. Every time a passenger executes `Book Flight`, the system must run `Calculate Fare & Taxes`.
2. Only if the passenger enters a loyalty coupon code does `Apply Frequent Flyer Discount` execute during `Book Flight`.
Draw/specify the exact UML relationships (`<<include>>` or `<<extend>>`) and arrow directions.

**Solution:**
1. `Book Flight ┈┈<<include>>┈┈> Calculate Fare & Taxes` (mandatory behavior; arrow from Base → Included).
2. `Apply Frequent Flyer Discount ┈┈<<extend>>┈┈> Book Flight` `[loyalty coupon entered]` (optional conditional behavior; arrow from Extension → Base).

### Question 2 (Class Diagram Design — Intermediate)
Design a UML Class Box for CaterPro's `PriceSchedule` class (`Day 17 §5` syntax) showing private attributes (`priceId`, `targetId`, `unitPrice`, `effectiveFrom`, `effectiveTo`) and two public operations (`getCurrentPrice` and `updatePrice`), and state the exact relationship & multiplicity between `MenuItem` and `PriceSchedule`.

**Solution:**
```text
+-------------------------------------------------------------------+
|                           PriceSchedule                           |
+-------------------------------------------------------------------+
| - priceId : String                                                |
| - targetId : String                                               |
| - unitPrice : Decimal                                             |
| - effectiveFrom : Date                                            |
| - effectiveTo : Date                                              |
+-------------------------------------------------------------------+
| + getCurrentPrice(targetId : String, onDate : Date) : Decimal     |
| + updatePrice(newPrice : Decimal, effectiveFrom : Date,           |
|               ownerId : String) : void                            |
+-------------------------------------------------------------------+
```
- **Relationship & Multiplicity:** `MenuItem "1" ─── "1..*" PriceSchedule : priced by` (every menu item must have at least `1` price schedule, and over time accumulates multiple versioned historical/future schedules).

### Question 3 (Viva Stress Test — Advanced)
Suppose a junior developer proposes changing `Quotation "1" *-- "1..*" QuotationLineItem` in CaterPro so that `QuotationLineItem` stores only `menuItemId` and looks up `PriceSchedule.unitPrice` dynamically whenever a PDF is printed, deleting `- unitPriceSnapshot`. Identify which **SRS NFR** and **Business Rule** this breaks!

**Solution:**
- **Broken Requirement:** **`FR-03`** (*Quotation Price-Snapshot Locking*) & **`BR-04`** (*Quotation Snapshot Immutability*) & **`NFR-01`** (*Price Accuracy*).
- **Real-World Failure:** If Sales Staff issues a `₹650/plate` quote to a wedding client on Monday (`validUntil = next Monday`), and the Owner raises the master paneer price to `₹720/plate` on Wednesday, re-printing the issued quote on Thursday would suddenly display `₹720/plate`—breaking customer trust and violating the 7-day frozen quote contract! Storing `- unitPriceSnapshot : Decimal` directly inside `QuotationLineItem` prevents historical drift while letting new draft quotes pick up `₹720`.

---

## 14. Source Traceability Log

| Concept / Fact in Chapter 18 | Source Classification | Exact Reference |
|---|---|---|
| Use-Case Diagram purpose, CEMS actors/use cases, `<<include>>`, `<<extend>>`, System Boundary rules | `[College-Sourced]` | `Day_17_Object_Oriented_Design_and_UML_Diagrams_Student_Book.pdf`, §4, p. 2 |
| Class Diagram 3 compartments (`Event` sketch), `+`/`-`/`#` visibilities, Multiplicity table (`1`, `0..1`, `0..*`, `1..*`), CEMS classes, role vs. subtype note | `[College-Sourced]` | `Day_17_Object_Oriented_Design_and_UML_Diagrams_Student_Book.pdf`, §5, p. 3 |
| Design error cautions (Use case as flow, forgetting multiplicity, SRS consistency) | `[College-Sourced]` | `Day_17_Object_Oriented_Design_and_UML_Diagrams_Student_Book.pdf`, §11, p. 5 |
| University Library homework problem expanded into worked example | `[College-Sourced]` + `[Supplementary SE Standard]` | `Day_17` §15 Q1–Q2, p. 6 (extended solution authored for student practice) |
| Restaurant menu/recipe analogy & Flight Booking practice question | `[Supplementary SE Standard]` | Pedagogical examples authored per `AGENTS.md` §7 |
| CaterPro Use-Case Diagram (`UC-01`–`UC-11`, `UC-EXT-01`), Class Diagram (`6` packages, `IPriceLookup`, `ICapacityQuery`), & `DEC-02` | `[CaterPro Case Artefact]` | [02_UML_and_Design_Package.md](../01_project_deliverables/02_UML_and_Design_Package.md) (§2–3, §9) · [01_use_case_caterpro.puml](../01_project_deliverables/diagrams/01_use_case_caterpro.puml) · [02_class_diagram_caterpro.puml](../01_project_deliverables/diagrams/02_class_diagram_caterpro.puml) |
