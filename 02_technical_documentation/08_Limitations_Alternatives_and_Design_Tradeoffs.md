# 08 — System Limitations, Considered Alternatives & Design Trade-offs

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Artefacts:** [DECISION_LOG.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/DECISION_LOG.md) | [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md)

---

## 1. Honest Limitations of CaterPro Release 1

External examiners appreciate engineers who state limitations candidly (`Day 30 §5`):
1. **No Customer Self-Service Portal in Release 1 (`DEC-02`):** Customers rely on Sales Staff to generate and send PDF quotes.
2. **No Automated Payment Gateway / Bank Reconciliation:** Sales Staff manually log advance/balance receipts (`PaymentRecord`), relying on uniqueness checks (`TC-FR07-03`) and `AuditLog` rather than live UPI/bank webhooks.
3. **No Ingredient-Level Inventory or Supplier Procurement:** `EventChecklist` tracks task readiness (`FR-08`) rather than raw pantry stock levels.
4. **Parameter Assumptions Requiring Business Sign-Off (`ASM-02`–`ASM-04`):** Guest tiers (`20–149` / `150–1,000`), date lead (`3–365d`), and advance threshold (`≥25%`) are reasoned assumptions replacing unstated case-study numbers.
5. **Pre-Implementation Status (`DEC-01`):** No live software exists yet; QA metrics (`2.25/KLOC`, `90.0% DRE`) and load SLAs (`NFR-04`) await real execution during Activities `C–G`.

---

## 2. Major Alternatives Considered & Engineering Trade-offs

| Decision Area | Chosen Option | Alternatives Rejected | Why Chosen Option Won (Trade-off Analysis) |
|---|---|---|---|
| **Architecture (`DEC-06`)** | Modular Layered Client–Server Web App | (a) Desktop single-PC app; (b) 6-service Microservices | Desktop fails concurrent locking across multiple staff; Microservices over-complicates a 32-day single-company project (`Day 16 p. 5`). |
| **Quotation–Capacity Coupling** | Narrow Read-Only `ICapacityQuery` DTO | (a) Direct shared DB queries; (b) Locking team during quoting | Shared queries cause Common/Content coupling; locking on draft quotes starves real customers (`Day 15`). |
| **Customer Portal (`DEC-02`)** | Defer +25d to Release 2 (`Won't Have`) | (a) Include in Rel 1 (57+ days); (b) Read-only portal in Rel 1 | Release 1 solves internal pricing (`₹9.72L/yr`) & double-bookings immediately in 32 days without exposing unverified rates online. |
| **SDLC Approach (`Day 3–7`)** | Plan-driven 32d CPM baseline + Incremental Release 1/2 + UI Mockup Validation | Pure Big-Bang Waterfall (with Portal) or Pure Unplanned Ad-Hoc | Fixed dependencies (`B→C`, `D→E/F`) fit CPM tracking, while Release 1→2 staging captures Incremental benefits (`Day 4`) and UI prototyping mitigates `R-02` (`Day 6`). |
| **Risk Scoring (`DEC-04`)** | `1–5 × 1–5` Numerical Scale (`Day 29`) | Qualitative `Low/Med/High` only (`Day 5`) | Case Study requires numerical `probability × impact` exposure ranking (`1–25`) for Top-3 RMMM selection. |
