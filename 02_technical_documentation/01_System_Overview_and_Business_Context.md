# 01 — CaterPro System Overview & Business Context

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Target Audience:** Zero prior Software Engineering knowledge → External Viva Readiness  
**Related Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) | [04_Business_Case_and_Scope_Decision.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/04_Business_Case_and_Scope_Decision.md)

---

## Level 1: Absolute Beginner Explanation — What Is CaterPro?

Imagine running a busy catering business that cooks and serves food for **600 events every year**—ranging from 30-person corporate office lunches to 800-person weddings. Right now, your office runs on three disconnected habits:
1. Salespeople copy and paste old **Microsoft Word files** to make price quotes. Because ingredient prices change every few months, 18 out of every 100 quotes accidentally use old prices, costing the business roughly **₹9,000 per mistaken event** (**₹9,72,000 lost every year**).
2. Bookings are written inside a **paper diary**. When two salespeople flip different pages or forget to call the kitchen, they accidentally promise the company's **only Large Kitchen Team** to two big weddings on the same day—this happened **twice last year**.
3. Advance payments and event cooking checklists live in scattered notes and memory.

**CaterPro (Release 1)** is an internal software system designed specifically to replace those Word files, scattered price sheets, and paper diaries with **one shared digital brain** used by the Owner, Sales Staff, and Kitchen Team Lead.

---

## Level 2: Foundational Understanding — How the Proposed System Works

Rather than trying to replace everything in the catering company overnight, CaterPro focuses cleanly on **five connected operational workflows**:

1. **Single Authoritative Menu & Price Catalog (`MasterData`):** Only the Owner/Manager edits dish prices (`MenuItem`, `MenuPackage`, `PriceSchedule`). Every price change gets a timestamp and an audit record.
2. **Error-Proof Menu Quotations (`Quotation`):** When a customer calls, Sales Staff pick the dishes/packages and enter guest count + event date. CaterPro automatically pulls today's active master prices, computes GST and totals in under 2 seconds, checks *advisory* kitchen availability, freezes a 7-day price snapshot when issued, and exports a clean PDF quote to send to the client.
3. **Double-Booking-Proof Reservations (`BookingCapacity`):** When a client wants to book, CaterPro checks guest count (`20–149` = 1 of 2 Standard Teams; `150–1,000` = the single Large Kitchen Team) and lead time (`3–365` days). Converting a quote into a **Confirmed** booking triggers a server-side database lock—making it mathematically impossible for two salespeople to book the sole Large Kitchen Team on the same date.
4. **Deposit Discipline (`Payment`):** Sales Staff log advance and balance payments. CaterPro refuses to confirm a booking until cumulative verified advance payments reach at least **25%** of the quoted total.
5. **Kitchen Readiness (`Checklist`):** The moment a booking turns `Confirmed`, CaterPro automatically creates a customized preparation checklist for the Kitchen Team Lead so nothing is forgotten before event day.

---

## Level 3: Engineering Context — Why Documentation First (No Live App Yet)?

A common beginner assumption is that *"Software Engineering means opening an editor and writing code immediately."* In reality (`AGENTS.md` §3, College Notes Day 1 §2–3 & Day 15 §3):
- Writing code before agreeing on requirements, price-locking rules, kitchen-capacity thresholds, and concurrency design produces the exact **Software Crisis** failures CaterPro is meant to solve.
- Case Study 130 is specifically an **engineering design, planning, quality assurance, and project management assignment**. All diagrams, requirements, schedules, and tests specify **one unified system** so any development team picking up this blueprint can implement it unambiguously within the 32-day schedule.

---

## Level 4: Real-World Analogy — Airline Ticketing vs. Catering

Think of **CaterPro** like an airline booking desk before public websites existed:
- Travel agents (**Sales Staff**) look up live fares controlled by airline pricing (**Master Data**) rather than typing prices from last year's printed brochure (**Word templates**).
- Before issuing a confirmed ticket (**Confirmed Booking**), the airline's central reservation server (**CapacityService**) locks seat `14A` on Flight 202 (**Large Kitchen Team on Feb 14**) inside an atomic transaction so two agents clicking "Confirm" at the exact same millisecond cannot sell the same seat twice.
- Only after internal agent ticketing works reliably does the airline open a public passenger web portal (**Customer Portal — Release 2**).

---

## Level 5: Viva Defence Takeaways

- **If asked "What problem does CaterPro solve?":** Cite BOTH quantified and unquantified pains from `SWE PS 1.png`: (1) `18%` outdated Word quotes across `600` events (`₹9,72,000/yr` estimated loss), (2) `2` double-bookings of the sole Large Kitchen Team from paper diaries, plus missing advance tracking and manual checklists.
- **If asked "Why isn't there working React/Python code?":** Point to `DEC-01` and `AGENTS.md` §3—Case Study 130 mandates a documentation-first engineering package (SRS, UML, CPM, Business Case, QA Plan, Risk/RMMM), and fabricating execution results without code is strictly prohibited.
