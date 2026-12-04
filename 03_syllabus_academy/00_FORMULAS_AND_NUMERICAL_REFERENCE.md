# Formulas & Numerical Problem Reference Sheet

**Scope:** Every mathematical formula across College Notes Days 19–29, Case Study 130, and Supplementary SE Standards.

---

## 1. Critical Path Method (CPM) — Day 22 (pp. 2–3)

### Formulas (Start Time $t = 0$)
- **Forward Pass (Earliest Start & Finish):**
  - $ES_i = 0$ (no predecessors), else $ES_i = \max_{p \in \text{Pred}(i)}(EF_p)$
  - $EF_i = ES_i + D_i$
- **Backward Pass (Latest Start & Finish):** Set $LF_{\text{final}} = \max(EF)$.
  - $LF_i = \text{Project Duration}$ (no successors), else $LF_i = \min_{s \in \text{Succ}(i)}(LS_s)$
  - $LS_i = LF_i - D_i$
- **Float (Slack):**
  - $\text{Total Float } (TF_i) = LS_i - ES_i = LF_i - EF_i$
  - $\text{Free Float } (FF_i) = \min_{s \in \text{Succ}(i)}(ES_s) - EF_i$

### Worked Case Study 130 Solution (CaterPro)
- **Paths:** `A→B→C→G→H` (`32d`), `A→D→E→G→H` (`32d`), `A→D→F→G→H` (`31d`).
- **Result:** Total Duration = **32 working days**; **2 tied critical paths** (`TF = 0`); only `Event checklist (F)` has `TF = 1 day`, `FF = 1 day`.

---

## 2. PERT Three-Point Estimation — Day 22 (p. 3)

Given $O$ (Optimistic), $M$ (Most likely), $P$ (Pessimistic):
- **Expected Duration:** $T_E = \frac{O + 4M + P}{6}$
- **Standard Deviation:** $\sigma = \frac{P - O}{6}$
- **Variance:** $\sigma^2 = \left(\frac{P - O}{6}\right)^2$

### Worked Examples
1. *(Day 22 p. 3)* $O = 2, M = 4, P = 8 \Rightarrow T_E = \frac{2 + 16 + 8}{6} = \frac{26}{6} \approx \mathbf{4.33\text{ days}}$; $\sigma = \frac{8-2}{6} = \mathbf{1\text{ day}}$; $\sigma^2 = \mathbf{1\text{ day}^2}$.
2. *(CaterPro Hypothetical Illustration for Activity D Booking)* Suppose $O = 10, M = 12, P = 20 \Rightarrow T_E = \frac{10 + 48 + 20}{6} = \mathbf{13.0\text{ days}}$; $\sigma = \frac{20-10}{6} \approx \mathbf{1.67\text{ days}}$.

---

## 3. Basic COCOMO Cost & Effort Model — Day 23 (pp. 2–3)

### Formulas (Size in **KLOC** = Thousands of Lines of Code)
$$\text{Effort } (E) = a \times (\text{KLOC})^b \text{ person-months}$$
$$\text{Development Time } (T_{\text{dev}}) = c \times (E)^d \text{ months}$$
$$\text{Average Staffing} = \frac{E}{T_{\text{dev}}} \text{ persons} \qquad;\qquad \text{Labour Cost} = E \times \text{Monthly Rate}$$

### Mode Constants Table (Day 23 §5, p. 2)
| Mode | Project Characteristics | $a$ | $b$ | $c$ | $d$ |
|---|---|---:|---:|---:|---:|
| **Organic** | Small, experienced team, familiar environment | `2.4` | `1.05` | `2.5` | `0.38` |
| **Semi-Detached** | Medium size, mixed experience & constraints | `3.0` | `1.12` | `2.5` | `0.35` |
| **Embedded** | Tightly coupled to hardware/real-time/regulations | `3.6` | `1.20` | `2.5` | `0.32` |

### Worked Examples
1. *(Day 23 p. 2–3 — 10 KLOC Organic):* $E = 2.4 \times 10^{1.05} \approx 2.4 \times 11.22 = \mathbf{26.9\text{ PM}}$; $T_{\text{dev}} = 2.5 \times (26.9)^{0.38} \approx \mathbf{9.1\text{ months}}$. At `₹1,00,000/PM`, Labour Cost $\approx \mathbf{₹26,90,000}$.
2. *(Illustrative Pedagogical Exercise for 8.0 KLOC Organic — strictly illustrative, NOT CaterPro baseline duration):* $E = 2.4 \times 8^{1.05} \approx 2.4 \times 8.88 = \mathbf{21.31\text{ PM}}$; $T_{\text{dev}} = 2.5 \times (21.31)^{0.38} \approx \mathbf{8.0\text{ months}}$. *(Note why COCOMO `8.0 months` differs from Case Study 130's `32 working days`: COCOMO models traditional full-team multi-month waterfall sizing, whereas Case Study 130 mandates exact fixed schedule inputs!)*

---

## 4. Software Quality Metrics — Day 20 (p. 3) + Supplementary DRE

- **Defect Density** *(Day 20 p. 3)*:
  $$\text{Defect Density} = \frac{\text{Number of Defects}}{\text{Defined Size (KLOC)}}$$
  - *College Example:* $12 \div 6\text{ KLOC} = 2.0\text{ defects/KLOC}$.
  - *CaterPro Illustrative Simulation (`ASM-08`):* Pre-release $18 \div 8.0 = \mathbf{2.25\text{ defects/KLOC}}$; Total $(18 + 2) \div 8.0 = \mathbf{2.50\text{ defects/KLOC}}$.
- **Defect Removal Efficiency (DRE)** *(`[Supplementary SE Standard]`)*:
  $$\text{DRE (\%)} = \frac{E}{E + D} \times 100\%$$
  where $E$ = defects removed before release, $D$ = defects escaped after release.
  - *CaterPro Illustrative Simulation:* $\frac{18}{18 + 2} \times 100\% = \mathbf{90.0\%}$.
- **Test Pass Rate** *(Day 20 p. 3)*: $\frac{\text{Tests Passed}}{\text{Tests Executed}} \times 100\%$ *(Example: $90 / 100 = 90\%$).*
- **Availability %** *(Day 20 p. 3)*: $\frac{\text{Available Time}}{\text{Scheduled Operational Window}} \times 100\%$ *(Example: $99 / 100\text{ hrs} = 99\%$).*
- **White-Box Statement & Branch Coverage** *(Day 19 p. 3)*:
  - Statement Coverage = $\frac{\text{Executed Statements}}{\text{Total Executable Statements}} \times 100\%$
  - Branch Coverage = $\frac{\text{Executed Decision Outcomes (True/False)}}{\text{Total Decision Outcomes}} \times 100\%$

---

## 5. Financial Loss & Risk Exposure Formulas

- **Annual Quotation Error Loss (`SWE PS 1.png`):**
  $$Q_{\text{affected}} = N_{\text{events}} \times r_{\text{err}} = 600 \times 0.18 = \mathbf{108\text{ quotations/yr}}$$
  $$L_{\text{annual}} = Q_{\text{affected}} \times L_{\text{avg}} = 108 \times ₹9,000 = \mathbf{₹9,72,000/\text{year}} \quad (\mathbf{₹81,000/\text{month}})$$
- **Risk Exposure (`SWE PS 2.png`, Day 29 p. 3):**
  $$\text{Exposure} = \text{Probability }(1\text{–}5) \times \text{Impact }(1\text{–}5) \in [1, 25]$$
  *(CaterPro Top 3: `R-01 = 4×5 = 20`, `R-02 = 4×4 = 16`, `R-03 = 3×5 = 15`.)*
