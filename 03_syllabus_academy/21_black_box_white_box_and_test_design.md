# Chapter 21: Black-Box & White-Box Testing, Test Design Techniques, and Regression Testing

| Metadata Field | Details |
|---|---|
| **Chapter Number** | Chapter 21 (Module IV — Software Testing and Quality Assurance) |
| **Official Syllabus Topics** | `4.6 White Box Testing`; `4.7 Black Box Testing`; `4.8 Regression Testing`; `4.9 Test Case Design` ([Module 4.png](../Syllabus/Module%204.png)) |
| **Primary College Source PDF(s)** | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf` (§1–11, pp. 1–5) · `Day_18` (§8, pp. 3–4) |
| **Related CaterPro Deliverables** | [05_Test_Plan_and_Evidence.md](../01_project_deliverables/05_Test_Plan_and_Evidence.md) (§3–8) · [06_state_booking_lifecycle.png](../01_project_deliverables/diagrams/06_state_booking_lifecycle.png) · [REQUIREMENTS_TRACEABILITY.md](../REQUIREMENTS_TRACEABILITY.md) |
| **Prerequisites / Next** | **Previous:** [Chapter 20: Testing Fundamentals & Levels](20_testing_fundamentals_vv_and_levels.md) · **Next:** [Chapter 22: SQA, Software Metrics & Maintenance](22_sqa_software_metrics_and_maintenance.md) |

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:

1. **Contrast** **Black-Box Testing** (specification-driven) and **White-Box Testing** (code-structure-driven) and explain why neither suffices alone.
2. **Design** minimal, non-redundant test sets using **Equivalence Partitioning (EP)** and **Boundary Value Analysis (BVA)** around numeric and date limits.
3. **Construct** complete **Decision Tables** for multi-condition business rules and verify mathematically that zero rule combinations are missed or conflicted.
4. **Derive** **State-Transition** test suites covering both permitted workflows and forbidden/illegal transitions.
5. **Compute** **Statement Coverage** and **Branch Coverage** percentages, diagnose why `100%` branch coverage still misses compound-condition bugs, and design focused **Regression Suites** distinct from **Smoke Tests**.
6. **Author** unambiguous **7-field test cases** (`Day 19 §8`) and defend every BVA, EP, Decision Table, and State test in **CaterPro (Case Study 130)**.

---

## 2. Prerequisite Knowledge

- **Chapter 10 & 13 (SRS & Measurable Requirements):** Test design derives inputs and expected outputs directly from clear FRs, NFRs, and business rules.
- **Chapter 19 (State-Machine Diagrams):** State-Transition Testing directly exercises the states, triggers, and guards defined on `EventBooking`.
- **Chapter 20 (Error–Defect–Failure, V&V & Testing Levels):** Understanding latent defects and where Unit/Integration/System tests run.

---

## 3. Absolute Beginner Explanation & Real-World Analogy

*(Level 1: Absolute Beginner Intuition)*

Imagine a student asks:
> *"Wait—CaterPro lets users enter between **20 and 1,000 guests**, pick an event date **3 to 365 days** ahead, and choose from **30 menu items**. That's millions of possible combinations! How can testers check all of them in just 6 days?"*

You **can't** test every number from `20` to `1,000` one by one! Trying random inputs wastes time while still missing edge errors. Instead, Software Engineers use **systematic test design techniques**—just like a careful **Car Mechanic** vs. a **Safety Inspector**:

1. **Black-Box vs. White-Box (Test Driver vs. Engine Mechanic):**
   - **Black-Box Testing** is like a **Test Driver** who never lifts the car's hood. They press the brake at 60 km/h, check if airbags deploy at collision limits, and verify the dashboard matches the owner's manual (*Requirements*).
   - **White-Box Testing** is like an **Engine Mechanic** who opens the hood to inspect every fuel pipe and electrical wire (*Source Code*). They ask: *"Did fuel actually flow through BOTH the winter-cold valve AND the hot-weather bypass during our test drives?"*
2. **Equivalence Partitioning & Boundary Value Analysis (Sorting Apples & Checking Fence Posts):**
   - If a roller coaster says *"Height 120 cm to 200 cm allowed"*, testing `155 cm`, `156 cm`, and `157 cm` tells you nothing new—they are in the **same middle group (Equivalence Partition)**.
   - Where do programmers actually make mistakes? **Right at the fence posts (`119`, `120`, `121` and `199`, `200`, `201`)!** That is **Boundary Value Analysis (BVA)**.
3. **Decision Table (Restaurant Combo Rulebook):**
   - When admission depends on **multiple simultaneous YES/NO rules** (*Valid ticket? + Age ≥ 18? + VIP pass?*), a grid ensures no combination gets forgotten.
4. **Regression Testing (Post-Repair Check):**
   - When a plumber fixes a leak under your kitchen sink, you don't just check the sink—you also flush the nearby bathroom tap to make sure fixing one pipe didn't accidentally break water pressure elsewhere!

---

## 4. Technical Definitions & Core Problem Solved

*(Level 2: Foundational Definitions)*

### 4.1 Black-Box vs. White-Box Testing (`Day 19 §1, p. 1`)

| Aspect (`Day 19 p. 1`) | Black-Box Testing | White-Box Testing |
|---|---|---|
| **Basis** | Requirements, SRS rules, and externally observable behavior | Internal code structure, statements, branches, conditions, paths, data flow |
| **Typical Question** | *"Does the feature behave correctly for these inputs?"* | *"Have important statements and branches actually been exercised?"* |
| **Who Performs It?** | Testers, developers, business analysts, end users (depending on level) | Usually developers or QA engineers with source-code access |
| **Finds Well** | Missing features, wrong business outputs, interface/requirement mismatches, boundary errors | Dead/unexecuted code, inverted `if/else` branch errors, control-flow defects |
| **Critical Limitation** | May miss hidden internal paths or secret backdoors in code | **May miss completely missing requirements**—if a developer forgot to code a rule at all, `100%` code coverage won't notice! |

> 💡 **Complementary Rule (`Day 19 p. 1`):** *"These approaches complement each other. Neither one alone guarantees that the software is defect-free."*

---

### 4.2 Core Test Design & Maintenance Testing Definitions (`Day 19 §2–7, pp. 1–5`)

| Technique | Formal Definition (`Day 19`) | Core Problem Solved |
|---|---|---|
| **Equivalence Partitioning (EP)** | Dividing input values into groups expected to be processed identically, testing one representative value per valid/invalid group. | Eliminates redundant brute-force testing across huge input ranges (`20..1,000`) while guaranteeing every distinct rule class is tested. |
| **Boundary Value Analysis (BVA)** | Selecting test values **at, just below, and just above** input limits (`min-1, min, min+1` and `max-1, max, max+1`). | Catches the #1 programmer mistake: off-by-one relational operator defects (`<` vs `<=`, `>` vs `>=`). |
| **Decision-Table Testing** | Tabular mapping of all meaningful combinations of input conditions to exact expected actions. | Prevents contradictory code paths and missing edge cases when 3–5 business rules interact simultaneously. |
| **State-Transition Testing** | Testing valid **and invalid/forbidden** transitions between entity states in response to triggers and guards. | Catches "zombie state" bugs (e.g., allowing a `Cancelled` or `Completed` booking to confirm again or hold capacity). |
| **Statement & Branch Coverage** | White-box metrics measuring % of executable statements and % of true/false decision outcomes run by tests. | Exposes dead code and untested `else` error handlers that black-box testing might overlook. |
| **Regression Testing** | Re-running selected existing tests after changes (bug fixes, new features, refactoring, config/dependency updates). | Ensures fixing Bug A or adding Feature B didn't silently break Feature C! |
| **Smoke Testing** | A quick sanity check of critical core functionality immediately after a build or deployment. | Saves QA time by blocking broken builds early; **part of** release hygiene, *not* a substitute for thorough regression! |

---

## 5. Deep Conceptual Mechanics, Reasoning & Principles

*(Level 3: Engineering Mechanics)*

### 5.1 Equivalence Partitioning & Boundary Value Analysis Together (`Day 19 §2–3`)

Think of EP and BVA as a **two-step precision filter**:
1. **Step 1 (EP — Carve the Map):** Identify every valid and invalid range—**plus invalid format/type classes** (`"two"` or blank, `Day 19 p. 2`).
   - *Important Principle (`Day 19 p. 2`):* Pick any normal representative from inside each partition because it represents that group, **and create separate partitions whenever different sub-ranges trigger different business rules!**
   - *Example:* In CaterPro, `20–149` guests routes to **Standard Teams**, while `150–1,000` guests routes to the **Large Kitchen Team** (`ASM-02`). Treating `20–1,000` as *one* giant valid partition would be wrong because `85` and `400` trigger different kitchen team routing! So they MUST be two distinct valid partitions (`EP-G2` and `EP-G3`).
2. **Step 2 (BVA — Hammer Every Edge):** Wherever two partitions touch, test **`boundary - 1`**, **`boundary`**, and **`boundary + 1`**.
   - ⚠️ **Day 19 Precision Warning (`p. 2`):** *"Be precise about whether the input represents registered students, available seats, or requested attendees."* Ambiguity about what the variable measures produces wrong boundary numbers!

### 5.2 Decision-Table Construction & Multi-Failure Priority (`Day 19 §4, p. 2`)

How do you build a clean Decision Table?
1. List all independent **Conditions (`C1..Cn`)** as rows in the top half.
2. List all system **Actions (`A1..Am`)** as rows in the bottom half.
3. Enumerate condition value columns (`Yes`/`No` or tier labels), collapsing identical-outcome sub-branches using **don't-care (`—`)** carefully.
4. **Check Multi-Failure Precedence (`Day 19 p. 2`):** What happens if *two* or *three* conditions fail simultaneously (e.g., Registration is closed **AND** Event is full)? Product owners and analysts must specify exact priority order (e.g., validate guest/date bounds *before* checking team availability) so developers and QA never disagree on error messages!

### 5.3 White-Box Coverage Mechanics & The Compound-Condition Trap (`Day 19 §6, p. 3`)

Look closely at Day 19's exact CEMS code snippet (`p. 3`):
```text
1. if registrationOpen AND hasCapacity:
2.     createRegistration()
3. else:
4.     rejectRegistration()
```

Let's analyze **Statement Coverage** vs. **Branch Coverage** vs. **Condition Combinations**:
- **Statement Coverage:** Must execute lines `1`, `2`, `3/4` at least once. Requires **2 tests**: `(open=T, cap=T)` → hits line `2`; `(open=F, cap=F)` → hits line `4`.
- **Branch Coverage:** Must exercise both the **`True`** outcome (`line 1 → line 2`) and **`False`** outcome (`line 1 → line 4`) of the `if` decision. Those same **2 tests** achieve **`100%` Branch Coverage**!
- **NOW WATCH THE TRAP (`Day 19 p. 3`):**
  Suppose a sleepy developer accidentally coded `if registrationOpen OR hasCapacity:` instead of `AND`!
  - Test 1: `(open=T, cap=T)` → True branch runs `createRegistration()` (**Pass**).
  - Test 2: `(open=F, cap=F)` → False branch runs `rejectRegistration()` (**Pass**).
  - **You now have `100%` Statement Coverage AND `100%` Branch Coverage—and the bug (`OR` instead of `AND`) STILL ESCAPED!** Why? Because neither test checked `(open=T, cap=F)` or `(open=F, cap=T)`!
  - That proves Day 19's golden warning word-for-word (`p. 3`): *"Branch coverage does not guarantee that every possible combination of conditions or every execution path has been tested."*

### 5.4 Regression Suite Selection & Strong Test Case Standard (`Day 19 §7–8`)

Whenever software changes, you **cannot** always afford to re-run 5,000 manual tests overnight, yet running zero tests risks silent breakage. Day 19 (§7, p. 3) gives **6 explicit rules for selecting a regression suite**:
1. Prioritize tests around the **changed component and its direct dependencies**.
2. Include **critical business workflows** and **high-impact failure cases**.
3. **Reuse stable automated tests** wherever practical.
4. Include **integration tests** where components communicate (`ICapacityQuery`, `IPriceLookup`).
5. Run **broader regression checks** before major releases.
6. **Maintain expected results & test data** as requirements evolve (stale test assertions destroy trust!).

#### Anatomy of a Strong Test Case (`Day 19 §8, pp. 3–4`)
Every test case needs **7 exact fields** (`Test ID & title`, `Requirement / risk`, `Preconditions`, `Steps & inputs`, `Expected result`, `Actual result`, `Status & evidence`)—with **specific, observable expected results** (`"The system rejects registration, displays 'Event is full', and creates no new registration record"`, NEVER *"It should work"*!).

---

## 6. Mathematical Formulas & Step-by-Step Worked Examples

*(Quantitative Section — Exact Formulas & Verification Math)*

### Formula 1: Statement Coverage (`Day 19 §6, p. 3`)

$$\text{Statement Coverage (\%)} = \frac{\text{Number of Executable Statements Exercised}}{\text{Total Number of Executable Statements}} \times 100\%$$

**Worked Example A (`Day 19 §6, p. 3`):**
A method has **10** executable statements. Your test suite exercises **8** of them.

$$\text{Statement Coverage} = \frac{8}{10} \times 100\% = \mathbf{80.0\%}$$

### Formula 2: Branch (Decision) Coverage (`Day 19 §6, p. 3` + `[Supplementary SE Standard]`)

$$\text{Branch Coverage (\%)} = \frac{\text{Number of Decision Outcomes Exercised (True + False)}}{\text{Total Number of Decision Outcomes}} \times 100\%$$

**Worked Example B — CaterPro `validateRulesAndAllocate()` Snippet (`[Supplementary White-Box Illustration]`):**
Suppose `BookingValidator` contains 2 `if/else` decisions (**4 total branch outcomes**: `D1-True`, `D1-False`, `D2-True`, `D2-False`) and **8** executable statements:
```python
def allocateTeam(guestCount, largeTeamFree, stdTeamsFree):  # S1
    if guestCount >= 150:                                   # S1 (D1)
        if largeTeamFree:                                   # S2 (D2)
            return "LOCK_LARGE"                             # S3
        else:
            return "CONFLICT_LARGE"                         # S4
    else:
        if stdTeamsFree > 0:                                # S5 (D3)
            return "LOCK_STD"                               # S6
        else:
            return "CONFLICT_STD"                           # S7
```
*(Wait: notice there are **3** decisions `D1, D2, D3` = **$3 \times 2 = 6$ branch outcomes**, and **7** executable executable lines `S1..S7` inside the function body!)*
Suppose we run **only 2 tests**:
- `T1`: `(guestCount=200, largeTeamFree=True, stdTeamsFree=2)` → executes `S1(D1-T) → S2(D2-T) → S3` (`3` statements, `2` branch outcomes).
- `T2`: `(guestCount=80, largeTeamFree=False, stdTeamsFree=1)` → executes `S1(D1-F) → S5(D3-T) → S6` (`3` more unique lines `S5, S6` + `S1` already hit, `2` more branch outcomes).
- **Statement Coverage** after `T1+T2`: $\{S1, S2, S3, S5, S6\} = 5$ out of $7$ statements $\implies \frac{5}{7} \times 100\% = \mathbf{71.4\%}$.
- **Branch Coverage** after `T1+T2`: $\{D1\text{-}T, D2\text{-}T, D1\text{-}F, D3\text{-}T\} = 4$ out of $6$ outcomes $\implies \frac{4}{6} \times 100\% = \mathbf{66.7\%}$.
- **Missing Cases Exposed:** Both conflict branches (`D2-F`: Large Team already booked → `CONFLICT_LARGE`, and `D3-F`: Standard Teams full → `CONFLICT_STD`) were **0% tested**! Adding `T3` (`guestCount=200, largeTeamFree=False`) and `T4` (`guestCount=80, stdTeamsFree=0`) hits `S4` and `S7` (`7/7 = 100%` statements) and `D2-F`, `D3-F` (`6/6 = 100%` branches)!

### Formula 3: Decision-Table Completeness Proof ($2^n$ Rule Verification) (`[Supplementary SE Standard]`)

For $n$ binary conditions (`Yes`/`No`), total theoretical combinations $= 2^n$. Every `—` (*don't-care*) spanning $k$ binary conditions collapses $2^k$ raw rows into 1 merged rule.

**Worked Proof — CaterPro's 8-Rule Kitchen-Capacity Decision Table (`DT-R1`–`DT-R8`, `05_Test_Plan` §5):**
CaterPro has **5 binary-equivalent conditions** (`C1`: Guest Valid, `C2`: Date Valid, `C3`: Tier `Std` vs `Large`, `C4`: Slot Free, `C5`: Advance `≥25%`) $\implies 2^5 = \mathbf{32\text{ total combinations}}$:

| Rule ID | Condition Pattern (`C1..C5`) | Don't-Cares (`k`) | Combinations Covered ($2^k$) |
|---|---|---|---|
| `DT-R1` | `No, —, —, —, —` | `4` (`C2..C5`) | $2^4 = 16$ |
| `DT-R2` | `Yes, No, —, —, —` | `3` (`C3..C5`) | $2^3 = 8$ |
| `DT-R3` | `Yes, Yes, Std, Yes, No` | `0` | $2^0 = 1$ |
| `DT-R4` | `Yes, Yes, Std, Yes, Yes` | `0` | $2^0 = 1$ |
| `DT-R5` | `Yes, Yes, Std, No, —` | `1` (`C5`) | $2^1 = 2$ |
| `DT-R6` | `Yes, Yes, Large, Yes, No` | `0` | $2^0 = 1$ |
| `DT-R7` | `Yes, Yes, Large, Yes, Yes` | `0` | $2^0 = 1$ |
| `DT-R8` | `Yes, Yes, Large, No, —` | `1` (`C5`) | $2^1 = 2$ |
| **Total** | **8 Mutually Exclusive Rules** | — | **$16 + 8 + 1 + 1 + 2 + 1 + 1 + 2 = \mathbf{32\text{ of }32}$ (100% Complete!)** |

*Engineering Verification:* Because every pair of rules differs on at least one explicit condition and sums exactly to $32$, **zero gaps and zero contradictions exist** in CaterPro's booking rules!

### Formula 4: Standard Boundary Value Count (`[Supplementary SE Standard]` + `Day 19 §3`)

- For a single closed interval $[\min, \max]$, **3-value-per-edge BVA** tests:
  - Lower boundary: $\{\min - 1,\ \min,\ \min + 1\}$ (`3` points)
  - Upper boundary: $\{\max - 1,\ \max,\ \max + 1\}$ (`3` points)
  - Optional interior nominal value (`+1` point, overlapping EP)
- **CaterPro Guest Count Piecewise Boundaries (`ASM-02`: `[20..149]` Standard, `[150..1,000]` Large):**
  - Edge 1 (`20`): `19, 20, 21` (`3` cases)
  - Edge 2 (`149|150` tier boundary): `149, 150, 151` (`3` cases — note `149` is both upper Standard and `150 - 1`!)
  - Edge 3 (`1,000`): `999, 1000, 1001` (`3` cases)
  - **Total distinct Guest Count BVA cases = $3 + 3 + 3 = \mathbf{9}$ (`TC-BVA-G01`–`G09`)!**
- **CaterPro Event Date Lead Time (`ASM-03`: `[T0 + 3d .. T0 + 365d]`):**
  - Lower edge (`+3d`): `T0+2d, T0+3d, T0+4d` (`3` cases)
  - Upper edge (`+365d`): `T0+364d, T0+365d, T0+366d` (`3` cases)
  - **Total distinct Event Date BVA cases = $3 + 3 = \mathbf{6}$ (`TC-BVA-D01`–`D06`)!**

---

## 7. Practical Examples

*(Level 4: Real-World Application)*

### 7.1 General Example (Unrelated to CaterPro) — Student Exam Marks Entry (`Day 19 §12 Q1, p. 5`)

Suppose a university marks portal accepts integer marks from **`0` to `100`**, where `< 40` = Fail, `40–74` = Pass, `75–100` = Distinction:
- **EP Partitions (`5` partitions):** Invalid Low (`-5`), Fail (`22`), Pass (`58`), Distinction (`88`), Invalid High (`105`), plus Format Invalid (`"eighty"` / blank).
- **BVA Points across all edges (`0`, `40`, `75`, `100`):** `-1, 0, 1` · `39, 40, 41` · `74, 75, 76` · `99, 100, 101` → **12 crisp boundary values** catching every `<` vs `<=` grading mistake!

### 7.2 College Note Example — `CEMS` Complete Test Suite (`Day 19 §2–7, pp. 1–3`)

From `Day 19` (pp. 1–3):
1. **EP (Attendee count `1–4`, `§2, pp. 1–2`):** Valid `1–4` (`2` → Accept); Invalid `< min` (`0` → Reject); Invalid `> max` (`5` → Reject); Invalid format (`"two"` or blank → Reject).
2. **BVA (`§3, p. 2`):** Attendee limits `1–4` → `0, 1, 2, 4, 5`; Event capacity `100` → `99, 100, 101`.
3. **Decision Table (`§4, p. 2`):** 3 conditions (`Registration open?`, `Capacity available?`, `Already registered?`):
   - `(Y, Y, N)` → Allow; `(N, Y, N)` → Reject closed; `(Y, N, N)` → Reject full; `(Y, Y, Y)` → Prevent duplicate; `(N, N, N)` → Reject with prioritized message.
4. **State-Transition Testing (`§5, pp. 2–3`):** Valid (`Draft → Published → Registration Open → Registration Closed → Completed`) **plus forbidden** (`Completed` + new registration → No transition, rejected!).
5. **Regression Selection (`§7, p. 3`):** After adding a **Waitlist** feature to CEMS registration, rerun ordinary registration, full-event rejection, duplicate prevention, organizer attendee lists, cancellation, and notifications.

### 7.3 Direct CaterPro (Case Study 130) Application

All test designs below map directly from [05_Test_Plan_and_Evidence.md](../01_project_deliverables/05_Test_Plan_and_Evidence.md) (§3–8) and [REQUIREMENTS_TRACEABILITY.md](../REQUIREMENTS_TRACEABILITY.md) *(with numeric boundaries transparently governed by `ASM-02`, `ASM-03`, `ASM-04`)*:

#### A. Equivalence Partitioning Across CaterPro Domains (`05_Test_Plan` §3)
- **Guest Count (`ASM-02`):** `EP-G1 (≤19: 10 → Reject)`, `EP-G2 (20–149: 85 → Standard Team)`, `EP-G3 (150–1,000: 400 → Large Team)`, `EP-G4 (≥1,001: 1,500 → Reject)`, `EP-G5 (non-int "two hundred"/120.5 → Reject)`.
- **Event Date (`ASM-03`):** `EP-D1 (≤T0+2d: T0+1d → Reject)`, `EP-D2 (T0+3d..T0+365d: T0+45d → Accept)`, `EP-D3 (≥T0+366d: T0+400d → Reject)`.
- **Advance Deposit (`ASM-04`):** `EP-P1 (≤0: -500 → Reject)`, `EP-P2 (0.01%–24.99%: 15% → Hold Provisional)`, `EP-P3 (25%–100%: 30% → Confirm Eligible)`, `EP-P4 (>100%: 110% → Reject overpayment)`.

#### B. Boundary Value Analysis (`05_Test_Plan` §4)
- **Guest Count BVA (`9` cases):**
  - `19` (`TC-BVA-G01`: Reject) · `20` (`G02`: Standard) · `21` (`G03`: Standard)
  - **`149` (`G04`: Standard — must NOT consume Large Team!)** · **`150` (`G05`: switches to sole Large Kitchen Team!)** · `151` (`G06`: Large)
  - `999` (`G07`: Large) · `1,000` (`G08`: Large) · `1,001` (`G09`: Reject)
- **Event Date BVA (`6` cases):**
  - `T0+2d` (`TC-BVA-D01`: Reject) · `T0+3d` (`D02`: Accept) · `T0+4d` (`D03`: Accept) · `T0+364d` (`D04`: Accept) · `T0+365d` (`D05`: Accept) · `T0+366d` (`D06`: Reject).

#### C. Kitchen-Capacity Decision Table (`DT-R1`–`DT-R8`, `05_Test_Plan` §5)

| Rule | C1: Guests `20–1000`? | C2: Date `3–365d`? | C3: Tier | C4: Team Free? | C5: Advance `≥25%`? | A1: Booking Result | A2: Capacity Action | A3: Checklist (`FR-08`)? |
|---|---|---|---|---|---|---|---|---|
| `DT-R1` | **No** | — | — | — | — | **Reject** | None | No |
| `DT-R2` | Yes | **No** | — | — | — | **Reject** | None | No |
| `DT-R3` | Yes | Yes | Std (`20–149`) | **Yes** (`≥1/2`) | **No** | **`PROVISIONAL`** (48h) | `HELD` 1 Std | No |
| `DT-R4` | Yes | Yes | Std (`20–149`) | **Yes** (`≥1/2`) | **Yes** | **`CONFIRMED`** | **`LOCKED` 1 Std** | **Yes** |
| `DT-R5` | Yes | Yes | Std (`20–149`) | **No** (`2/2` busy) | — | **Reject (Full)** | Suggest Alt Date | No |
| `DT-R6` | Yes | Yes | **Large (`150–1000`)** | **Yes** (`1/1`) | **No** | **`PROVISIONAL`** (48h) | `HELD` Large | No |
| `DT-R7` | Yes | Yes | **Large (`150–1000`)** | **Yes** (`1/1`) | **Yes** | **`CONFIRMED`** | **`LOCKED` Large** | **Yes** |
| `DT-R8` | Yes | Yes | **Large (`150–1000`)** | **No** (`1/1` busy) | — | **Reject (Full)** | **Block Double-Book** | No |

#### D. State-Transition Tests Mapped to CaterPro's State Machine (`06_state_booking_lifecycle.png`)

![CaterPro Booking Lifecycle State Machine](../01_project_deliverables/diagrams/06_state_booking_lifecycle.png)

- **Valid Transitions (`TC-ST-01`–`05`):** `Quoted → Provisional` (`HELD` 48h); `Quoted → Expired` (`>7d`); `Provisional → Confirmed` (`LOCKED` + `EventChecklist`); `Provisional → Cancelled/Expired` (`RELEASED`); `Confirmed → InPreparation → Completed`.
- **Forbidden Transition (`TC-ST-06`):** Attempting `confirmBooking()` or adding a new payment on `Completed` or `Cancelled` booking → rejected cleanly with immutable state!

#### E. CaterPro Regression Selection Scenario (`Day 19 §7` Applied)
Suppose after Go-Live, the Catering Owner hires a **second Large Kitchen Team** and changes `ASM-02`'s Large threshold from `150` to `200` guests (`Maintenance Change`):
- **Smoke Test First:** Login → view schedule → create 1 draft quote → confirm 1 test booking works.
- **Targeted Regression Suite (`Day 19 §7` Rules):**
  1. **Changed Component:** Rerun updated `TC-BVA-G04..G06` around `199, 200, 201` + `DT-R3..R8` verifying `2/2` Large Teams lock properly (`NFR-05` 100-thread race test modified for `2` Large slots: `2` succeed, `98` get `409`!).
  2. **Dependencies / Integration:** Rerun `QuotationService → ICapacityQuery` (`TC-NFR01-01`, `TC-FR02-01`) to verify `QuotationService` remained 100% intact despite `CapacityService` change!
  3. **Core Critical Flows:** Rerun `TC-FR03-01` (snapshot lock), `TC-FR07-02` (`<25%` advance block), `TC-FR08-01` (checklist auto-gen).

---

## 8. Comparisons, Advantages & Limitations

*(Level 4: Critical Analysis)*

| Technique | Best Strength | Core Limitation |
|---|---|---|
| **Equivalence Partitioning** | Shrinks massive domains into handful of clean classes (`EP-G1..G5`). | Misses off-by-one bugs at partition borders if used without BVA. |
| **Boundary Value Analysis** | Catches `90%+` of range-limit typos (`149 vs 150`, `<3 vs <=3`). | Does **not** test multi-variable interactions (e.g., *Valid guests + Valid date + <25% advance*). |
| **Decision Table** | Captures multi-rule combinations (`DT-R1..R8`) exhaustively. | Grows exponentially ($2^n$) if you dump 10+ conditions without splitting sub-tables. |
| **State-Transition Testing** | Guarantees illegal lifecycle paths (`Completed → Confirmed`) fail safely. | Doesn't catch numeric math or UI field validation flaws inside a single screen. |
| **White-Box Branch Coverage** | Finds dead `else` error paths and unhandled exceptions. | Blind to missing requirements and compound-condition (`A && B`) short-circuit masks! |

---

## 9. Common Misconceptions & Examination Mistakes

1. **Stopping at `EP` Without Testing Boundaries (`Day 19 §2–3`):**
   - *Trap:* Testing `85` guests and `400` guests (`EP`) and concluding guest-count routing works—completely missing `DEF-02` at **`150`**!
2. **Ambiguous Boundary Definition (`Day 19 §3, p. 2`):**
   - *Trap:* Mixing up *"already booked guests"* vs. *"requested guests"* vs. *"remaining capacity"* when writing `99, 100, 101`! Always name the exact field (`guestCount`).
3. **Only Testing Permitted State Transitions (`Day 19 §5, p. 3`):**
   - *Trap:* Writing `TC-ST-01..05` (happy lifecycle) and forgetting `TC-ST-06` (attempting to re-confirm a `Cancelled` or `Completed` booking!).
4. **Claiming `100%` Branch Coverage Means `100%` Condition/Path Coverage (`Day 19 §6, p. 3`):**
   - *Trap:* Assuming `(T, T)` and `(F, F)` on `if (A && B)` tested every condition—actually `(T, F)` and `(F, T)` were never checked!
5. **Equating Smoke Testing with Regression Testing (`Day 19 §7, p. 3`):**
   - *Trap:* Saying *"We clicked login and created one quote, so regression passed."* Smoke testing is only a rapid build-health check; regression specifically verifies existing workflows & dependencies near a change!
6. **Writing Vague Expected Results (`Day 19 §8, p. 4`):**
   - *Trap:* Writing *"Expected: System handles error properly."*
   - *Fix:* Specify exact status, message, and database side effect: *"Expected: Returns HTTP 409 Conflict, displays 'Large Kitchen Team already booked on 2027-02-14', creates 0 CapacityAllocation rows."*

---

## 10. Engineering-Level Insights & Judgement

*(Level 5: Professional Engineering Judgement)*

1. **Why Black-Box & White-Box Converge in CaterPro:**
   Notice that CaterPro's black-box **Guest Count BVA (`149/150/151`)** and **Decision Table (`DT-R1..R8`)** naturally exercise almost all branches of `CapacityService.validateRulesAndAllocate()` (`White-Box`). However, *database deadlock/exception rollback branches* inside `BookingService` (`TC-05` in Day 18, `DEF-06` pattern) are easiest to verify by inspecting the `try/catch/rollback` blocks via **White-Box** review and fault-injection integration tests!
2. **Traceability Proves Zero Orphaned Requirements (`REQUIREMENTS_TRACEABILITY.md`):**
   In CaterPro, `FR-04` maps to `9` Guest BVA + `6` Date BVA + `8` Decision Table cases = **`23` systematically derived test cases**, ensuring not a single rule in `BR-01`–`BR-06` rests on guesswork.
3. **Regression Maintainability (`Day 19 §7, p. 3`):**
   Keeping `ASM-02` (`150`) and `ASM-04` (`25%`) as documented, centralized business constants—rather than scattering magic numbers across 15 UI pages—means updating regression expected values takes minutes instead of days.

---

## 11. Difficult Viva Questions & Detailed Model Answers

*(Using the Day 30 4-Part Viva Defence Pattern)*

### Q1: *"Why did you test `19, 20, 21`, `149, 150, 151`, and `999, 1000, 1001` for Guest Count instead of testing random numbers? And where did `20`, `150`, and `1,000` come from?"*
- **1. Define:** **Equivalence Partitioning (EP)** groups inputs sharing identical system behavior, while **Boundary Value Analysis (BVA)** probes values **at, just below, and just above** partition edges where off-by-one defects cluster (`Day 19 §2–3, pp. 1–2`).
- **2. Explain How:** A developer using `>` instead of `>=` passes every interior EP test (`85`, `400`) yet fails right on the boundary (`20`, `150`, `1,000`).
- **3. Apply to CaterPro:** Because `SWE PS 1.png` mentions *one Large Kitchen Team* and weddings vs. lunches without exact numbers, we explicitly documented realistic thresholds in `ASSUMPTIONS_REGISTER.md` (`ASM-02`: `20–149` Standard, `150–1,000` Large)—never disguising assumptions as given facts (`AGENTS.md` §9). Testing `149, 150, 151` (`TC-BVA-G04..G06`) catches `DEF-02` immediately if `> 150` was coded instead of `>= 150`!
- **4. Justify / Limitation:** BVA catches single-variable threshold defects efficiently with just 9 values instead of 981; however, BVA alone doesn't test interacting conditions (`guestCount` + `date` + `advance %`), which is why we pair it with our Decision Table (`DT-R1..R8`).

### Q2: *"Walk me through `DT-R8` vs. `DT-R6` in your Kitchen-Capacity Decision Table (`05_Test_Plan` §5) and explain why `DT-R5` and `DT-R8` have a dash (`—`) for Advance Payment."*
- **1. Define:** **Decision-Table Testing** (`Day 19 §4, p. 2`) maps combinations of independent business conditions (`C1..C5`) to exact system actions (`A1..A3`). A dash (`—`) marks a **don't-care condition** whose value cannot change the outcome.
- **2. Explain How:** When multiple conditions can fail simultaneously (`Day 19 p. 2`), defining precedence prevents wasted work and contradictory messages.
- **3. Apply to CaterPro:** In `DT-R6`, `C3=Large`, `C4=Free (Yes)`, `C5=Advance (<25%, No)` → creates a **`PROVISIONAL`** 48-hour hold (`HELD`), awaiting deposit. In `DT-R8`, `C3=Large`, `C4=Busy (No)` → **immediately rejects & blocks double-booking**, regardless of whether the customer offers 25% or 100% advance (`C5 = —`)! Taking money for an already-booked sole Large Kitchen Team would be catastrophic.
- **4. Justify / Trade-off:** Collapsing `32` (`2^5`) theoretical combinations into `8` exhaustive rules (`16+8+1+1+2+1+1+2 = 32`) guarantees 100% rule coverage without test bloat; if the Owner later allows *waitlisting* on busy dates, only `DT-R5` and `DT-R8` actions need updating.

### Q3: *"If a CaterPro unit test suite achieves 100% Statement Coverage AND 100% Branch Coverage on `canConfirm(advanceValid && teamAvailable)`, does that prove the logic is bug-free?"*
- **1. Define:** **Statement Coverage** measures `%` of executable lines run; **Branch Coverage** measures `%` of `true`/`false` decision outcomes executed (`Day 19 §6, p. 3`).
- **2. Explain How:** As Day 19 (§6, p. 3) warns explicitly, Branch Coverage tests *overall decision outcomes*, NOT *every individual sub-condition combination* inside a compound boolean like `A && B`!
- **3. Apply to CaterPro:** If someone mistakenly writes `if (advanceValid || teamAvailable)` instead of `&&`, running Test 1 `(True, True)` hits the `True` branch (`100%` statements) and Test 2 `(False, False)` hits the `False` branch (`100%` branch coverage)—while completely failing to catch `(True, False)` where a client pays 50% advance even though the Large Kitchen Team is **already booked**!
- **4. Justify / Limitation:** That is precisely why White-Box Branch Coverage must be paired with Black-Box **Decision Tables (`DT-R3..R8`)**, which explicitly test `(advance=Yes, teamFree=No)` and `(advance=No, teamFree=Yes)` independently!
- **Examiner Follow-Up Trap:** *"What white-box criterion goes beyond Branch Coverage to catch `A || B` vs `A && B`?"* → **Condition Coverage / MC/DC** (`[Supplementary SE Standard]`: testing each atomic sub-condition's independent effect on the decision outcome!).

### Q4: *"After Go-Live, we fix a bug in `EventChecklist` generation or update Master Prices (`FR-01`). How do you choose a Regression Suite—and how is it different from a Smoke Test?"*
- **1. Define:** **Regression Testing** re-runs targeted existing tests after any fix, feature, config, or dependency change to verify existing behavior wasn't broken; a **Smoke Test** is a rapid, shallow sanity check verifying critical launch functionality after a build (`Day 19 §7, p. 3`).
- **2. Explain How:** A Smoke Test tells you *"Did the build boot without crashing?"* whereas a Regression Suite systematically protects changed modules, coupled callers, and critical business invariants.
- **3. Apply to CaterPro:** If `ChecklistService` (`FR-08`) is modified, Smoke Testing verifies login + creating 1 booking, while our **Regression Suite** re-runs `TC-FR08-01..02`, `TC-FR05-01` (because `BookingService` invokes `createChecklistForBooking()` inside the confirmation transaction!), `TC-ST-03` (confirmation state transition), and `TC-NFR05-01` (ensuring checklist changes didn't disrupt the atomic lock rollback!).
- **4. Justify / Trade-off:** Selecting risk-prioritized dependent tests balances limited testing windows (`Activity G = 6d`) against safety; running *only* a smoke test risks silent regressions in adjacent modules, while running *every* manual UI test for every tiny change wastes team bandwidth.

---

## 12. Chapter Summary & Quick Revision Notes

- **Black-Box vs. White-Box (`Day 19 §1`):** Spec/behavior (no code) vs. internal structure/branches (with code). Complementary—neither suffices alone!
- **Equivalence Partitioning (`§2`):** Group equivalent valid/invalid/format values; split whenever sub-ranges trigger distinct rules (`20–149` Std vs `150–1,000` Large).
- **Boundary Value Analysis (`§3`):** Test `edge-1, edge, edge+1` (`19/20/21`, `149/150/151`, `999/1000/1001`, `+2/+3/+4d`, `+364/+365/+366d`). Clarify exact meaning of input variable!
- **Decision Tables (`§4`):** Map interacting rules + define multi-failure precedence (`DT-R1..R8` covers $32/32$ combinations cleanly).
- **State-Transition Testing (`§5`):** Verify **both** permitted transitions AND forbidden transitions (`TC-ST-06`).
- **White-Box Metrics (`§6`):**
  - $\text{Statement \%} = \frac{\text{Executed Statements}}{\text{Total Statements}} \times 100$
  - $\text{Branch \%} = \frac{\text{Executed True/False Outcomes}}{\text{Total Outcomes}} \times 100$
  - *Trap:* `100%` Branch Coverage ≠ all compound condition combinations (`A && B`) or all paths!
- **Regression vs. Smoke (`§7`):** Smoke = quick build sanity check; Regression = targeted re-verification of changed module + dependencies + critical workflows.
- **7-Field Strong Test Case (`§8`):** ID/title, Req/risk, Preconditions, Steps/inputs, Specific observable Expected Result, Actual Result, Status/Evidence.

---

## 13. Practice Questions with Full Solutions

### Question 1 (EP & BVA Calculation — Beginner)
From `Day 19` §12 Q1 (p. 5): Design Equivalence Partitions and Boundary Value test inputs for a student marks-entry field accepting whole integers from **`0` to `100`**.

**Solution:**
- **Equivalence Partitions (4):**
  - `EP-1` (Invalid Low `< 0`): `-10` → Reject (*"Marks cannot be negative"*)
  - `EP-2` (Valid `0–100`): `55` → Accept & save marks
  - `EP-3` (Invalid High `> 100`): `125` → Reject (*"Marks cannot exceed 100"*)
  - `EP-4` (Invalid Format): `"abc"` or `72.5` or blank → Reject (*"Enter whole integer 0–100"*)
- **Boundary Value Analysis (`6` core edge values + `1` nominal):**
  - Lower edge (`0`): **`-1`** (Reject), **`0`** (Accept), **`1`** (Accept)
  - Upper edge (`100`): **`99`** (Accept), **`100`** (Accept), **`101`** (Reject)

### Question 2 (Decision Table — Intermediate)
From `Day 19` §12 Q2 (p. 5): Build a Decision Table for a user login screen with 3 binary conditions: `Username valid?` (`Y/N`), `Password matches?` (`Y/N`), `Account locked?` (`Y/N`), assuming locked accounts are always blocked with a lock warning even if credentials match. Verify that all $2^3 = 8$ combinations are covered!

**Solution:**

| Condition / Action | `R1` | `R2` | `R3` | `R4` |
|---|---|---|---|---|
| **C1: Username valid?** | No | Yes | Yes | Yes |
| **C2: Password matches?** | — | — | No | Yes |
| **C3: Account locked?** | — | Yes | No | No |
| **Expected Action** | Reject: *"Invalid credentials"* | Reject: *"Account locked; contact Admin"* | Reject: *"Invalid credentials"* (increment fail count) | **Allow Login → Dashboard** |
| **Combinations Covered** | $2^2 = 4$ | $2^1 = 2$ | $2^0 = 1$ | $2^0 = 1$ |

**Completeness Check:** $4 + 2 + 1 + 1 = \mathbf{8 = 2^3}$ combinations covered with zero ambiguity! *(Note: `R1` and `R3` deliberately show identical generic `"Invalid credentials"` messages to prevent username enumeration security leaks!)*

### Question 3 (White-Box Coverage & Compound Conditions — Advanced)
Consider `Day 19` §12 Q4 (p. 5) applied to CaterPro:
```python
def applyEarlyDiscount(guestCount, daysBeforeEvent):
    if guestCount >= 200 and daysBeforeEvent >= 60:   # Line 1 (Decision D1)
        discount = 0.05                               # Line 2
    else:
        discount = 0.00                               # Line 3
    return discount                                   # Line 4
```
1. Propose 2 tests achieving **100% Statement Coverage** and **100% Branch Coverage** (`4/4` statements, `2/2` branch outcomes).
2. Show mathematically why those 2 tests still fail to catch a bug if the developer accidentally coded `or` instead of `and` on Line 1, and name the exact 2 additional tests needed!

**Solution:**
1. **Tests for 100% Statement & Branch Coverage:**
   - `T1: (guestCount=250, daysBeforeEvent=90)` → `D1 = True` → executes Lines `1, 2, 4` (`True` branch).
   - `T2: (guestCount=50, daysBeforeEvent=10)` → `D1 = False` → executes Lines `1, 3, 4` (`False` branch).
   - Coverage: Statements = `4/4 = 100%`; Branches = `2/2 = 100%`.
2. **Why `or` Bug Escapes & Required Extra Tests:**
   - With `or` instead of `and`, `T1` (`T or T = T`) and `T2` (`F or F = F`) produce identical `0.05` and `0.00` outputs!
   - Adding **`T3: (guestCount=250, daysBeforeEvent=10)`** `(T, F)` and **`T4: (guestCount=50, daysBeforeEvent=90)`** `(F, T)` immediately exposes `0.05` vs expected `0.00`, catching the `or` defect!

---

## 14. Source Traceability Log

| Concept / Fact in Chapter 21 | Source Classification | Exact Reference |
|---|---|---|
| Black-box vs. White-box comparison table & complementary rule | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §1, p. 1 |
| Equivalence Partitioning, CEMS 1–4 attendee example, selection & sub-rule nuance | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §2, pp. 1–2 |
| Boundary Value Analysis, CEMS 1–4 & capacity 100 examples, variable precision warning | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §3, p. 2 |
| Decision-Table Testing, CEMS 3-condition table, multi-failure message priority rule | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §4, p. 2 |
| State-Transition Testing, CEMS state table, mandatory testing of forbidden transitions | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §5, pp. 2–3 |
| Statement (`8/10=80%`) & Branch Coverage (`if registrationOpen AND hasCapacity`), condition/path limitation | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §6, p. 3 |
| Regression Testing, CEMS waitlist change, 6 suite selection rules, Smoke vs. Regression distinction | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §7, p. 3 |
| 7-field Strong Test Case template & strong vs. weak expected results | `[College-Sourced]` | `Day_19_Black_Box_White_Box_Testing_Test_Design_Regression_Testing_Student_Book.pdf`, §8, pp. 3–4 |
| Homework problems (marks `0–100`, login decision table, branch compound-condition test) | `[College-Sourced]` + `[Supplementary SE Standard]` | `Day_19` §12 Q1, Q2, Q4, p. 5 (full worked solutions authored for practice) |
| Coverage % algebraic equations, $2^5=32$ Decision-Table proof, MC/DC note, `allocateTeam` example | `[Supplementary SE Standard]` | Standard Software Testing math & structural coverage theory (`Pressman` / `ISTQB`) |
| CaterPro EP, Guest/Date BVA (`ASM-02`/`03`), `DT-R1..R8`, `TC-ST-01..06`, Regression & RTM | `[CaterPro Case Artefact]` + `[Assumption]` | [05_Test_Plan_and_Evidence.md](../01_project_deliverables/05_Test_Plan_and_Evidence.md) (§3–8) · [ASSUMPTIONS_REGISTER.md](../ASSUMPTIONS_REGISTER.md) (`ASM-02`–`04`) |
