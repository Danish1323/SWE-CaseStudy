# CaterPro — Business Case Note & Customer Portal Scope Decision

**Document ID:** `CATERPRO-BIZCASE-v1.0`  
**Project:** CaterPro — Quotation and Booking System for an Event Catering Company (Case Study No. 130)  
**Version:** 1.0  
**Date:** 2026-12-04  
**Primary Sources:** `SWE PS 1.png`, `SWE PS 2.png`, `AGENTS.md` §3, §4 & §5.D, College Notes Day 4, Day 12, Day 14, Day 23

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Annual Quotation Error Loss Calculation (Fixed Data)](#2-annual-quotation-error-loss-calculation-fixed-data)
3. [Methodology, Assumptions & Why the Figure Is an Estimate](#3-methodology-assumptions--why-the-figure-is-an-estimate)
4. [Non-Quantified Operational Benefits & Evidence Gaps](#4-non-quantified-operational-benefits--evidence-gaps)
5. [Customer Portal Scope Evaluation & Decision (`DEC-02`)](#5-customer-portal-scope-evaluation--decision-dec-02)
   - [5.1 Scope Decision Summary](#51-scope-decision-summary)
   - [5.2 Business Rationale](#52-business-rationale)
   - [5.3 Development & Architecture Impact](#53-development--architecture-impact)
   - [5.4 Scheduling Impact (+25 Days Evaluation)](#54-scheduling-impact-25-days-evaluation)
   - [5.5 Risk & Security Analysis](#55-risk--security-analysis)
   - [5.6 Stakeholder Implications](#56-stakeholder-implications)
   - [5.7 Decision Owner & Future Release 2 Roadmap](#57-decision-owner--future-release-2-roadmap)

---

## 1. Executive Summary

This Business Case justifies investing in **CaterPro Release 1 (Internal System)** using verified case-study loss data while formally documenting the scope decision on the proposed **Online Customer Portal (+25 development days)**.

- **Quantified Annual Quotation Leakage:** Outdated Word quotations across 18% of 600 annual events result in an estimated annual loss of **`₹9,72,000` (`₹9.72 lakhs/year`, or `₹81,000/month`)**.
- **Operational Risk Exposure (Unquantified in Rupees):** Last year's two double-bookings of the single Large Kitchen Team threaten severe contract penalties, emergency outsourcing costs, and brand damage.
- **Scope Decision (`DEC-02`):** **Defer the Online Customer Portal (`+25` additional dev days) to Release 2** (`Won't Have This Time` in Release 1 MoSCoW). Release 1 delivers the internal core system cleanly in **32 working days**.
- **Strict Cost Integrity (`AGENTS.md` §5.D):** Because Case Study 130 provides no project development budget or vendor cost quotes, **no artificial project cost or fabricated ROI percentage is invented**.

---

## 2. Annual Quotation Error Loss Calculation (Fixed Data)

### 2.1 Fixed Input Data (`SWE PS 1.png`)
| Input Parameter | Exact Value | Source |
|---|---:|---|
| Annual events handled ($N_{\text{events}}$) | **600 events / year** | `SWE PS 1.png` ("about 600 events a year") |
| Assumption on quoting coverage | **100% quoted** | `SWE PS 1.png` ("assume all quoted") |
| Percentage of quotations using outdated prices ($r_{\text{err}}$) | **18%** ($0.18$) | `SWE PS 1.png` ("18% of quotations last year") |
| Average loss per affected event ($L_{\text{avg}}$) | **₹9,000 / event** | `SWE PS 1.png` ("average loss of ₹9,000") |

### 2.2 Step-by-Step Mathematical Derivation

1. **Step 1 — Total Annual Quotations Issued ($Q_{\text{total}}$):**
   $$\text{Since every handled event receives a quotation: } Q_{\text{total}} = N_{\text{events}} = 600\text{ quotations/year}$$

2. **Step 2 — Number of Affected Quotations Using Outdated Prices ($Q_{\text{affected}}$):**
   $$Q_{\text{affected}} = Q_{\text{total}} \times r_{\text{err}} = 600 \times \frac{18}{100} = 600 \times 0.18 = \mathbf{108\text{ affected quotations/year}}$$

3. **Step 3 — Estimated Total Annual Financial Loss ($L_{\text{annual}}$):**
   $$L_{\text{annual}} = Q_{\text{affected}} \times L_{\text{avg}} = 108 \times ₹9,000 = \mathbf{₹9,72,000\text{ per year}}$$

4. **Step 4 — Equivalent Run-Rate Indicators (Derived for Planning Context):**
   - **Monthly Average Loss Run-Rate:** $₹9,72,000 \div 12 = \mathbf{₹81,000\text{ / month}}$
   - **Spread Average Across All 600 Events:** $₹9,72,000 \div 600 = \mathbf{₹1,620\text{ lost per event overall}}$

---

## 3. Methodology, Assumptions & Why the Figure Is an Estimate

Per `SWE PS 2.png` Objectives (*"state your assumptions, and explain why the result is an estimate and not a promise"*):

### 3.1 Explicit Calculation Assumptions (`ASM-05`)
1. **1:1 Event-to-Affected-Quote Conversion:** Assumes the 18% error rate measured across quotations applies cleanly as 108 executed events suffering the ₹9,000 loss (rather than lost/unconverted quotes).
2. **Symmetric Error Direction:** Treats ₹9,000 as net average under-pricing loss per affected event (ignoring cases where outdated prices accidentally over-priced and lost customers entirely, which hurts revenue differently).
3. **Active Master-Data Governance Post-Launch:** Assumes `Owner / Manager` updates `PriceSchedule` promptly (`FR-01`); software prevents stale Word lookups only if master data itself is kept current (`NFR-01`).

### 3.2 Why `₹9,72,000 / Year` Is an Estimate — NOT a Guaranteed Financial Saving
| Uncertainty Factor | Explanation |
|---|---|
| **1. Approximate Baseline Volume** | The problem statement says *"about 600 events a year"*—real annual volume fluctuates with wedding seasons and corporate budgets. |
| **2. Historical Error Rate (18%)** | 18% reflects *last year's* retrospective audit; future ingredient price inflation volatility or staff turnover could raise or lower error incidence. |
| **3. Mean vs. Skewed Variance** | ₹9,000 is an *average*: a mispriced 800-guest wedding causes far larger loss than a 30-guest corporate lunch. |
| **4. Quotation-to-Booking Conversion** | In real catering sales, not every issued quotation converts to a booked event; multiple quote revisions per inquiry can decouple quote count from event count. |
| **5. Operational Adoption Dependency** | Software alone cannot guarantee ₹9,72,000 savings if sales staff bypass CaterPro (`Risk R-02`) or if Owner fails to enter supplier price hikes on time (`Risk R-04`). |
| **6. Discounting & Market Elasticity** | Even with accurate base prices, authorized discounts (`UC-10`) or customer price sensitivity when accurate higher rates are quoted may reduce realized margin recovery. |

### 3.3 Additional Data That Would Improve Accuracy
1. Exact distribution of quote-to-booking conversion rates across weddings vs. corporate lunches.
2. Segmented loss variance (median, min, max) by guest-count tier rather than one global ₹9,000 average.
3. Historical number of revised quotations per customer inquiry.
4. Quantified penalty/outsourcing/refund costs incurred from last year's two Large Kitchen Team double-bookings.
5. Verified development, hosting, and ongoing maintenance cost quotes (absent from Case Study 130, so no net ROI or payback period is fabricated here).

---

## 4. Non-Quantified Operational Benefits & Evidence Gaps

Even without inventing development costs, the ₹9,72,000/yr recurring loss demonstrates substantial business justification alongside critical qualitative benefits:
- **Double-Booking Elimination (`FR-05`, `NFR-05`):** Eliminates catastrophic reputational and emergency sub-contracting risks from Large Kitchen Team clashes.
- **Advance Deposit Discipline (`FR-07`):** Enforcing `≥ 25%` verified advance before locking capacity protects working capital and prevents unpaid speculative holds.
- **Operational Visibility (`FR-08`, `FR-10`):** Replaces manual diary searches and paper checklists with live kitchen schedules and accountability trails (`AuditLog`).

---

## 5. Customer Portal Scope Evaluation & Decision (`DEC-02`)

### 5.1 Scope Decision Summary
| Attribute | Decision Record |
|---|---|
| **Candidate Feature** | Online Customer Self-Service Portal (`FR-EXT-01`) |
| **Given Case-Study Estimate** | **+25 additional development days** (`SWE PS 1.png`) |
| **Scope Decision** | **DEFER TO RELEASE 2** (`MoSCoW: Won't Have This Time` for Release 1) |
| **Decision Owner** | **Catering Company Owner (Business Sponsor)**, jointly endorsed by Project Manager & Staff Representatives |
| **Baseline Impact** | Release 1 stays strictly **32 working days** (`AGENTS.md` §3 rule respected) |

### 5.2 Business Rationale
The company's two verified operational bleeding points are **100% internal**:
1. Sales staff reuse old Microsoft Word files causing outdated menu prices (`₹9,72,000/yr` loss).
2. Staff track bookings in a paper diary causing double-bookings of the sole Large Kitchen Team.

Building an external web portal for customers **does not cure internal price governance or kitchen-slot locking**. Worse, publishing a customer-facing portal *before* internal price master data and capacity rules work reliably would expose inaccurate prices and double-booked dates directly to external clients—amplifying reputational damage. Staff themselves explicitly demanded: *"first want the internal system to work"* (`SWE PS 1.png`).

### 5.3 Development & Architecture Impact
- **Scope Expansion:** Adding a customer portal requires new public authentication/registration, customer-safe menu browsing, external inquiry queues, security hardening (CSRF, rate limiting, CAPTCHA/anti-bot, customer PII privacy), and mobile-responsive UX—accounting for **+25 raw development days** before even counting extra QA/security testing.
- **Clean Future Extension (`DEC-06`):** Our Layered Client–Server Architecture (`07_architecture_layered_caterpro`) cleanly isolates domain services (`QuotationService`, `CapacityService`, `MasterDataService`) behind API endpoints, allowing Release 2's portal to plug in cleanly without rewriting Release 1 domain logic.

### 5.4 Scheduling Impact (+25 Days Evaluation)
Per `AGENTS.md` §3, the 25 days are **NOT** added into the 32-day baseline schedule. Evaluating the counterfactual impact demonstrates why deferral is essential:
- Current Release 1 total project duration = **32 working days** (with `55` activity effort-days compressed via parallel tracks).
- Injecting **+25 additional development days** (plus proportional Testing `G` expansion and customer-support readiness) would expand Release 1 delivery by **~78% or more** (`32d → 57+ working days`, nearly 3 calendar months), delaying capture of the **₹81,000/month** stale-price fix and risking additional Large Kitchen Team double-bookings during peak wedding months!

### 5.5 Risk & Security Analysis
Including the Customer Portal in Release 1 severely worsens project risk exposure:
1. **Master-Data Exposure Risk:** If customers browse unverified prices while Activity B is rushed, external disputes multiply.
2. **Staff Resistance (`R-02`):** Forcing internal staff to adopt new software *simultaneously* with fielding web-portal customer inquiries increases cognitive load and triggers reversion to paper diaries.
3. **Public Security & Privacy Risk:** Moving from an internal RBAC app to a public internet portal expands attack surface (customer personal contact data, unauthenticated quote scraping, denial-of-service).

### 5.6 Stakeholder Implications
| Stakeholder | Impact of Deferral to Release 2 | Mitigation in Release 1 |
|---|---|---|
| **Catering Company Owner** | Delayed online self-service launch, *but* earliest capture of `₹81,000/month` price accuracy & zero double-bookings in 32 days. | Receives structured Release 2 roadmap & clear PDF quotes for clients immediately. |
| **Sales Staff** | Directly honors their workflow priority; learns one clean internal tool without external portal ticket noise. | Exportable branded PDF quotations (`FR-03`) emailed/WhatsApped to customers cleanly. |
| **Kitchen Team Lead** | Immediate elimination of Large Team diary clashes & clean digital checklists (`FR-08`). | None required; Kitchen Team is purely internal. |
| **Customers** | Cannot self-quote online during Release 1, *but* receive faster, accurate, transparent PDF quotes without booking errors. | Sales Staff acts as responsive human concierge using Release 1's ≤2s calculation engine. |

### 5.7 Decision Owner & Future Release 2 Roadmap
- **Decision Owner:** **Catering Company Owner (Business Sponsor)** holds formal scope-approval authority (supported by PM/BA feasibility findings and Sales/Kitchen validation per Day 14 §11).
- **Release 2 Entry Criteria (Incremental Model — Day 4):** Customer Portal (`+25` dev days) enters Release 2 Sprint Planning **only after** Release 1 completes ≥30–60 days of stable operation with: (1) ≥95% sales quote adoption, (2) verified clean `PriceSchedule` discipline, and (3) zero Large Kitchen Team double-bookings.
