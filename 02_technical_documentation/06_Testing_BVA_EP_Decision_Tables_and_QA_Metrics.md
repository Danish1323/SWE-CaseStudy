# 06 — Testing Strategy, BVA, EP, Decision Tables & QA Metrics

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Deliverables:** [05_Test_Plan_and_Evidence.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/05_Test_Plan_and_Evidence.md) | [Test_Cases_and_Defect_Log.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/Test_Cases_and_Defect_Log.xlsx)

---

## 1. Beginner Foundation — Why Systematic Testing Beats Random Clicking

As Day 18 §1 teaches, **testing proves the presence of defects, never their absence**. Randomly typing `"50 guests"` works until an off-by-one bug (`if guests > 150` instead of `>= 150`) assigns a 150-guest wedding to a Standard Team and double-books the kitchen! Systematic black-box design techniques catch those exact edge bugs using minimal test cases.

---

## 2. How Each Testing Technique Works in CaterPro

### 2.1 Equivalence Partitioning (EP)
Instead of testing every integer from `1` to `1,000`, EP groups inputs that behave identically into valid and invalid classes (`Day 19 §2`):
- `≤ 19` (Invalid Low), `20–149` (Valid Standard Team), `150–1,000` (Valid Large Team), `≥ 1,001` (Invalid High), Non-numeric. One representative per class tests the rule cleanly.

### 2.2 Boundary Value Analysis (BVA)
Programmers overwhelmingly write `<` instead of `<=` at boundaries (`Day 19 §3`). BVA tests **`min - 1, min, min + 1`** and **`max - 1, max, max + 1`**:
- **Guest Count (`ASM-02`):** `19, 20, 21` (min edge), `149, 150, 151` (Standard → Large Team switchover edge!), and `999, 1000, 1001` (max edge). Testing `149` vs. `150` directly protects the sole Large Kitchen Team!
- **Event Date Lead Time (`ASM-03`):** `T0+2, T0+3, T0+4` (min 3-day lead) and `T0+364, T0+365, T0+366` (1-year horizon).

### 2.3 Kitchen-Capacity Decision Table (`DT-R1`–`DT-R8`)
When multiple rules interact simultaneously (Guest Tier + Date Lead + Team Slot Free + Advance `≥ 25%`), narrative text gets messy. A **Decision Table** maps all `8` valid/invalid combinations cleanly (`05_Test_Plan_and_Evidence.md` §5):
- Notably, **`DT-R8`** (`Large Tier + Date Valid + Large Team Busy → Reject & Block Double-Book`) and **`DT-R7`** (`Large Tier + Date Valid + Large Team Free + ≥25% Advance → Lock Large Team & Confirm`) enforce `FR-04`, `FR-05`, `FR-07`, and `NFR-05` together.

---

## 3. QA Metrics Explained: Defect Density & DRE

### 3.1 Formulas & Illustrative Math (`ASM-08`)
- **Defect Density (Day 20 p. 3):** $\frac{\text{Defects Found}}{\text{Size (KLOC)}} = \frac{18}{8.0\text{ KLOC}} = \mathbf{2.25\text{ defects/KLOC}}$ (pre-release) or $\frac{20}{8.0} = \mathbf{2.50\text{ defects/KLOC}}$ (total lifecycle).
- **Defect Removal Efficiency (DRE — External SE Standard):** $\frac{E}{E + D} \times 100\% = \frac{18}{18 + 2} \times 100\% = \mathbf{90.0\%}$, where $E = 18$ pre-release defects caught before delivery and $D = 2$ post-release escaped defects.

### 3.2 Academic Integrity Rule (`AGENTS.md` §5.E)
Because CaterPro is not yet coded, claiming *"we ran 62 tests and found 18 real bugs"* would be **academic fabrication**. Every QA metric in Deliverable 05 is explicitly labeled **Illustrative Simulation Data** over an **Illustrative `8.0 KLOC` Benchmark**, proving mathematical fluency without falsifying execution evidence.
