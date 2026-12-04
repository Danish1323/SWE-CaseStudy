# 04 — Master UML Walkthrough: Every Diagram, Symbol & Interaction

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Deliverables:** [02_UML_and_Design_Package.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/02_UML_and_Design_Package.md)

---

## 1. Why Multiple UML Diagrams Are Needed (And Not Just One)

A house needs an electrical plan, a floor plan, a plumbing diagram, and an elevation view because no single drawing shows everything cleanly. Similarly, UML splits system views into **Structural Diagrams** (*what parts exist*) and **Behavioral Diagrams** (*what happens over time*) (Day 17 §3, p. 2):

| Diagram | Family | Core Question Answered in CaterPro |
|---|---|---|
| **1. Use-Case Diagram** | Behavioral (Scope) | *Who uses CaterPro Release 1, what are their goals, and what is excluded (Portal)?* |
| **2. Class Diagram** | Structural | *What domain data, operations, visibilities, and ownership rules exist?* |
| **3. Sequence Diagrams (×2)** | Behavioral | *In what exact time order do objects message each other during quoting & confirming?* |
| **4. Activity Diagram** | Behavioral | *What end-to-end steps, swimlane handoffs, decisions, and parallel forks happen?* |
| **5. State-Machine Diagram** | Behavioral | *How does a single `EventBooking` move legally from `Quoted` to `Completed` or `Cancelled`?* |
| **6. Architecture Diagram** | Structural/Deployment | *How do browser clients, API filters, domain modules, and the ACID database connect?* |

---

## 2. Symbol-by-Symbol Guide to Reading CaterPro Diagrams

### 2.1 Use-Case Diagram Symbols (`01_use_case_caterpro`)
- **Stick Figure (Actor):** External role interacting with the system (`Owner / Manager`, `Sales Staff`, `Kitchen Team Lead`, `PDF & Notification Engine <<System>>`). Always placed **outside** the rectangle.
- **Large Rectangle (System Boundary):** Defines what software belongs to Release 1 (`CaterPro Release 1`). Notice `Customer` + `UC-EXT-01` sit **outside** in a dashed Deferred Scope box (`DEC-02`)—proving visually why Customer Portal isn't in Release 1!
- **Oval (Use Case):** A user-level goal (`UC-02: Create Menu-Based Quotation`).
- **Dashed Arrow `<<include>>`:** Mandatory sub-behavior always executed (`UC-05 Confirm Booking` always includes `UC-04 Capacity Lock` and `UC-07 Advance Check`).
- **Dashed Arrow `<<extend>>`:** Optional behavior triggered only under a condition (`UC-10 Approve Override` extends `UC-02` only `[if discount/override requested]`).

### 2.2 Class Diagram Symbols (`02_class_diagram_caterpro`)
- **3-Compartment Box:** Top = Class Name; Middle = Attributes (`-` private, `#` protected, `+` public); Bottom = Operations (`+ confirmBooking(): void`).
- **Composition (Filled Diamond `*--`):** Strong lifecycle ownership. `Quotation 1 *-- 1..* QuotationLineItem` means line items have **no independent existence**—deleting a draft quote deletes its line items. Same for `EventBooking *-- PaymentRecord` and `EventChecklist *-- ChecklistItem`.
- **Aggregation (Hollow Diamond `o--`):** Weak whole–part sharing. `MenuPackage 0..* o-- 1..* MenuItem` means deleting a holiday package does **not** delete individual dishes like `Paneer Tikka` from the master catalog!
- **Interface Realization (`..|>`):** `CapacityService ..|> ICapacityQuery` means `CapacityService` promises to provide `checkAdvisoryAvailability()`.
- **Dependency (`..>`):** Dashed arrow meaning *"uses via contract"*. `QuotationService ..> ICapacityQuery` proves loose coupling.
- **Multiplicity (`1`, `0..1`, `0..*`, `1..*`):** Exact count rules—e.g., `EventBooking 1 -- 0..1 CapacityAllocation` shows a `Quoted` booking has `0` allocations while a `Provisional`/`Confirmed` booking holds `1` allocation.

### 2.3 Sequence Diagram Symbols (`03` & `04`)
- **Boxes across top + Dashed vertical lines (Lifelines):** Participants existing over time (top → bottom).
- **Solid Arrow (`->`):** Method call (`BSvc -> CapSvc : validateRulesAndAllocate(...)`); **Dashed Arrow (`-->`):** Return response.
- **`alt` Frame (Alternative):** Mutually exclusive `if/else` paths (`[Advance < 25%]` vs. `[Advance >= 25%]`, and `[Team Locked]` vs. `[Team Free]`). External examiners look for `alt` failure paths!
- **`loop` Frame:** Repeated steps (`for each selected item in selections`, fetch active price).
- **`opt` Frame:** Optional block (`Sales Staff chooses to Issue & Export`).
- **Lifeline `create` Box:** Dynamically instantiating a new `Quotation`, `PaymentRecord`, or `CapacityAllocation` object mid-flow.

### 2.4 Activity & State-Machine Symbols (`05` & `06`)
- **Swimlanes (`05`):** Vertical lanes assigning every action cleanly to `Sales Staff`, `CaterPro System`, `Owner / Manager`, or `Kitchen Team Lead`.
- **Decision Diamond + `[Guard]`:** Branching point where mutually exclusive conditions (`[yes]` / `[no]`) prevent dead-end ambiguity.
- **Thick Horizontal Bars (`fork` / `join`):** Parallel actions firing together upon booking confirmation (record payment + generate checklist + write audit log).
- **State Rounded Rectangles (`06`):** `Quoted`, `Provisional`, `Confirmed`, `InPreparation`, `Completed`, `Cancelled`, `Expired`, labeled with `trigger(event) [guard] / action` transitions showing exactly where capacity locks start and release.

---

## 3. Why Cross-Diagram Consistency Is Crucial for Viva

If a Sequence Diagram calls `lockTeam(date)` while the Class Diagram names the method `validateRulesAndAllocate()`, an external examiner immediately flags a design defect! Every actor, class name, operation signature, and booking state in CaterPro was cross-verified across all 7 diagrams (`02_UML_and_Design_Package.md` §9).
