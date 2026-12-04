# Chapter 26: Project Risk Management, P×I Scoring, RMMM Plans, and Issue Logs

**Syllabus Module:** Module V — Software Project Management (`5.8 Risk Management`)  
**Primary College Sources:** `Day_23_COCOMO_Effort_Estimation_and_Project_Risk_Management_Student_Book.pdf` (§8–10, pp. 3–4) + `Day_29_Project_Review_Quality_Audit_Risk_Review_Final_Demonstration_Student_Book.pdf` (§6 Risk Review, p. 3)  
**Related CaterPro Deliverables:** [06_Risk_Register_and_Closure_Note.md](../01_project_deliverables/06_Risk_Register_and_Closure_Note.md) | [Risk_and_Issue_Register.xlsx](../01_project_deliverables/tables/Risk_and_Issue_Register.xlsx) | [10_risk_pi_heatmap.svg](../01_project_deliverables/diagrams/10_risk_pi_heatmap.svg) | [DECISION_LOG.md](../DECISION_LOG.md) (`DEC-04`)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. Distinguish sharply between a **Project Risk** (uncertain future event) and an **Issue** (already-occurred current problem) and explain why they require **separate logs**.
2. Formulate clear, actionable risk statements using the **`Cause → Uncertain Event → Effect`** structure.
3. Score and rank risks using a **`1–5` Probability × `1–5` Impact** exposure matrix while explaining why numeric risk scores are **prioritization aids rather than exact predictions**.
4. Differentiate **Mitigation** (proactive probability/impact reduction) from **Contingency** (pre-planned fallback if the risk triggers) and apply the four response strategies: **Avoid**, **Mitigate**, **Transfer/Share**, and **Accept**.
5. Construct structured **RMMM (Risk Mitigation, Monitoring, and Management)** plans for highest-exposure risks (`R-01 = 20`, `R-02 = 16`, `R-03 = 15` in CaterPro).
6. Audit and defend CaterPro's complete 10-risk register (`R-01`–`R-10`) alongside its separate 4-item Issue Log (`ISS-01`–`ISS-04`).

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **Spiral Model Risk-Driven Thinking** ([Chapter 5](05_spiral_model.md)): How early risk identification protects software projects before heavy investment.
- **CPM Critical Paths & Float** ([Chapter 24](24_pert_cpm_and_critical_path_analysis.md)): Why risks sitting on zero-float critical tasks (`Master Data B` on `CP-1`) carry catastrophic schedule impact.
- **Software Testing & Concurrency** ([Chapter 21](21_black_box_white_box_and_test_design.md)): How BVA and concurrency testing serve as risk mitigations (`R-03`).

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner)*

Imagine preparing for an outdoor college concert tomorrow evening:

1. **What Is a Risk?** Looking at weather radar, you see a **40% chance of heavy rain tomorrow night**. It hasn't rained yet—it *might* happen, and if it does, expensive microphones could short-circuit. That is a **Risk** (uncertain future trouble).
   - **Avoid:** Move the entire concert into the indoor auditorium today so rain cannot touch it.
   - **Mitigate:** Rent waterproof canopies and raise electrical cables off the ground *before* the show so rain causes minimal harm.
   - **Transfer:** Buy event rain-cancellation insurance so an insurer absorbs financial loss.
   - **Accept (with Contingency):** Keep the concert outdoors, watch radar hourly (**Monitoring**), and stage plastic tarps + backup hall keys ready to deploy within 5 minutes if drops start falling (**Contingency Plan**).
2. **What Is an Issue?** You walk onto the field right now and notice **the main power generator just died and smokes heavily!** That is NOT a future probability—it is happening **right now** (`Probability = 100%`). You don't put a smoking generator on a "maybe next week" risk sheet; you write it on an **Issue Log** and send someone to replace it immediately!

Keeping **future uncertain Risks** separate from **already-broken Issues** ensures teams neither panic over hypothetical clouds nor ignore a generator already on fire.

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

- **Project Risk (Day 23 §8, p. 3; Day 29 §6, p. 3):** An uncertain future event or condition that, if it occurs, can positively or negatively affect project objectives (scope, schedule, cost, quality).
- **Project Issue (Day 23 §8, p. 3; Day 29 §6, p. 3):** A problem, conflict, or failure that **has already occurred** (or is currently happening) and requires immediate corrective management.
- **Probability ($P$):** Likelihood that the risk event will occur (qualitative `Low/Med/High` or numeric `1–5` scale per Day 29 §6).
- **Impact ($I$):** Severity of consequences on project objectives if the risk occurs (`1–5` scale).
- **Risk Exposure (`Score`) (`SWE PS 2.png`; Day 29 §6, p. 3):** $\text{Exposure} = \text{Probability} \times \text{Impact}$, used to rank risks for focused attention.
- **Mitigation (Day 23 §8, p. 3):** Proactive action taken *before* a risk triggers to reduce its probability of occurring or shrink its potential damage.
- **Contingency Plan (Day 23 §8, p. 3):** Pre-planned fallback steps executed **only if** the risk actually occurs.
- **Risk Owner (Day 23 §13, p. 5):** Specific named role accountable for tracking early warnings and executing preventive/contingency actions.
- **RMMM Plan (`[Supplementary SE Standard — Pressman]`):** Structured **Risk Mitigation, Monitoring, and Management** plan required by `SWE PS 2.png` for the highest-ranked project risks, specifying preventive steps (**Mitigation**), early warning triggers (**Monitoring**), and crisis response (**Management/Contingency**).

### What Core Problem Does Risk Management Solve?
Without systematic risk management:
1. Teams discover fatal blockers (like missing menu master data or staff refusing new software) *after* launch fails instead of acting weeks earlier.
2. Teams confuse "writing a risk down" with actually fixing it—never checking whether preventive steps happened (Day 29 §6, p. 3).
3. Mixing historical emergencies with future possibilities hides active defects inside hypothetical risk tables (`SWE PS 2.png`).

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 Writing Crisp Risk Statements: `Cause → Uncertain Event → Effect` (Day 23 §9, p. 3)
Vague single-word entries like *"Data risk"* or *"People risk"* are useless because nobody knows what to prevent or monitor. Day 23 Step 2 requires writing every risk as a three-part causal chain:

$$\text{Cause (Present Fact)} \longrightarrow \text{Uncertain Event (May Happen)} \longrightarrow \text{Effect (Objective Hurt)}$$

- **CEMS Example (Day 23 p. 3):** *"Because the event notification provider has a rate limit (**Cause**), confirmation emails may be delayed during a registration spike (**Uncertain Event**), causing students to be unsure whether their registrations succeeded (**Effect**)."*
- **CaterPro Example (`R-01`):** *"Scattered legacy Word/Excel price lists (**Cause**) may cause Activity B (`Price and menu master data`) to exceed its 8-day allowance (**Uncertain Event**), slipping Critical Path 1 (`CP-1`), delaying `C`, `G`, and Day 32 Go-Live (**Effect**)."*

### 5.2 The 7-Step Risk Management Process (Day 23 §9, p. 3)
1. **Identify risks** across requirements, technology, team capacity, suppliers/data, security, and schedule dependencies.
2. **Describe clearly** using `Cause → Uncertain Event → Effect`.
3. **Assess probability and impact** using one consistent agreed scale (`1–5 × 1–5` in CaterPro per `DEC-04` and Day 29 p. 3).
4. **Prioritize risks** by Exposure (`P × I`), considering urgency and difficulty of detection/recovery.
5. **Choose a response strategy** (**Avoid, Mitigate, Transfer/Share, or Accept** per Day 29 §6, p. 3).
6. **Assign a Risk Owner** and target action/review dates.
7. **Monitor and update continuously**—verify mitigations were *actually carried out* and retire or escalate risks as project conditions change.

### 5.3 Four Risk Response Strategies (Day 29 §6, p. 3)
| Strategy | Core Mechanism | When Appropriate | CaterPro Example |
|---|---|---|---|
| **Avoid** | Alter the plan, architecture, or scope so the threat is completely eliminated | Risk threatens core viability and has a cleaner design alternative | `R-05`: Deferring the `+25d` Customer Portal (`DEC-02`) eliminates external portal schedule overrun in Release 1! |
| **Mitigate** | Take proactive action now to lower $P$, lower $I$, or both | Risk cannot be eliminated without cutting essential scope | `R-01`: Start catalog cleanup during Day 2 of `A` and enforce Day 8 burndown checks |
| **Transfer / Share** | Shift or share risk exposure via contract, vendor SLA, insurance, or third-party service | External specialist can absorb failure better than internal team | *(General SE / Release 2:)* Using a PCI-DSS certified payment gateway (`Razorpay`/`UPI`) instead of storing card numbers ourselves |
| **Accept** | Consciously retain the risk, ideally with active monitoring or a manual fallback plan | Residual exposure is low or mitigation cost exceeds damage | `R-10`: Brief office internet drop (`Exposure=6`) accepted with mobile hotspot + printable daily schedule PDF fallback |

### 5.4 Reconciling Source Scales (`DEC-04`) & Interpreting `P × I` Responsibly
As documented in `SOURCE_INVENTORY.md` §5.2 and `DECISION_LOG.md` (`DEC-04`):
- Day 5 introduces `Low/Medium/High` risk ratings; Day 23 uses qualitative labels without a numeric formula; **Day 29 §6 (p. 3)** explicitly teaches **`Probability (1–5) × Impact (1–5) = Score`**.
- **Critical Caution (Day 23 p. 4 & Day 29 p. 3):** A low-probability, catastrophic-impact security or data-loss risk (e.g., `P=2 × I=5 = 10` for `R-07` or `Sensitive Data Exposure`) can still warrant immediate safeguard priority even if its product (`10`) looks lower than a high-probability annoying UI issue (`P=4 × I=3 = 12`). **Exposure scores are prioritization aids, never blind mathematical absolutes.**

### 5.5 RMMM Framework (`[Supplementary SE Standard — Pressman]`, Required by `SWE PS 2.png`)
For the highest-ranked risks, each RMMM plan expands three lifecycle columns:
1. **Risk Mitigation (Preventive):** Concrete actions executed *now* to prevent the risk.
2. **Risk Monitoring (Early Warning):** Measurable metrics, dates, or thresholds watched continuously to detect if probability is rising toward activation.
3. **Risk Management & Contingency (Reactive):** Pre-authorized fallback steps triggered the instant a monitoring threshold breaches.

---

## 6. Quantitative Risk Scoring Scale & Matrix

*(Note: While risk scores use arithmetic multiplication `P × I`, the inputs `P` and `I` are **ordinal engineering judgments**, not exact actuarial probabilities—per Day 29 §6, p. 3.)*

### 6.1 CaterPro Standardized `1–5 × 1–5` Scale (`DEC-04`, `06_Risk_Register_and_Closure_Note.md` §1)

$$\text{Risk Exposure} = \text{Probability }(1\text{–}5) \times \text{Impact }(1\text{–}5) \qquad (\text{Range: } 1\text{ to } 25)$$

| Score | Probability Meaning | Impact Meaning | Exposure Band Classification |
|---:|---|---|---|
| **1** | Very Low (`< 10%`) | Negligible (`< 1d` slip, trivial manual workaround) | **1–4: Low** |
| **2** | Low (`10–25%`) | Minor (`1d` non-critical slip, minor UI friction) | **5–9: Medium** |
| **3** | Medium (`26–50%`) | Moderate (`2–3d` impact or partial workaround needed) | **10–14: Med-High** |
| **4** | High (`51–75%`) | Major (`> 3d` critical-path slip, margin loss, low adoption) | **15–25: Critical / High** |
| **5** | Very High (`> 75%`) | Catastrophic (Day 32 Go-Live failure or Large Team double-booking) | *(Top 3 receive full RMMM)* |

---

## 7. Practical Examples

### 7.1 General Non-CaterPro Example (University Online Exam Portal)
- **Risk (`P=3 × I=5 = 15`):** Because 5,000 students submit answers within the final 60 seconds (**Cause**), database connection pool exhaustion may freeze submissions (**Event**), invalidating student exams (**Effect**). *Mitigation:* Autosave answers every 30s + 6,000-user load test. *Contingency:* Auto-extend submission grace window by 10 minutes + log local browser backup.
- **Issue (`Already Occurred`):** Two days before the exam, the college SMTP email server disabled bulk password-reset credentials. *Action:* Immediately switch to backup SMS OTP delivery *today* (logged in **Issue Log**, not Risk Register!).

### 7.2 College Note Running Example: CEMS (Day 23 §8–10, pp. 3–4; Day 29 §6, p. 3)
- **Day 23 Risk vs. Issue Example (p. 3):**
  - *Risk:* Email provider *may* rate-limit confirmation emails during registration spike → *Mitigation:* Load-test & retry; *Contingency:* Fallback communication process.
  - *Issue:* Email provider *has already disabled* the project's credentials → requires immediate resolution today.
- **Day 29 Quantitative CEMS Risk Table (p. 3):** Explicitly showcases `1–5 × 1–5` scoring:
  - *Capacity race causes overbooking:* `P = 3 × I = 5 = 15` (Server-side transaction/constraint + concurrency tests).
  - *Requirements change near release:* `P = 4 × I = 3 = 12` (Confirm scope, use change control).
  - *Sensitive data appears in test records:* `P = 2 × I = 5 = 10` (Use synthetic test data).
  - *Key team member unavailable:* `P = 3 × I = 3 = 9` (Cross-train & document).
  - *Demo environment unavailable:* `P = 2 × I = 4 = 8` (Rehearse, local backup/screenshots).

### 7.3 Direct CaterPro Case Study 130 Application
*(Strictly aligned with [06_Risk_Register_and_Closure_Note.md](../01_project_deliverables/06_Risk_Register_and_Closure_Note.md) §2–5)*

![CaterPro 5x5 Probability-Impact Risk Matrix](../01_project_deliverables/diagrams/10_risk_pi_heatmap.svg)

#### A. Complete Ranked CaterPro Risk Register (`R-01`–`R-10`)
| Rank | ID | Risk Title | Cause → Uncertain Event → Effect | P | I | Exp | Strategy | Owner |
|---:|---|---|---|---:|---:|---:|---|---|
| **1** | **`R-01`** | **Master-Data Delays** | Scattered Word/Excel price lists → Activity `B` exceeds `8 days` → **CP-1 slips**, delaying `C`, `G`, and Day 32 Go-Live | 4 | 5 | **20** | Mitigate | **Owner / Manager** |
| **2** | **`R-02`** | **Staff Resistance** | Staff accustomed to Word/diary → reject CaterPro or run shadow spreadsheets → stale prices & double-bookings persist | 4 | 4 | **16** | Mitigate | **Sales Lead & Owner** |
| **3** | **`R-03`** | **Capacity / Concurrency Error** | Edge guest boundaries or simultaneous confirms → double-booking of sole Large Kitchen Team → catastrophic wedding clash | 3 | 5 | **15** | Avoid / Mitigate | **Dev-2 (Capacity Lead)** |
| **4** | `R-04` | Incorrect Price Data | Manual import typos → wrong active `PriceSchedule` rates → margin loss continues | 3 | 4 | **12** | Mitigate | Owner / Manager |
| **4** | `R-05` | Scope Expansion (Portal) | Pressure to force `+25d` Customer Portal into Rel 1 → schedule balloons 78% & QA fails | 3 | 4 | **12** | Avoid | PM / BA |
| **4** | `R-06` | Testing Delays | Slips in `C` or `E` compress 6d `Testing (G)` → skipped BVA/regression → escaped defects | 3 | 4 | **12** | Mitigate | QA Engineer |
| **7** | `R-07` | Incomplete Requirements | Edge booking/advance rules missed in `A` → rework inside 12d critical task `D` | 2 | 5 | **10** | Mitigate | PM / BA & Kitchen Lead |
| **8** | `R-09` | Training Difficulties | 3d `H` window too brief for less tech-fluent staff → slow entry & mistakes (`NFR-03`) | 3 | 3 | **9** | Mitigate | PM / BA |
| **9** | `R-08` | Data Integrity / Loss | DB failure or accidental deletion → loss of confirmed bookings & payment records | 2 | 4 | **8** | Mitigate | Dev-2 / SysAdmin |
| **10** | `R-10` | Infrastructure Outage | Office Wi-Fi/server drop during client call → brief downtime (`NFR-02`) | 2 | 3 | **6** | Accept / Mitigate | Owner / Ops |

#### B. Summary of Top-3 RMMM Plans (`06_Risk_Register_and_Closure_Note.md` §4)
1. **`R-01` Master-Data Delays (`Exposure = 20`, Owner: `Owner / Manager`):**
   - *Mitigation:* Begin Word/Excel price extraction during Day 2 of `A`; assign Sales SME alongside Owner; freeze 80% core menu by Day 9.
   - *Monitoring:* Daily burndown (`Day 6: 25%`, `Day 9: 60%`, `Day 11: 90%`, `Day 13: 100%`); **Red Flag if `< 50%` verified by End of Day 8**.
   - *Management/Contingency:* Activate phased import—lock verified top-20 wedding & corporate packages for Day 13 `M1` so `Quotation (C)` starts on schedule; load low-frequency seasonal add-ons before `G` finishes.
2. **`R-02` Staff Resistance (`Exposure = 16`, Owner: `Sales Lead & Owner`):**
   - *Mitigation:* Prototype UI walkthroughs with Sales/Kitchen (`Day 6` principle); optimize quoting to `< 3 min` (`NFR-03`, faster than Word); role-based training (`H`) using real past events.
   - *Monitoring:* Track UAT pass score in `G` (alert if `< 90%`); track ratio of CaterPro digital quotes vs. inquiries during Weeks 1–4 post-live.
   - *Management/Contingency:* Owner enforces policy requiring a CaterPro `Quotation ID`/`Booking ID` before accepting any deposit or kitchen sheet; PM runs 5-day desk-side floor coaching.
3. **`R-03` Capacity Scheduling / Concurrency Error (`Exposure = 15`, Owner: `Dev-2`):**
   - *Mitigation:* Server-side ACID DB row locking (`SELECT ... FOR UPDATE` / unique active constraint on `(teamId, eventDate)`); test all 9 Guest BVA, 6 Date BVA, 8 Decision Table rules (`DT-R1..R8`), and 100-thread race (`TC-NFR05-01`).
   - *Monitoring:* CI branch coverage audit on `CapacityService` (alert `< 95%`); real-time `AuditLog` monitoring of `CapacityConflictException`.
   - *Management/Contingency:* Immediate hotfix freeze; Owner performs end-of-day reconciliation of all `Confirmed ≥ 150-guest` weddings against Kitchen Schedule for first 14 days post-live.

#### C. Separate Issue Log (`ISS-01`–`ISS-04` — Problems Already Occurred)
| Issue ID | Observed Timing | Problem That Already Occurred | Concrete Impact | Action & Owner | Status |
|---|---|---|---|---|---|
| **`ISS-01`** | Historical (Last Year) | Sales issued Word quotes using old prices on 18% of 600 events | `₹9,72,000/yr` estimated margin loss (`108 × ₹9,000`) | Core driver for CaterPro (`FR-01`–`FR-03`, `Owner`) | In Remediation (Rel 1) |
| **`ISS-02`** | Historical (Last Year) | Twice double-booked sole Large Kitchen Team in paper diary | Severe event chaos & brand harm | Eliminated by `FR-04`–`FR-05` ACID locks (`Kitchen Lead / Dev-2`) | In Remediation (Rel 1) |
| **`ISS-03`** | Day 2 (Req Phase) | Scope clash: Owner wanted portal vs. staff wanting internal fix | Delayed scope baseline until `+25d` evaluated | Deferred Customer Portal to Release 2 (`DEC-02`, `Owner / PM`) | **Resolved (`DEC-02`)** |
| **`ISS-04`** | Day 3 (Req Phase) | Legacy prices scattered across 3 conflicting unversioned spreadsheets | Slowed initial catalog drafting in `A` | Consolidated in Activity `B` (`Sales Lead / Owner`) | Tracked in `B` |

---

## 8. Comparisons, Advantages & Limitations

### 8.1 Risk vs. Issue & Mitigation vs. Contingency
| Comparison Pair | First Concept | Second Concept | Key Litmus Test |
|---|---|---|---|
| **Risk vs. Issue** | **Risk:** Uncertain future event (`P < 100%`) | **Issue:** Current/past reality (`P = 100%` already happened) | Ask: *"Has this already happened?"* Yes → **Issue Log**. No → **Risk Register**. |
| **Mitigation vs. Contingency** | **Mitigation:** Proactive step taken *before* trigger | **Contingency:** Reactive backup triggered *when/if* risk occurs | Ask: *"Do we spend effort on this even if the risk never hits?"* Yes → **Mitigation**. No → **Contingency**. |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake 1: Putting last year's double-bookings (`ISS-02`) or outdated Word quotes (`ISS-01`) into the Risk Register.**
   - *Correction:* They already occurred! `SWE PS 2.png` explicitly checks that already-occurred problems live in a **separate Issue Log**.
2. **Mistake 2: Leaving Risk Owner blank or writing `"The Team"`.**
   - *Correction:* Shared ownership means nobody monitors it (Day 23 §12 #9, p. 4). Assign one concrete role per risk (`Owner / Manager`, `Dev-2`, `QA Engineer`).
3. **Mistake 3: Writing Mitigation without Monitoring triggers or Contingency.**
   - *Correction:* A true RMMM plan needs all three M's: how to prevent (`Mitigation`), what threshold proves prevention is failing (`Monitoring`, e.g., `< 50%` verified by Day 8), and exact fallback steps (`Management/Contingency`).
4. **Mistake 4: Treating `P × I` scores as scientific predictions rather than prioritization aids.**
   - *Correction:* Always note Day 29's warning: `P × I` helps rank risks, yet low-probability catastrophic risks (e.g., `R-07` or data loss `R-08`) still require mandatory safeguards.

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Risk Exposure Connects Directly to Critical Path Geometry:** Why does `R-01` (Master Data Delays) score higher (`20`) than `R-09` (Training Difficulties, `9`) or `R-08` (DB Backup, `8`)? Because `B` sits on `CP-1` (`TF = 0`), is non-technical data cleanup (`ISS-04`), and blocks `Quotation (C)` from even starting at Day 14. Risk engineering and CPM scheduling reinforce one another!
2. **Every Major Engineering Design Choice Is Actually Risk Mitigation:**
   - Why choose **Layered Client–Server + ACID DB locks** (`DEC-06`)? Directly mitigates `R-03` (Double-booking concurrency).
   - Why enforce **Deferring Customer Portal** (`DEC-02`)? Directly avoids `R-05` (Scope explosion).
   - Why design **< 3-minute quoting (`NFR-03`) + UI prototypes**? Directly mitigates `R-02` (Staff resistance).

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Limitation**)*

### Q1. "Why did you separate `ISS-01`..`ISS-04` into an Issue Log instead of listing last year's two double-bookings inside your Risk Register?"
1. **Define:** A **Risk** is an uncertain future condition that *may* harm objectives; an **Issue** is a problem that **has already occurred** and needs present action (`Day 23 §8`, `Day 29 §6`).
2. **Explain How:** Risks require probabilistic scoring (`P × I`), early-warning monitoring, and preventive mitigation; issues have 100% certainty and require immediate ownership, root-cause remediation, and status tracking (`Open → In Remediation → Resolved`).
3. **Apply to CaterPro:** Last year's `18%` outdated Word quotes (`ISS-01`), two Large Kitchen Team double-bookings (`ISS-02`), Day 2 Customer Portal conflict (`ISS-03`), and Day 3 scattered rate spreadsheets (`ISS-04`) are facts already observed—recorded cleanly in our separate **Issue Log** (`06_Risk_Register_and_Closure_Note.md` §5). Meanwhile, *future* recurrence—such as `R-03` (*code concurrency defect causes double-booking*) or `R-01` (*cleanup of those 3 spreadsheets takes > 8 days*)—lives in the **Risk Register**.
4. **Justify / Limitation:** Satisfies `SWE PS 2.png` explicitly and prevents inflating risk metrics with solved or active historical problems while ensuring future recurrence triggers get active RMMM monitoring.

### Q2. "Your Risk `R-01` (Master-Data Delays) has an RMMM plan. Distinguish clearly between its Mitigation, Monitoring, and Management steps."
1. **Define:** **RMMM** stands for **Risk Mitigation** (proactive actions lowering probability/impact), **Risk Monitoring** (watching early-warning indicators), and **Risk Management / Contingency** (executing fallback actions if triggered).
2. **Explain How:** Mitigation runs early before trouble starts; monitoring tells the Risk Owner *when* mitigation isn't working; contingency contains damage so the project still meets core objectives.
3. **Apply to CaterPro (`R-01`, Exposure = `4 × 5 = 20`):**
   - *Mitigation:* Owner and Sales SME begin consolidating Word/Excel menus on Day 2 of `A` (4 days early) and freeze 80% core dishes by Day 9.
   - *Monitoring:* Daily verified-item burndown; red flag triggers if `< 50%` of catalog items are price-verified by **End of Day 8**.
   - *Management/Contingency:* Activate phased import—lock verified top-20 wedding & corporate packages for `M1` on Day 13 so `Quotation (C)` starts on time, adding seasonal items before `G` finishes.
4. **Justify / Limitation:** Protects `CP-1` (`32-day` baseline) cleanly; the trade-off of phased import is that Sales must temporarily enter rare seasonal dishes during Weeks 3–4 before `M3`.

### Q3. "Notice Risk `R-08` (Database Crash / Data Loss) has Exposure `8` (`P=2 × I=4`), ranking 9th out of 10. Does that mean you ignore database backups until after launch?"
1. **Define:** **Risk Exposure (`P × I`)** is a relative prioritization score used to focus top RMMM attention, not an excuse to ignore severe low-probability threats.
2. **Explain How:** As Day 23 (p. 4) and Day 29 (p. 3) warn, `P × I` scores are subjective prioritization aids—a low-probability, high-impact failure (like unauthorized access or catastrophic data loss) still demands baseline engineering hygiene.
3. **Apply to CaterPro:** Even though `R-08` ranks 9th (`2 × 4 = 8`), CaterPro retains standard preventive safeguards—daily encrypted automated backups, foreign-key integrity, and append-only `AuditLog`—while reserving full intensive RMMM tracking and daily burndowns for `R-01` (`20`), `R-02` (`16`), and `R-03` (`15`).
4. **Justify / Limitation:** Applying heavy RMMM bureaucracy equally to all 10 risks wastes limited PM bandwidth on a 32-day schedule; prioritizing top-3 RMMM plus sensible baseline hygiene balances focus and safety.

---

## 12. Chapter Summary & Quick Revision Notes

- **Risk ≠ Issue:** Future uncertainty (`Risk Register`) vs. Already happened (`Issue Log`).
- **Risk Statement Format (Day 23):** **`Cause → Uncertain Event → Effect`**.
- **Risk Scoring (Day 29 / `DEC-04`):** $\text{Exposure} = \text{Probability }(1\text{–}5) \times \text{Impact }(1\text{–}5)$ (`1–25`); prioritization aid, not exact prediction.
- **4 Response Strategies (Day 29):** **Avoid** (eliminate threat), **Mitigate** (reduce $P$/$I$), **Transfer/Share** (contract/partner), **Accept** (monitor + fallback).
- **RMMM (`[Supplementary SE Standard]`):** Mitigation (prevent), Monitoring (watch indicators), Management (contingency fallback).
- **CaterPro Top-3 RMMM:** `R-01` Master-Data Delays (`20`), `R-02` Staff Resistance (`16`), `R-03` Capacity/Concurrency (`15`); **Separate Issues:** `ISS-01`–`ISS-04`.

---

## 13. Practice Questions with Full Solutions

### Question 1 (Risk Classification & `Cause → Event → Effect`)
Convert this vague note—*"Kitchen team tablet breaks"*—into a proper Day 23 risk statement, assign a `1–5 × 1–5` score, pick a response strategy, and distinguish Mitigation vs. Contingency.

**Solution:**
- **Risk Statement:** *"Because the kitchen relies on a single shared tablet over warm cooking stations (**Cause**), liquid spill or hardware failure may disable kitchen checklist access mid-event (**Uncertain Event**), delaying dish preparation coordination (`FR-08`) (**Effect**)."*
- **Illustrative Score:** $P = 2$ (Low-Moderate) $\times$ $I = 3$ (Moderate) = **Exposure `6` (Medium)**.
- **Strategy:** **Mitigate + Accept residual**.
- **Mitigation (Preventive):** Use a ruggedized waterproof case and mount tablet away from burners; **Contingency (Reactive):** Allow `Kitchen Team Lead` to print the day's `EventChecklist` PDF (`FR-08`) each morning as offline backup and log completions from an office terminal.

### Question 2 (Risk vs. Issue Sorting)
Sort these 4 CaterPro items into **Risk Register** vs. **Issue Log**:
(a) Next month, two Sales Staff might resign simultaneously during peak wedding season.  
(b) Yesterday, Sales Staff brought 3 conflicting legacy dish-price spreadsheets into the requirements workshop.  
(c) Last year, 18% of Word quotations used outdated menu prices.  
(d) During Testing (`G`), a subtle timezone bug might shift booking expiry alerts by 5.5 hours.

**Solution:**
- **Risk Register (Future uncertain):** **(a)** and **(d)**.
- **Issue Log (Already occurred):** **(b)** (`ISS-04`) and **(c)** (`ISS-01`).

---

## 14. Source Traceability Log

| Concept / Data Point | Source Type | Exact Reference (File, Section, Page) |
|---|---|---|
| Risk vs. Issue, Mitigation vs. Contingency, `Cause → Event → Effect`, 7-step risk process, CEMS register (`R1–R5`), Low-P severe-impact warning | `[College-Sourced]` | `Day_23_COCOMO_Effort_Estimation_and_Project_Risk_Management_Student_Book.pdf`, §8–10, pp. 3–4 |
| `Probability (1–5) × Impact (1–5) = Score`, prioritization caution, 4 strategies (`Avoid, Mitigate, Transfer/share, Accept`), CEMS 5-row risk table | `[College-Sourced]` | `Day_29_Project_Review_Quality_Audit_Risk_Review_Final_Demonstration_Student_Book.pdf`, §6, p. 3 |
| RMMM (Risk Mitigation, Monitoring, and Management) structured 3-part plan | `[Supplementary SE Standard]` | Standard SE standard (Pressman) required by `SWE PS 2.png` (`DEC-04`) |
| Historical Word error (`ISS-01`), double-bookings (`ISS-02`), master-data & resistance mandates | `[Case Study 130 Fixed Fact]` | `SWE PS 1.png`, `SWE PS 2.png` |
| CaterPro 1–5×1–5 definitions, `R-01`–`R-10`, Top-3 RMMM, `ISS-01`–`ISS-04` | `[Project Deliverable / Decision]` | `06_Risk_Register_and_Closure_Note.md` §1–5; `DECISION_LOG.md` (`DEC-04`) |
