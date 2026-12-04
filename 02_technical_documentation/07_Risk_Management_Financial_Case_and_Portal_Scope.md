# 07 — Risk Management, Financial Business Case & Portal Scope

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Deliverables:** [04_Business_Case_and_Scope_Decision.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/04_Business_Case_and_Scope_Decision.md) | [06_Risk_Register_and_Closure_Note.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/06_Risk_Register_and_Closure_Note.md)

---

## 1. Risk Management vs. Issue Tracking

A frequent exam mistake is mixing future **Risks** with already-happened **Issues** (`Day 23 §8`, `Day 29 §6`, `SWE PS 2.png`):
- **Issue (`ISS-01`–`ISS-04`):** Has *already occurred* (e.g., last year's 18% Word quote losses and 2 Large Team double-bookings; Day 2 Owner-vs-Staff portal conflict). Needs immediate resolution/remediation.
- **Risk (`R-01`–`R-10`):** Might happen *in the future* (`Cause → Uncertain Event → Effect`), scored qualitatively using Day 29's `Probability (1–5) × Impact (1–5) = Exposure (1–25)`.

### Why Top-3 RMMM Focuses on `R-01 (20)`, `R-02 (16)`, and `R-03 (15)`
1. **`R-01` Master-Data Delays (`4 × 5 = 20`):** Directly sits on **Critical Path 1 (`B`)**—every late day in menu cleanup delays Go-Live.
2. **`R-02` Staff Resistance (`4 × 4 = 16`):** Even perfect software yields zero ROI if staff keep using legacy Word templates (`ISS-01`) and diaries (`ISS-02`).
3. **`R-03` Capacity Logic / Concurrency Bug (`3 × 5 = 15`):** Highest-impact technical flaw—a single double-booking destroys customer trust (`NFR-05`).

Each receives a **Mitigation** plan (reduce chance/impact beforehand), **Monitoring** trigger (early-warning threshold like `<50%` catalog verified by Day 8), and **Management/Contingency** fallback (phased top-20 package launch or temporary Owner verification).

---

## 2. How the Financial Business Case (`₹9,72,000/yr`) Was Built

- **Formula:** $600\text{ events} \times 18\%\text{ error rate} = 108\text{ affected quotes} \times ₹9,000\text{ avg loss} = \mathbf{₹9,72,000/\text{year}}$ (`₹81,000/month`).
- **Why It Is an Estimate, Not a Guarantee:** `600` is approximate (*"about 600"*); `₹9,000` is an average hiding huge variance between 30-guest lunches and 800-guest weddings; conversion rates vary; and software only stops stale quotes if staff actually use it and keep `PriceSchedule` updated. Furthermore, **no implementation cost or fake ROI% is invented** because Case Study 130 omitted budget figures (`AGENTS.md` §5.D).

---

## 3. Why the Customer Portal (+25 Days) Was Deferred (`DEC-02`)

1. **Internal Pain First:** Online customers logging into a portal wouldn't stop internal sales staff from mispricing Word quotes or double-booking diaries.
2. **Schedule Protection:** Adding `+25` development days (+QA/security overhead) stretches a **32-day** internal cure into **57+ working days** (+78%), forfeiting ~`₹81,000/month` in avoidable losses while risking another Large Team double-booking.
3. **Staff Adoption & Security:** Release 1 establishes clean master pricing, ACID locking, and staff confidence; Release 2 then attaches the Customer Portal cleanly onto our existing layered API gateway (`07_architecture_layered_caterpro`).
