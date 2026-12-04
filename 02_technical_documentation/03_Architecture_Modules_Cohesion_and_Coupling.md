# 03 — Software Architecture, Modules, Cohesion & Coupling

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Deliverables:** [02_UML_and_Design_Package.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/02_UML_and_Design_Package.md) | [07_architecture_layered_caterpro.svg](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/diagrams/07_architecture_layered_caterpro.svg)

---

## 1. Beginner Analogy — Why Architecture Matters

Think of a restaurant kitchen and dining room:
- Customers sit in the **Dining Room** (**Presentation Layer / Browser UI**). They do not walk behind the stove to change ingredient prices or grab pots.
- Waiters (**API Gateway & Controllers**) carry orders cleanly after checking permissions.
- Inside the kitchen, stations are split into **Pricing/Menu Pantry** (`MasterData`), **Order Desk** (`Quotation`), **Station Scheduler** (`BookingCapacity`), **Cashier** (`Payment`), and **Prep Station** (`Checklist`).
- All records sit safely in one locked **Ledger Vault** (**ACID Relational Database**).

---

## 2. Why Layered Client–Server Architecture Fits CaterPro (`DEC-06`)

1. **Multi-User Consistency:** Unlike a single-PC desktop file or paper diary, a central server ensures Sales Staff at Desk A and Desk B immediately see the same live prices and team locks (`NFR-01`, `NFR-05`).
2. **Server-Side Security & Locking:** As taught in College Notes Day 16 (p. 2) and Day 28 (p. 2), **never rely on disabling a browser button to prevent double-booking**. Two browsers clicking "Confirm" simultaneously will both bypass UI checks; only server-side database locks guarantee `0` clashes (`NFR-05`).
3. **Avoids Microservices Over-Engineering:** Splitting a 32-day internal catering app for one company into 6 separate networked microservices would add distributed transaction failures, DevOps overhead, and latency without benefit (Day 16 §8, p. 5). A **Modular Monolith (Layered Client–Server)** delivers clean boundaries *inside* one deployable server.

---

## 3. Responsibilities of Every Module

| Module | Owned Classes | Core Responsibility |
|---|---|---|
| **1. MasterData** | `MenuItem`, `MenuPackage`, `PriceSchedule`, `MasterDataService` | Authoritative catalog & time-bounded active prices (`IPriceLookup`). |
| **2. Quotation** | `Customer`, `Quotation`, `QuotationLineItem`, `QuotationService` | Draft quotes, fetch active rates, compute totals, freeze snapshots on issue, export PDF. |
| **3. Booking & Capacity** | `KitchenTeam`, `CapacityAllocation`, `EventBooking`, `CapacityService`, `BookingService` | Guest/date validation, tier matching (`Standard` vs `Large`), atomic DB locking, booking state lifecycle. |
| **4. Payment** | `PaymentRecord`, `PaymentService` | Record deposits, enforce `≥25%` confirmation threshold, deduplicate receipt refs, compute `balanceDue`. |
| **5. Checklist** | `EventChecklist`, `ChecklistItem`, `ChecklistService` | Auto-generate tier/menu prep tasks upon confirmation; track kitchen task completion. |
| **6. Security & Audit** | `StaffUser`, `AuditLog` | Enforce RBAC (`OWNER`, `SALES`, `KITCHEN_LEAD`) and record immutable audit trails. |

---

## 4. Deep Dive: Cohesion & Coupling Explained Clearly (`Day 15`)

### 4.1 Cohesion = "How Tightly Focused Is One Module Internally?"
On Day 15's 7-level scale (from worst **Coincidental** → **Logical** → **Temporal** → **Procedural** → **Communicational** → **Sequential** → best **Functional**):
- **Bad Design (Low Cohesion):** A single giant `CateringManager` class that calculates dish GST, checks kitchen shift overlaps, formats PDFs, and saves bank references. Any change to GST breaks kitchen scheduling!
- **CaterPro Design (`Functional Cohesion`):** Every module does **one cohesive job**. `CapacityService` *only* evaluates dates, guest tiers, and team allocations; `QuotationService` *only* manages menu quotations.

### 4.2 Coupling = "How Dependent Are Two Modules on Each Other's Secrets?"
On Day 15's 7-level scale (from worst **Content** → **Common** → **External** → **Control** → **Stamp** → **Data** → best **Message**):
- **Why Quotation and Capacity MUST Be Loosely Coupled:**
  Suppose tomorrow the owner hires a **second Large Kitchen Team**, or changes the wedding threshold from `150` to `200` guests. If `QuotationService` directly queried `CapacityAllocation` tables (`Content`/`Common` coupling) or passed entire `EventBooking` objects (`Stamp` coupling), editing kitchen rules could crash quotation PDF generation!
- **How CaterPro Achieves Data / Message Coupling (`Level 6–7`, Best Practice):**
  1. `QuotationService` talks to `CapacityService` **only** via the narrow `ICapacityQuery` interface (`checkAdvisoryAvailability(eventDate, guestCount)`).
  2. Only two primitives (`eventDate`, `guestCount`) go in, and a tiny read-only summary (`AvailabilityStatusDTO`) comes back (**Data Coupling**, zero **Stamp Coupling**).
  3. `QuotationService` **never writes locks** to `CapacityAllocation` and holds **no dependency** on `KitchenTeam` internals. Locking lives strictly inside `BookingService → CapacityService.validateRulesAndAllocate()`.

