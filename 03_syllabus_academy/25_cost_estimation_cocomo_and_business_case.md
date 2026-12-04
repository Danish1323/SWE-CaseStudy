# Chapter 25: Software Cost Estimation (COCOMO) and Business Case Loss Estimation

**Syllabus Module:** Module V — Software Project Management (`5.7 Cost Estimation (COCOMO)`)  
**Primary College Source:** `Day_23_COCOMO_Effort_Estimation_and_Project_Risk_Management_Student_Book.pdf` (§1–7, pp. 1–3; §11–14, pp. 4–5)  
**Related CaterPro Deliverables:** [04_Business_Case_and_Scope_Decision.md](../01_project_deliverables/04_Business_Case_and_Scope_Decision.md) | [DECISION_LOG.md](../DECISION_LOG.md) (`DEC-02`, `DEC-05`) | [ASSUMPTIONS_REGISTER.md](../ASSUMPTIONS_REGISTER.md) (`ASM-05`, `ASM-08`)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. Explain why software estimation is challenging and clearly distinguish **Size**, **Effort**, **Duration**, and **Cost**.
2. Compare the five primary estimation approaches: **Expert Judgment**, **Analogy**, **Bottom-Up Decomposition**, **Parametric Modeling (COCOMO)**, and **Three-Point Estimation**.
3. Classify projects into **Organic**, **Semi-Detached**, and **Embedded** modes and apply the **Basic COCOMO** effort, development time, average staffing, and labour-cost equations accurately.
4. Interpret COCOMO outputs responsibly, recognizing why model results are **forecasts rather than contractual guarantees** and why adding people does not shrink duration proportionally (**Brooks' Law**).
5. Derive CaterPro's **`₹9,72,000/year`** annual quotation-error loss step by step, defend all underlying assumptions (`ASM-05`), and explain why that figure is an **estimate rather than a guaranteed financial saving**.
6. Defend why deferring the **Customer Portal (`+25` dev days)** protects CaterPro's business case without inventing unverified project costs or ROI percentages.

---

## 2. Prerequisite Knowledge

Before studying this chapter, you should understand:
- **WBS Decomposition & Project Constraints** ([Chapter 23](23_project_management_wbs_and_gantt.md)): How breaking scope into work packages enables bottom-up estimation.
- **PERT Three-Point Estimation & Critical Path** ([Chapter 24](24_pert_cpm_and_critical_path_analysis.md)): How $T_E = \frac{O+4M+P}{6}$ quantifies task uncertainty and how parallel tasks affect elapsed duration.
- **Software Size & Metrics (KLOC)** ([Chapter 22](22_sqa_software_metrics_and_maintenance.md)): What `KLOC` (thousands of delivered source lines of code) measures and why language/reuse differences affect it.

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner)*

Suppose your uncle asks you, *"How much will it take to paint our three-bedroom house?"*
If you answer *"Ten days!"*, your uncle still knows nothing useful:
- Does *"ten days"* mean **10 person-days of painting work (`Effort`)**—which two painters might finish in **5 calendar days (`Duration`)**—or **10 calendar days**?
- How big is the house in square feet (**`Size`**)?
- Does the ₹40,000 quote (**`Cost`**) include premium washable paint, ladder rentals, and scraping old peeling walls, or only labour?
- Most importantly, if the house needs `40 hours` of drying time between paint coats (`dependencies`), hiring **forty painters** still won't dry the walls in one hour!

That exact confusion ruins software budgets every day. Software engineers separate **Size** (how big the house/software is), **Effort** (how many total person-hours/person-months of work it requires), **Duration** (how many calendar months pass from start to finish), and **Cost** (rupees spent on labour plus tools/hosting).

And just as experienced contractors estimate painting costs either by guessing from past houses (**Analogy**), measuring room-by-room (**Bottom-Up**), or plugging square footage into an industry cost-per-sq-ft formula (**Parametric Model — COCOMO**), software engineers use **COCOMO** to estimate effort and calendar months from software size. Meanwhile, a **Business Case** answers the other side of the coin: *"Why is spending time building this system financially worth it?"*—in CaterPro's case, stopping **₹9,72,000/year** in outdated Word quotation losses!

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

### 4.1 Four Distinct Estimation Dimensions (Day 23 §2, p. 1)
| Concept | Technical Meaning | Standard Units | Example (Day 23) |
|---|---|---|---|
| **Size** | Amount of software functionality or code to be built | `KLOC` (thousands of delivered source lines of code) or Function Points (`FP`) | Estimated `8 KLOC` or specified Function Points |
| **Effort** | Total human work performed across the project | **Person-Hours**, **Person-Days**, or **Person-Months (`PM`)** | `12 person-months` (`26.9 PM` in CEMS) |
| **Duration** | Elapsed calendar/working time from start to finish | Working days or **Months (`TDEV`)** | `4 calendar months` (`32 working days` in CaterPro) |
| **Cost** | Total money spent on people, tools, hosting, licences, and overhead | Currency (`₹`, `$`) | Labour cost + hosting + training + contingency |

> **Why Effort ≠ Duration (Day 23 §2, p. 1):** Four developers working 1 month (`4 PM`) do **not** magically accomplish the same work as one developer working 4 months (`4 PM`). Onboarding, daily coordination, communication channels ($\frac{n(n-1)}{2}$ `[Supplementary SE Standard]`), and sequential task dependencies prevent linear speedups (**Brooks' Law**: *"Adding manpower to a late software project makes it later"* `[Supplementary SE Standard]`).

### 4.2 Five Common Estimation Approaches (Day 23 §3, pp. 1–2)
1. **Expert Judgment:** Experienced engineers estimate from domain knowledge when historical data is scarce. *Fast, yet vulnerable to optimism bias unless assumptions are explicit.*
2. **Estimation by Analogy:** Compare the new project with a similar completed project and scale up/down for scope, team skill, and complexity differences.
3. **Decomposition / Bottom-Up Estimation:** Break WBS scope into small work packages, estimate each leaf item, and sum upward. *Surfaces hidden tasks (testing, data cleanup, training), though heavily dependent on WBS completeness.*
4. **Parametric Estimation (e.g., COCOMO):** Plug measurable drivers (like `KLOC` and complexity mode) into an empirically calibrated mathematical formula.
5. **Three-Point Estimation:** Use Optimistic ($O$), Most Likely ($M$), and Pessimistic ($P$) bounds via $T_E = \frac{O + 4M + P}{6}$ to represent uncertainty explicitly.

*(Best practice in real engineering: **triangulate** across multiple approaches—use WBS bottom-up estimates, compare against an analogy, and sanity-check with a parametric model!)*

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 COCOMO: Constructive Cost Model (Day 23 §4–5, p. 2)
Developed originally by **Barry Boehm (1981)** `[Supplementary SE Standard]` and taught in Day 23 §4–6, **COCOMO (COnstructive COst MOdel)** is a family of algorithmic/parametric models estimating software **Effort** (in person-months) and **Development Time** (in months) from estimated **delivered KLOC**.

In **Basic COCOMO**, projects are categorized into three **Development Modes** reflecting team experience, environment flexibility, and technical constraints:

| COCOMO Mode | General Description | Typical Characteristics (Day 23 §4, p. 2) |
|---|---|---|
| **Organic** | Relatively familiar, smaller projects | Experienced team, well-understood domain, flexible environment, comparatively few tight constraints |
| **Semi-Detached** | Intermediate size and complexity | Mix of experienced and less-experienced staff, moderate interface or compliance constraints |
| **Embedded** | Tightly coupled or heavily constrained systems | Rigid hardware, real-time, regulatory, or complex operational constraints; high coordination complexity |

### 5.2 Why Are the Exponents $b > 1$ and $d < 1$? (Mathematical Intuition!)
Look closely at the Basic COCOMO equations before plugging in numbers:
1. **Effort scales super-linearly ($b > 1$: $1.05$, $1.12$, $1.20$):** Why isn't a `20 KLOC` project simply double the effort of a `10 KLOC` project? Because as software grows larger, communication overhead, architectural integration, regression testing, and defect coupling grow **faster than linearly** (*diseconomies of scale*). In Embedded mode ($b = 1.20$), doubling size increases effort by $2^{1.20} \approx 2.30\times$!
2. **Development time scales sub-linearly ($d < 1$: $0.38$, $0.35$, $0.32$):** Why can't you force `27 person-months` of work into `1 month` by hiring 27 programmers? Because tasks have sequential dependencies (`A → B → C`). Even if you add staff, the sub-linear exponent (`~0.38`) limits calendar compression—meaning COCOMO automatically estimates an **economically optimal elapsed duration** and implies an average team size ($\frac{\text{Effort}}{\text{Time}}$)!

### 5.3 Business Case Estimation Principles (`SWE PS 1.png`/`2.png` & Day 23 §1, §7)
Software estimation is not limited to *cost* (what we spend); engineering managers also estimate *value/loss leakage* (what the problem currently costs the business) to build a **Business Case**. Crucially:
- Every business case figure is a **forecast grounded in stated assumptions**, never a guaranteed outcome.
- **Cost Integrity Rule (`AGENTS.md` §5.D):** If actual project development costs, vendor quotes, or developer salaries are **not given** in the problem statement, **never invent fake rupee budgets or fabricated ROI percentages** just to make a business case look flashy! State what is verified (`₹9,72,000/yr` estimated loss) and explain clearly what missing cost figures would be required for net ROI.

---

## 6. Mathematical Formulas & Step-by-Step Worked Examples

### 6.1 Basic COCOMO Equations & Coefficients (`[College-Sourced — Day 23 §5, p. 2]`)

$$\text{Effort (person-months)} = a \times (\text{KLOC})^{b}$$

$$\text{Development Time (months)} = c \times (\text{Effort})^{d}$$

| Development Mode | $a$ | $b$ | $c$ | $d$ |
|---|---:|---:|---:|---:|
| **Organic** | `2.4` | `1.05` | `2.5` | `0.38` |
| **Semi-Detached** | `3.0` | `1.12` | `2.5` | `0.35` |
| **Embedded** | `3.6` | `1.20` | `2.5` | `0.32` |

*(Derived Supplementary Metrics `[Supplementary SE Standard]`: Average Staff Size $N_{\text{avg}} = \dfrac{\text{Effort}}{\text{Development Time}}$, Productivity $= \dfrac{\text{KLOC}}{\text{Effort}}$. Labour Cost formula `[College-Sourced — Day 23 §7, p. 3]`: $\text{Labour Cost} = \text{Estimated Effort (PM)} \times \text{Cost per Person-Month}$.)*

*(Note on Basic vs. Intermediate/COCOMO II `[Supplementary SE Standard]`: Basic COCOMO relies solely on KLOC and 3 modes; Intermediate COCOMO multiplies nominal effort by 15 Cost Driver Effort Adjustment Factors [EAF], and COCOMO II modernizes estimation for reuse, spiral/agile evolution, and Function/Object Points.)*

### 6.2 College Worked Example: CEMS (`10 KLOC`, Organic — Day 23 §6–7, pp. 2–3)
**Given:** Small, familiar CEMS project classified as **Organic** ($a=2.4, b=1.05, c=2.5, d=0.38$) with estimated size = **`10 KLOC`**. Loaded labour rate = `₹1,00,000 / person-month`.

1. **Step 1 — Effort:**
   $$10^{1.05} \approx 11.22$$
   $$\text{Effort} = 2.4 \times 11.22 \approx \mathbf{26.9\text{ person-months}}$$ *(exact: $26.93\text{ PM}$)*
2. **Step 2 — Development Time:**
   $$\text{Time} = 2.5 \times (26.9)^{0.38}$$
   - *Exact scientific calculation:* $26.9^{0.38} \approx 3.4939 \Rightarrow 2.5 \times 3.4939 \approx \mathbf{8.73\text{ months}}$.
   - *Verification Note on College PDF (`Day 23 p. 3`):* Note that the college PDF prints **`Time ≈ 9.1 months (approximate)`** on page 3 (reflecting minor intermediate rounding in the lecture handout), whereas direct evaluation yields **`8.73 months`**. In an exam, always write the formula and show the exact calculator evaluation (`8.73 months`), while acknowledging the handout's `≈ 9.1` approximate print if asked!
3. **Step 3 — Labour Cost (Day 23 §7, p. 3):**
   $$\text{Labour Cost} = 26.9\text{ PM} \times ₹1,00,000/\text{PM} = \mathbf{₹26,90,000}$$
   *(Note per `SOURCE_INVENTORY.md` §5.1: the `₹` glyph rendered as `■` in the Day 23 PDF font before `1,00,000` and `26,90,000`; hosting, licences, training, and risk-backed contingency are added separately.)*

### 6.3 Step-by-Step Worked Example on CaterPro's Illustrative Benchmark (`8.0 KLOC`, `ASM-08`)

> **Strict Separation Notice:** CaterPro's **32-working-day** project duration comes **exclusively** from the fixed CPM schedule in `SWE PS 1.png`—NOT from COCOMO! Below we apply Basic COCOMO to CaterPro's illustrative `8.0 KLOC` benchmark (`ASM-08`) purely as an **academic parametric sanity-check exercise** comparing Organic vs. Semi-Detached modes.

- **Case A — Organic Mode ($a=2.4, b=1.05, c=2.5, d=0.38$) at `8.0 KLOC`:**
  1. $8.0^{1.05} \approx 8.8766$
  2. $\text{Effort} = 2.4 \times 8.8766 = \mathbf{21.30\text{ person-months}}$
  3. $\text{Time} = 2.5 \times (21.3037)^{0.38} = 2.5 \times 3.1975 = \mathbf{7.99\text{ months}}$
  4. $\text{Average Staffing} = \frac{21.3037}{7.9938} \approx \mathbf{2.67\text{ people}}$
- **Case B — Semi-Detached Mode ($a=3.0, b=1.12, c=2.5, d=0.35$) at `8.0 KLOC`:**
  1. $8.0^{1.12} \approx 10.2674$
  2. $\text{Effort} = 3.0 \times 10.2674 = \mathbf{30.80\text{ person-months}}$
  3. $\text{Time} = 2.5 \times (30.8022)^{0.35} = 2.5 \times 3.3190 = \mathbf{8.30\text{ months}}$
  4. $\text{Average Staffing} = \frac{30.8022}{8.2974} \approx \mathbf{3.71\text{ people}}$

*Engineering Interpretation:* Why do COCOMO's ~8 months differ drastically from CaterPro's **32 working days** (~1.5 months)? Because 1981 Basic COCOMO calibrates 1970s–80s full waterfall projects built from scratch in low-level languages without modern web frameworks, ORMs, PDF generators, or pre-scoped internal CRUD modules—precisely why Day 23 (§5, p. 2) warns that Basic COCOMO omits modern reuse and tooling factors!

### 6.4 CaterPro Annual Quotation Loss Calculation (`SWE PS 1.png` Fixed Data)

*(From [04_Business_Case_and_Scope_Decision.md](../01_project_deliverables/04_Business_Case_and_Scope_Decision.md) §2)*

- **Fixed Inputs (`SWE PS 1.png`):**
  - Annual events handled ($N_{\text{events}}$) = **600 events/year**
  - Quotation coverage = **100%** (*"assume all quoted"*)
  - Outdated-price quotation rate ($r_{\text{err}}$) = **18%** ($0.18$)
  - Average financial loss per affected event ($L_{\text{avg}}$) = **₹9,000**

- **Step-by-Step Derivation:**
  1. **Total Annual Quotations Issued ($Q_{\text{total}}$):**
     $$Q_{\text{total}} = N_{\text{events}} = 600\text{ quotations/year}$$
  2. **Number of Affected Quotations Using Outdated Prices ($Q_{\text{affected}}$):**
     $$Q_{\text{affected}} = Q_{\text{total}} \times r_{\text{err}} = 600 \times \frac{18}{100} = 600 \times 0.18 = \mathbf{108\text{ affected quotations/year}}$$
  3. **Estimated Total Annual Financial Loss ($L_{\text{annual}}$):**
     $$L_{\text{annual}} = Q_{\text{affected}} \times L_{\text{avg}} = 108 \times ₹9,000 = \mathbf{₹9,72,000\text{ per year}}$$
  4. **Derived Planning Run-Rates:**
     - **Monthly Average Loss:** $₹9,72,000 \div 12 = \mathbf{₹81,000/\text{month}}$
     - **Average Loss Spread Across All 600 Events:** $₹9,72,000 \div 600 = \mathbf{₹1,620/\text{event}}$

---

## 7. Practical Examples

### 7.1 General Non-CaterPro Example (Retail E-Commerce Checkout Upgrade)
A retail chain loses ~`2.5%` of `20,000` monthly orders due to slow page timeouts (`500` lost orders/mo × `₹400` avg profit = `₹2,00,000/mo` leakage). Before coding, engineering estimates `3.0 KLOC` Organic rewrite (`2.4 × 3.0^1.05 ≈ 7.6 PM`) vs. buying a managed checkout widget—and warns the CFO that `₹2,00,000/mo` is an *upper-bound estimate* because some timed-out shoppers currently return later and buy anyway.

### 7.2 College Note Running Example: CEMS (Day 23 §1–7, pp. 1–3)
- **Complete vs. Incomplete Estimate (p. 1):** Saying *"CEMS will take 30 days"* fails unless specifying calendar vs. working days, effort vs. duration, scope boundaries, team size, and QA tasks.
- **Worked COCOMO + Budget (pp. 2–3):** `10 KLOC` Organic → `26.9 PM` effort → `₹26,90,000` labour cost at `₹1,00,000/PM`. Day 23 §7 stresses: *never slap a random "20% contingency buffer" onto a budget without tying it explicitly to documented risks!*

### 7.3 Direct CaterPro Case Study 130 Application
*(Aligned with [04_Business_Case_and_Scope_Decision.md](../01_project_deliverables/04_Business_Case_and_Scope_Decision.md) §3 & §5)*

#### A. Why `₹9,72,000 / Year` Is Strictly an Estimate — NOT a Guaranteed Financial Saving
Per `SWE PS 2.png`, students must defend **explicit assumptions (`ASM-05`)** and **six uncertainty drivers**:
1. **Approximate Annual Volume:** *"About 600 events a year"* varies across wedding seasons and corporate market conditions.
2. **Retrospective Error Rate (`18%`):** Measures *last year's* errors; ingredient price inflation volatility could alter future error frequency.
3. **Skewed Average Loss (`₹9,000`):** A mispriced 800-guest wedding loses far more than a 30-guest office lunch; a few giant outliers skew the arithmetic mean.
4. **Quote-to-Booking Conversion Ratio:** Multiple revised quotes per client mean 18% of *issued quotes* doesn't automatically equal 108 *executed events* unless strictly 1:1.
5. **Adoption & Governance Dependency:** Software eliminates stale lookups (`NFR-01`) **only if** Sales Staff abandon shadow Word files (`Risk R-02`) and the Owner promptly enters supplier rate hikes into `PriceSchedule` (`Risk R-04`).
6. **Authorized Discounts & Price Elasticity:** If honest, updated higher prices cause some price-sensitive clients to walk away or demand Owner discounts (`UC-10`), net realized revenue differs from theoretical leakage recovery.

#### B. Additional Evidence Needed for Net ROI (No Invented Costs!)
Because Case Study 130 provides no vendor quotes, staff salaries, or hosting invoices (`AGENTS.md` §5.D), we explicitly **refuse to fabricate development costs or ROI%**. Full ROI would require: (1) verified quote-to-booking conversion ratios, (2) segmented loss variance by guest tier, (3) financial cost of last year's two Large Team double-bookings, and (4) actual build, hosting, and maintenance cost quotes.

#### C. Scope-Cost-Schedule Impact of Customer Portal (`+25` Dev Days, `DEC-02`)
Evaluating the `+25` dev days portal quantitatively strengthens the Business Case:
- Release 1 takes **32 working days** and immediately attacks the `₹81,000/month` (`₹9,72,000/yr`) pricing bleed and Large Team double-bookings.
- Forcing the `+25` dev days Customer Portal into Release 1 stretches delivery by **~78% or more (`32d → 57+ working days`)**, delaying capture of `₹81,000/month` in internal pricing accuracy and adding security/authentication effort while failing to fix the internal Word/diary root causes! Therefore, the **Catering Company Owner** (`DEC-02`) defers the Customer Portal to Release 2.

---

## 8. Comparisons, Advantages & Limitations

### 8.1 Comparison of Estimation Methods (Day 23 §3, pp. 1–2)
| Method | Best When Used | Strength | Weakness |
|---|---|---|---|
| **Expert Judgment** | Early feasibility; scarce metrics | Fast, context-aware | Subjective, prone to optimism/anchoring bias |
| **Analogy** | Similar historical project exists | Grounded in actual past delivery | Misleading if new architecture/domain differs |
| **Bottom-Up (WBS)** | Detailed requirements/WBS exist | High granularity; exposes testing/data work | Time-consuming; misses integration overhead |
| **Parametric (COCOMO)** | Historical calibration + size estimate | Objective formula; scalable sensitivity analysis | Garbage-in/garbage-out if KLOC is guessed; 1981 model misses modern frameworks |
| **Three-Point (PERT)** | High task uncertainty | Captures pessimistic tail risk quantitatively | Dependent on honest $O, M, P$ estimates |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Mistake 1: Plugging raw Lines of Code (`8,000`) instead of `KLOC` (`8.0`) into Basic COCOMO.**
   - *Correction:* `2.4 × (8000)^1.05 = 30,000+` person-months—an absurd error! Always divide LOC by `1,000` first (`Day 23 §5, p. 2`).
2. **Mistake 2: Dividing COCOMO's Effort by arbitrary headcount (`26.9 PM ÷ 10 people = 2.69 months`) and promising that deadline.**
   - *Correction:* COCOMO calculates Development Time via $c \times (\text{Effort})^d$ specifically because adding people cannot linearly compress sequential dependencies!
3. **Mistake 3: Forgetting the `600 × 18%` intermediate step (`108 affected quotes`) or treating `₹9,72,000` as a guaranteed annual profit increase.**
   - *Correction:* Always show `600 × 0.18 = 108` then `108 × ₹9,000 = ₹9,72,000`, AND state all assumptions (`ASM-05`) and estimate-vs-promise uncertainties.
4. **Mistake 4: Inventing fictional developer salaries (`₹50,000/month`) to claim "CaterPro achieves 400% ROI!"**
   - *Correction:* Strictly prohibited by `AGENTS.md` §5.D when project costs aren't provided in Case Study 130. State clearly what cost data is absent.

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Speed of Value Capture (`Time-to-Impact`) Is Part of Cost Economics:** Deferring the `+25`-day Customer Portal isn't just about avoiding extra coding effort—every month Release 1 is delayed leaves roughly **₹81,000/month** bleeding out via stale Word templates and leaves the Large Kitchen Team exposed to another wedding clash.
2. **Estimates Are Probability Distributions, Not Point Facts:** Whenever you quote an estimate to a sponsor, pair the number with its **scope inclusions/exclusions**, **key assumptions**, **units** (`working days` vs. `person-days`), and **uncertainty drivers** (Day 23 §1, p. 1).
3. **Why COCOMO Still Matters Conceptually Today:** Even in agile Scrum teams that estimate in story points rather than KLOC, COCOMO's core empirical laws—**super-linear effort growth ($b > 1$)** and **sub-linear schedule compression ($d < 1$)**—explain why sprawling monolithic projects bloat in cost and why late hiring fails (**Brooks' Law**).

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Day 30 4-Part Pattern: **1. Define → 2. Explain How → 3. Apply to CaterPro → 4. Justify / Limitation**)*

### Q1. "Walk through your ₹9,72,000 annual loss calculation and defend why a catering owner cannot treat ₹9,72,000 as guaranteed cash savings."
1. **Define:** A **business-case loss estimate** quantifies recurring operational leakage from existing defects to justify project investment.
2. **Explain How:** Multiply total annual quoted volume by historical error incidence and average financial impact per error, then examine sensitivity to conversion, variance, and behavioral adoption.
3. **Apply to CaterPro:** Fixed data from `SWE PS 1.png` gives $600\text{ annual events} \times 18\% = 108\text{ affected quotes} \times ₹9,000 = \mathbf{₹9,72,000/\text{year}}$ (`₹81,000/month`). Under `ASM-05`, we assume 1:1 quote-to-event conversion and prompt `PriceSchedule` updates.
4. **Justify / Limitation:** It is strictly an **estimate, not a guaranteed saving** because `"about 600"` is approximate, `18%` is retrospective, `₹9,000` is a mean hiding huge variance between lunches and weddings, not all quotes convert, and software recovers zero margin if staff bypass CaterPro (`R-02`) or Owner neglects master prices (`R-04`).

### Q2. "If CaterPro's illustrative size is 8.0 KLOC, why did your Basic COCOMO Organic calculation give ~21.3 person-months (~8 months) while your Project Plan schedules Go-Live in 32 working days?"
1. **Define:** **Basic COCOMO** is a 1981 parametric macro-model ($\text{Effort} = a \cdot \text{KLOC}^b$; $\text{Time} = c \cdot \text{Effort}^d$) calibrated on historical waterfall systems; **CPM** schedules concrete task durations defined for a specific team and scope.
2. **Explain How:** Basic COCOMO assumes full ground-up engineering without modern frameworks, reusable libraries, or pre-fixed task breakdowns, and explicitly notes in Day 23 p. 2 that it omits modern reuse/cloud/tooling factors.
3. **Apply to CaterPro:** Case Study 130 mandates exact task durations summing to `55 effort-days` and `32 working days` elapsed (`CPM`), whereas `8.0 KLOC` (`ASM-08`) is strictly an *illustrative QA denominator* for Defect Density—never the driver of CaterPro's CPM timeline.
4. **Justify / Limitation:** Understanding both prevents blind misuse of COCOMO: we respect Case Study 130's fixed 32-day schedule for planning while recognizing Basic COCOMO's conceptual lesson that larger, more constrained scopes (like jumping straight into a public Customer Portal) drive non-linear complexity and effort.

### Q3. "Why didn't you calculate a Net Present Value (NPV), Payback Period, or Return on Investment (ROI%) for CaterPro?"
1. **Define:** **ROI and Payback Period** compare quantified financial benefits against total project implementation and operating costs.
2. **Explain How:** Accurate cost budgeting requires combining Effort × loaded labour rate (`Day 23 §7`) plus hosting, licences, training, and risk-backed contingency.
3. **Apply to CaterPro:** Case Study 130 (`SWE PS 1.png`) supplies `₹9,72,000/year` annual error loss and task durations (`55 effort-days`), **not** developer salaries, vendor quotes, or cloud hosting bills.
4. **Justify / Limitation:** Per `AGENTS.md` §5.D (*"Do not invent project implementation costs or guaranteed ROI"*), fabricating fake rupee project costs to boast a synthetic ROI% would violate engineering honesty. Instead, we show what cost inputs the Owner would add to compute exact payback alongside the non-quantified double-booking risk reduction.

---

## 12. Chapter Summary & Quick Revision Notes

- **4 Metrics:** Size (`KLOC`/`FP`), Effort (`PM`), Duration (`Months/Days`), Cost (`₹`). **Effort ≠ Duration!**
- **5 Approaches:** Expert Judgment, Analogy, Bottom-Up Decomposition, Parametric (`COCOMO`), Three-Point (`PERT`).
- **Basic COCOMO Equations (Day 23 p. 2):**
  - $\text{Effort (PM)} = a \times (\text{KLOC})^b$; $\quad \text{Time (months)} = c \times (\text{Effort})^d$.
  - **Organic:** `2.4, 1.05, 2.5, 0.38` | **Semi-Detached:** `3.0, 1.12, 2.5, 0.35` | **Embedded:** `3.6, 1.20, 2.5, 0.32`.
  - $\text{Labour Cost} = \text{Effort} \times \text{Cost per PM}$.
- **CaterPro Financial Math:** $600 \times 18\% = 108\text{ quotes} \times ₹9,000 = \mathbf{₹9,72,000/\text{yr}}$ (`₹81,000/mo`) — **estimate, NOT promise**; **no fabricated dev cost/ROI**.
- **Customer Portal (`+25` dev days):** Deferred (`DEC-02`) because adding +78% timeline delays internal leakage recovery and amplifies security/staff-resistance risk.

---

## 13. Practice Questions with Full Solutions

### Question 1 (Day 23 Homework #1 — Basic COCOMO Calculation)
Estimate effort, development time, average staffing, and labour cost for a **`5 KLOC` Organic** Library Management System assuming a loaded rate of `₹80,000 / person-month`. Show every intermediate step.

**Solution:**
- **Coefficients (Organic):** $a = 2.4, b = 1.05, c = 2.5, d = 0.38$.
- **Step 1 (Effort):**
  $$5^{1.05} \approx 5.4190 \implies \text{Effort} = 2.4 \times 5.4190 = \mathbf{13.01\text{ person-months}}$$
- **Step 2 (Development Time):**
  $$\text{Time} = 2.5 \times (13.0056)^{0.38} = 2.5 \times 2.6508 = \mathbf{6.63\text{ months}}$$
- **Step 3 (Average Staffing):**
  $$\text{Avg Staff} = \frac{13.0056}{6.6269} \approx \mathbf{1.96 \approx 2\text{ people}}$$
- **Step 4 (Labour Cost):**
  $$\text{Labour Cost} = 13.01 \times ₹80,000 \approx \mathbf{₹10,40,800}$$ *(using unrounded $13.0056 \times 80,000 = ₹10,40,448$)*.

### Question 2 (CaterPro Sensitivity Check)
Suppose post-launch monitoring shows CaterPro only eliminates outdated-price errors on **75% of previously affected events** (because 25% of sales staff occasionally apply unlogged manual workarounds or Owner misses fast supplier price hikes), while annual volume is `520` events instead of `600`. Recompute the realized annual saving vs. the original `₹9,72,000` estimate.

**Solution:**
- Actual affected quotes at 18% error rate on `520` events: $520 \times 0.18 = 93.6$ events.
- Gross potential loss at `₹9,000/event`: $93.6 \times ₹9,000 = ₹8,42,400$.
- Realized saving at 75% adoption effectiveness: $₹8,42,400 \times 0.75 = \mathbf{₹6,31,800/\text{year}}$.
- **Insight:** Realized value drops by `₹3,40,200/yr` (`35%` lower than `₹9,72,000`), demonstrating vividly why `₹9,72,000` is an estimate dependent on volume and operational adoption (`R-02`, `R-04`)!

---

## 14. Source Traceability Log

| Concept / Data Point | Source Type | Exact Reference (File, Section, Page) |
|---|---|---|
| Size, Effort, Duration, Cost definitions & Effort≠Duration | `[College-Sourced]` | `Day_23_COCOMO_Effort_Estimation_and_Project_Risk_Management_Student_Book.pdf`, §1–2, p. 1 |
| 5 Estimation approaches (Expert, Analogy, Bottom-up, Parametric, 3-Point) | `[College-Sourced]` | `Day_23_..._Student_Book.pdf`, §3, pp. 1–2 |
| Basic COCOMO modes, equations, $a,b,c,d$ table, 10 KLOC CEMS example, Labour cost | `[College-Sourced]` | `Day_23_..._Student_Book.pdf`, §4–7, pp. 2–3 *(note: Day 23 p. 3 prints `≈ 9.1 months`, exact calc = `8.73 months`)* |
| Brooks' Law, Avg Staffing, Intermediate/COCOMO II overview | `[Supplementary SE Standard]` | Established SE literature (Brooks, Boehm) extending Day 23 §2 & §4–5 |
| CaterPro `600` events, `18%` outdated quotes, `₹9,000/event`, `+25d` portal | `[Case Study 130 Fixed Fact]` | `SWE PS 1.png`, `SWE PS 2.png`; `04_Business_Case_and_Scope_Decision.md` §2 |
| Loss estimate assumptions (`ASM-05`), `8.0 KLOC` benchmark (`ASM-08`), Portal deferral (`DEC-02`) | `[Project Assumption / Decision]` | `ASSUMPTIONS_REGISTER.md` (`ASM-05`, `ASM-08`), `DECISION_LOG.md` (`DEC-02`, `DEC-05`) |
