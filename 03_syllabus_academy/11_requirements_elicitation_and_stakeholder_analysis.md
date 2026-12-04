# Chapter 11: Requirements Elicitation Techniques & Stakeholder Analysis

**Chapter Metadata**
- **Chapter Number:** 11 of 32
- **Official Syllabus Module & Topic:** Module II — Requirements Engineering (`Requirement Elicitation Techniques`, Stakeholder Analysis)
- **Primary College Source PDF:** `Day_11_Requirements_Elicitation_Techniques_and_Stakeholder_Analysis_Student_Book.pdf` (Pages 1–7; Sections 1–17)
- **Cross-Referenced College Sources:** `Day_9` §6 (Stage 2 Elicitation, pp. 4–5), `Day_12` §9–10 (Conflict Resolution & Assumptions, pp. 4–5), `Day_30` §4 (4-Part Viva Pattern, p. 2)
- **Related CaterPro Deliverables:** [01_SRS_CaterPro.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/01_SRS_CaterPro.md) (§2.3, §5.1) | [02_Stakeholders_and_Requirements_Deep_Dive.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/02_technical_documentation/02_Stakeholders_and_Requirements_Deep_Dive.md) | [ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md)

---

## 1. Learning Objectives

By the end of this chapter, you will be able to:
1. Explain **why** requirements elicitation is active *discovery and clarification*—never simply asking users *"What features do you want?"*
2. Identify **all relevant stakeholder groups** (direct users, approvers, maintainers, data owners, indirect affected parties) using structured identification questions.
3. Build a complete **Stakeholder Register** and classify engagement strategies using the **2×2 Power–Interest Matrix**.
4. Apply all **6 Elicitation Techniques** (`Interviews`, `Questionnaires/Surveys`, `Observation`, `Document & Existing-System Analysis`, `Workshops`, and `Prototypes & Scenarios`), knowing the exact strengths, pitfalls, and best-use contexts of each.
5. Formulate **open-ended, neutral, non-leading questions** and avoid **double-barrelled** survey traps.
6. Convert raw elicitation statements into a traceable **Elicitation Findings Log** separating facts from assumptions, and apply every technique directly to **CaterPro (Case Study 130)**.

---

## 2. Prerequisite Knowledge

Before reading this chapter, ensure you understand:
- **RE Stage 1 & Stage 2 Overview (Chapter 09 / Day 9):** Why problem discovery sits before analysis and specification.
- **FR vs. NFR Awareness (Chapter 10 / Day 10):** Knowing you must probe stakeholders not just for screens, but also for error paths, capacity limits, speed, and security rules.

---

## 3. Absolute Beginner Explanation & Real-World Analogy (Level 1)

Imagine a detective investigating why **every Friday night, customers leave a restaurant furious because their table is given to someone else and their bill has last year's menu prices**.

Suppose the detective simply walks up to the restaurant owner and asks: *"What software button should I build for you?"* That fails miserably! Why?
- The **owner** sits in the back office—he wants an online reservation webpage (`Customer Portal`) because it sounds modern, not realizing what actually happens at the front desk.
- If the detective watches the **waitstaff** silently for 30 minutes (**Observation**), she discovers they copy old Microsoft Word bills (`Document Analysis`) and scribble bookings in a torn paper diary while shouting across the kitchen door!
- If she interviews the **head chef** (**Interview**), she discovers two giant wedding bookings collided on the same night because two waiters wrote in different columns of the diary!
- And if she draws a quick sketch of a screen on paper (**Prototype**) and brings the owner, waiter, and chef into one 30-minute meeting (**Workshop**), all three finally agree on what actually fixes Friday nights!

**Requirements Elicitation** is that detective work. Analysts don't passively take software orders like a fast-food drive-thru; they **draw out** hidden workflows, tacit rules, paper workarounds, exceptions, and disagreements from people, documents, and real observation.

---

## 4. Technical Definitions & Core Problem Solved (Level 2)

### 4.1 Core Definitions (`Day 11` §2–4 & §16, pp. 2–3, 7)
- **Requirements Elicitation:** The disciplined activity of discovering, gathering, and clarifying stakeholder needs and constraints from people, existing documents, current systems, and the operational environment (`Day 11` §1–2, p. 2). *(Literally "drawing out" rather than merely collecting wishlists.)*
- **Stakeholder:** Any person, role, group, or organization that can **affect the system, is affected by it, or holds a legitimate interest** in its outcome (`Day 11` §3, p. 2).
- **Stakeholder Register:** A structured planning record documenting each stakeholder group's goals, influence/power, interest/impact, concerns/risks, and engagement strategy (`Day 11` §4, p. 3).
- **Assumption:** Something treated as true for planning purposes that has **not yet been formally confirmed** (`Day 11` §16, p. 7).
- **Open Question:** A question inviting descriptive explanation (`"Walk me through..."`, `"What happens when..."`) rather than a restrictive yes/no response (`Day 11` §16, p. 7).

### 4.2 Why Elicitation Is Hard (`Day 11` §2, p. 2)
Six chronic obstacles explain why simple wish-list gathering fails:
1. **Users know the pain, not the optimal software architecture** (*e.g., asking for a "registration page" when the real pains are duplicates, hidden capacity, and last-minute changes*).
2. **Terminology collisions:** Sales means "confirmed" when a client says "yes" on the phone; Kitchen means "confirmed" only after a 25% advance clears!
3. **Forgotten edge cases:** People rarely mention rare disasters (like concurrent double-bookings) unless asked for concrete past examples.
4. **Hidden rules in messy artefacts:** Critical logic hides inside old spreadsheets, paper forms, WhatsApp messages, and sticky-note workarounds.
5. **Conflicting priorities:** Different departments disagree on speed, controls, and scope.
6. **Evolving understanding:** Stakeholders refine what they want only after seeing concrete screen mockups or prototypes.

---

## 5. Deep Conceptual Mechanics: Stakeholder Analysis, Power–Interest Matrix & All 6 Elicitation Techniques (Level 3)

### 5.1 Stakeholder Identification (`Day 11` §3, pp. 2–3)
**Golden Rule (`Day 11` §3):** *"Do not identify only the person who requested the project!"* Always ask all **6 stakeholder discovery questions**:
1. Who uses the system **directly** every day?
2. Who **approves** processes, budgets, policies, or releases?
3. Who **maintains** the system, backups, and support incidents?
4. Whose **personal or financial data** is collected, stored, or shared?
5. Who suffers **consequences** if the system goes down or produces wrong results?
6. Are there **external partners, vendors, or regulators** whose rules apply?

#### Stakeholder Register Structure (`Day 11` §4, p. 3)
Every Stakeholder Register captures **6 fields**:
1. **Stakeholder / Group** (by *role*, not just one individual's name)
2. **Goals & Needs** (outcome that matters to them)
3. **Influence (Power)** (ability to alter scope, budget, approval, or adoption)
4. **Interest / Impact** (how heavily daily work or outcomes are affected)
5. **Knowledge / Concerns** (rules owned, risks, unconfirmed assumptions)
6. **Engagement Plan** (how and when to consult, review, or get sign-off)

### 5.2 The Power–Interest Matrix (`Day 11` §4, p. 3)

Once Influence (*Power*) and Interest are rated, the **2×2 Power–Interest Matrix** guides how much time and what communication style each group needs:

```mermaid
flowchart LR
    subgraph Q2["High Influence + Lower Day-to-Day Interest (Keep Satisfied)"]
        Q2A["CEMS Senior Admin"]
        Q2B["CaterPro Tax / Ops Consultant"]
    end
    subgraph Q1["High Influence + High Interest (Work Closely / Key Decisions)"]
        Q1A["CaterPro Owner / Sponsor"]
        Q1B["CaterPro Sales Lead"]
        Q1C["CEMS Lead Coordinator"]
    end
    subgraph Q4["Lower Influence + Lower Interest (Monitor and Consult)"]
        Q4A["CEMS Occasional Visitors"]
    end
    subgraph Q3["Lower Influence + High Interest (Keep Informed / Frequent Feedback)"]
        Q3A["CaterPro Kitchen Lead"]
        Q3B["CaterPro Customers (Rel 1 Indirect)"]
        Q3C["CEMS Regular Students"]
    end
    Q2 --- Q1
    Q4 --- Q3
```

*Figure 11.1: Power–Interest Matrix mapping both CEMS (`Day 11` §4, p. 3) and CaterPro (`02_Stakeholders_and_Requirements_Deep_Dive.md`) stakeholders across all four quadrants.*

| Quadrant (`Day 11` p. 3) | Suggested Engagement Strategy | CEMS Example (`Day 11` p. 3) | CaterPro Application |
|---|---|---|---|
| **High Influence, High Interest** | **Work closely; involve in key decisions** | Project sponsor, lead coordinator | **Catering Owner / Manager** (`DEC-02`, master pricing) & **Sales Staff** (primary daily adopters whose buy-in governs `R-02`) |
| **High Influence, Lower Day-to-Day Interest** | **Keep satisfied; provide concise decision updates** | Senior college administrator | Financial / external compliance reviewer or **Owner in post-launch mode** (milestone summaries `M1`–`M4`) |
| **Lower Influence, High Interest** | **Keep informed; gather frequent feedback** | Students using registration | **Kitchen Team Lead** (heavy operational stakes in double-booking & checklists) & regular event **Customers** (Rel 2 feedback) |
| **Lower Influence, Lower Interest** | **Monitor and consult when relevant** | Occasional event visitors | One-off seasonal suppliers / occasional ad-hoc office visitors |

> [!IMPORTANT]
> **Critical Ethical Warning (`Day 11` §4, p. 3):** *"This matrix is a planning aid, not a way to dismiss people. A group with little formal authority may still experience major consequences from a design decision. Revisit the analysis when scope or circumstances change."*

### 5.3 Deep Mechanics of All 6 Elicitation Techniques (`Day 11` §5–11, pp. 3–5)

#### Technique 1 — Interviews (`Day 11` §5, pp. 3–4)
- **What it is:** A guided 1-on-1 or small-group conversation—either **Structured** (fixed identical questions), **Semi-Structured** (core planned questions + flexible follow-ups—usually best in SE!), or **Open-Ended**.
- **Best When:** Deeply understanding complex workflows, exceptions, motivations, or sensitive business concerns from specialists or decision-makers.
- **5 Interview Good Practices (`Day 11` pp. 3–4):**
  1. Explain purpose & ask permission before taking notes.
  2. Start with **open questions** (`"Walk me through..."`, `"Tell me about the last time it broke..."`), then probe with specific follow-ups.
  3. Ask for **concrete examples**, never settle for broad vague claims.
  4. **Summarize back** what you heard and ask them to confirm accuracy.
  5. Separate **exact stakeholder quotes** from your own **analyst interpretation**.

#### Technique 2 — Questionnaires and Surveys (`Day 11` §6, p. 4)
- **What it is:** Standard identical question sets distributed to large user populations.
- **Best When:** Quantifying patterns across dozens or hundreds of dispersed users (e.g., 500 students or past catering clients).
- **Limitation:** Shallow context; cannot ask spontaneous follow-up *"Why?"* questions.
- **Design Rule (`Day 11` p. 4):** Blend concise closed questions (multiple choice / Likert scale) with 1–2 short open questions. **Strictly avoid double-barrelled questions** like *"Is the site fast and easy to use?"*—because a user may find it fast (`Yes`) yet super confusing (`No`)!

#### Technique 3 — Observation (`Day 11` §7, p. 4)
- **What it is:** Watching real staff perform actual daily tasks in their real workspace (quiet shadowing / contextual inquiry).
- **Best When:** Written SOPs diverge from real habits—uncovers **unofficial workarounds**, copy-paste habits, interrupted phone calls, and hidden sticky-note spreadsheets!
- **Ethics Rule (`Day 11` p. 4):** Obtain permission, protect confidential client data, and make clear you are studying *the workflow*, never judging *the employee*.

#### Technique 4 — Document and Existing-System Analysis (`Day 11` §8, p. 4)
- **What it is:** Systematically inspecting existing forms, spreadsheets, Word templates, policies, email receipts, and legacy software.
- **What Artefacts Reveal (`Day 11` p. 4):**
  - *Forms / Word templates:* Mandatory fields, calculation logic, terms & validity wording.
  - *Spreadsheets / Diaries:* Column schemas, duplicate workarounds, missing controls.
  - *Policy docs:* Approvals, retention rules, cancellation/refund deadlines.
- **Critical Caution (`Day 11` p. 4):** Old documents often contain **obsolete rules**. Always log `document name, owner, date/version` and verify rules with live staff rather than assuming dusty PDFs are authoritative!

#### Technique 5 — Workshops (`Day 11` §9, p. 5)
- **What it is:** A time-boxed, facilitated group session bringing multiple stakeholder roles together to map end-to-end flows, prioritize needs, or resolve conflicting expectations.
- **Day 11's 30-Minute Workshop Blueprint (`p. 5`):**
  - `0–5 min`: Agree on problem & goal (*Shared objective*)
  - `5–12 min`: Map current process (*Current-state workflow*)
  - `12–20 min`: Identify pain points & desired outcomes (*Problem list & candidate reqs*)
  - `20–26 min`: Discuss conflicts & priorities (*Decisions & open questions*)
  - `26–30 min`: Read back action owners (*Action list & follow-up plan*)
- **Facilitation Rule:** Prevent senior managers from silencing frontline staff; invite quiet voices and log unresolved disagreements honestly instead of forcing fake consensus.

#### Technique 6 — Prototypes and Scenarios (`Day 11` §10, p. 5)
- **What it is:** Early low- or medium-fidelity representations (paper sketches, wireframes, clickable mockups) paired with step-by-step **scenarios** (*how user + system complete a concrete goal*).
- **Best When:** Users struggle to describe UI flows, error messages, or booking states abstractly.
- **Critical Caution (`Day 11` p. 5):** A polished clickable mockup can trick non-technical sponsors into believing coding is 90% done! Label mockups clearly as non-production throwaway/exploration models.

### 5.4 Choosing & Combining Techniques (`Day 11` §11, p. 5)

| Analytical Need (`Day 11` p. 5) | Best Technique(s) | Why It Works |
|---|---|---|
| Understand a complex individual workflow deeply | **Interview + Observation** | Combines verbal explanation with visual proof of real clicks/diaries |
| Gather preference patterns across hundreds of users | **Questionnaire / Survey** | Consistent quantitative data at scale |
| Uncover hidden steps, shortcuts & workarounds | **Observation** | Reveals what people actually do vs. what they claim |
| Extract existing data fields, rates & rules | **Document / Existing-System Analysis** | Reuses verified field structures & surfaces version chaos |
| Resolve conflicting cross-department priorities | **Facilitated Workshop** | Forces joint trade-offs with all decision-makers in the room |
| Clarify an abstract screen or customer journey | **Prototype + Scenario Walkthrough** | Makes intangible software visible and concrete |

### 5.5 Turning Raw Notes into Candidate Requirements (`Day 11` §12, pp. 5–6)
Raw elicitation quotes are **not** finished SRS requirements! Record every finding in a **7-Field Elicitation Record (`Day 11` p. 6)**:
1. `Finding ID & Date`
2. `Stakeholder / Source`
3. `Exact Statement or Observation`
4. `Analyst Interpretation`
5. `Candidate Requirement ID`
6. `Assumption or Unresolved Question`
7. `Owner & Next Action`

---

## 6. Conceptual Quantitative & Coverage Check (Qualitative Topic Notice)

> [!NOTE]
> **Topic Nature:** Requirements Elicitation and Stakeholder Analysis (`Day 11`) are **qualitative socio-technical discovery methods** with no algebraic equations. However, disciplined analysts track **triangulation coverage** and **Power–Interest weighting** quantitatively so no critical stakeholder is accidentally skipped.

### Worked Sanity Check: Elicitation Triangulation Coverage
If a project has **4 distinct stakeholder groups** (`Owner`, `Sales Staff`, `Kitchen Lead`, `Customers`) and relies on **only 1 technique** (say, an Owner interview alone):
- Stakeholder Voice Coverage = $1 / 4 = \mathbf{25\%}$ (**75% blind spot!**).
- In **CaterPro**, combining **Interviews** (Owner, Sales, Kitchen) + **Document/System Analysis** (Word templates, Excel sheets, physical diary, past customer complaints) + **Prototype Walkthroughs** ensures **4 of 4 (`100%`) stakeholder perspectives** and **multi-method cross-checking (`Day 11` §11 & §15 Q6)**!

---

## 7. Practical Examples

### 7.1 General Example (Non-CaterPro): Clinic Pharmacy Dispensing System
- **Observation + Document Analysis** reveals pharmacists hand-write allergy warnings on paper bags because the legacy billing screen truncates medicine notes.
- **Interview** with Head Pharmacist clarifies strict regulatory double-check rules for pediatric dosages.
- **Workshop** between Billing Clerk, Pharmacist, and Clinic Director resolves the conflict between checkout speed and mandatory allergy confirmation by designing a single 1-click barcode verification step (**Prototype validated**).

### 7.2 College Note Running Example: CEMS Elicitation & Findings Table (`Day 11` §5–12, pp. 3–6)
From `Day 11` §12 (p. 6), observe how raw CEMS findings transform cleanly:

| Raw Finding from Elicitation (`Day 11` p. 6) | Analyst Interpretation / Next Step |
|---|---|
| *"I often register twice because I do not know whether the first attempt worked."* (Student) | Candidate Req: display clear confirmation receipt & prevent duplicate confirmed registrations; verify duplicate rules. |
| *"We keep a spreadsheet to count available seats."* (Coordinator — Observation/Interview) | Current workaround: investigate capacity source-of-truth rules (`Document Analysis`). |
| *"Students should get updates when a venue changes."* | Candidate Req: define exact trigger events, target recipients, and notification channel. |
| *"The website must be modern."* | Vague opinion: ask follow-up what problem `"modern"` means (mobile responsiveness, contrast accessibility, navigation speed?). |

### 7.3 Direct CaterPro Case Study 130 Application

Case Study 130 (`SWE PS 1.png` Objectives) explicitly commands:
> *"Elicit requirements from customers, sales staff, kitchen team, owner through interviews and analysis of the existing forms and spreadsheets."*

Look how **CaterPro (`01_SRS_CaterPro.md` §2.3 & §5.1; `06_Risk_Register` §5)** executed full Stakeholder Analysis & Multi-Technique Elicitation:

#### A. CaterPro Stakeholder Register & Power–Interest Classification
| Stakeholder Group | Role in Release 1 | Power / Influence | Interest | Primary Goals & Pain Points | Engagement Plan |
|---|---|---|---|---|---|
| **Owner / Manager** | Direct Actor (`OWNER`); Sponsor & Scope Owner (`DEC-02`) | **High** | **High** | Eliminate `₹9,72,000/yr` outdated-price leakage; enforce `≥ 25%` advance deposits; audit discounts; evaluate Customer Portal. | **Manage Closely:** Structured interview, financial sheet review, `DEC-02` sign-off, `M1`–`M4` gates. |
| **Sales Staff** | Direct Actor (`SALES`) — Primary Operator | **Medium–High** *(Adoption power!)* | **High** | Stop editing slow Word templates (`ISS-01`) & phoning kitchen to read paper diary; quote in `≤ 3 min` (`NFR-03`). | **Manage Closely:** Semi-structured interview, Word/Excel inspection, desk observation, UI prototype UAT. |
| **Kitchen Team Lead** | Direct Actor (`KITCHEN_LEAD`) | **Medium** | **High** | Prevent double-bookings of sole Large Kitchen Team (`ISS-02`); replace lost paper prep checklists (`FR-08`). | **Keep Informed & Consult Closely:** Interview, diary & prep-sheet review, Decision Table & State verification. |
| **Customers** | **Indirect Stakeholder** in Rel 1 (`DEC-02`) | **Low–Medium** | **Medium** | Clear, accurate PDF quotations; reliable event execution without kitchen mishaps; future self-service (`Rel 2`). | **Keep Informed / Analyze Indirectly:** Complaint/inquiry review & post-event survey for Rel 1; Rel 2 portal beta. |

#### B. CaterPro 6-Technique Elicitation & Findings Traceability Log
| Technique (`Day 11`) | Target & Artefacts Inspected in CaterPro | Exact Raw Findings Discovered | Resulting SRS Reqs / Decisions / Issues |
|---|---|---|---|
| **1. Interviews** (`Structured & Semi-Structured`) | Owner, Sales Staff, Kitchen Team Lead | Owner revealed `18%` stale quotes averaging `₹9,000` loss (`600` events); Sales stated internal workflow *must* work before any online portal; Kitchen detailed 2 wedding clashes on the sole Large Team. | `FR-01`–`FR-11`, `NFR-01`, `NFR-05`, **`DEC-02`** |
| **2. Questionnaires / Surveys** | Historical Customer feedback / post-event inquiries | Customers complained about delayed quote turnaround, revised price confusion, and unclear deposit receipts. | `FR-03` (clear frozen PDF), `FR-07` (receipt metadata), `FR-EXT-01` (Rel 2 backlog) |
| **3. Observation** | Watching Sales Staff prepare a quote & verify availability | Sales staff copied last month's customer `.docx` file (*causing stale prices!*), opened 3 separate Excel rate tabs, and phoned Kitchen to flip paper diary pages. | `FR-02` (auto `IPriceLookup`), `FR-04` (live availability badge), `NFR-03` (`≤ 3 min`) |
| **4. Document & Existing-System Analysis** | Old Word quotation `.docx` templates, 3 conflicting Excel rate sheets, physical booking diary, paper prep checklists | Discovered **3 conflicting unversioned price spreadsheets (`ISS-04`)**; extracted real menu items, tax format, payment receipt fields, and standard kitchen task categories (`ASM-02`–`ASM-04` gaps identified!). | `FR-01`, `FR-07`, `FR-08`, **`ISS-04`**, **`ASM-02`–`ASM-04`** |
| **5. Workshop** | Joint Owner + Sales + Kitchen 30-min Scope & Conflict Session | Resolved **`ISS-03`** (*Owner Portal vs. Staff internal reliability*); agreed internal Release 1 in 32 days + Portal deferred to Release 2 (`DEC-02`); aligned on `Provisional` 48h hold vs. `Confirmed` `≥ 25%` advance rules. | **`DEC-02`**, `FR-06`, `BR-01`–`BR-06`, MoSCoW baseline |
| **6. Prototypes & Scenarios** | Low-fidelity Quotation Builder & Kitchen Schedule wireframes + Quote-to-Confirm scenario walkthrough | Confirmed layout clarity for Sales (`≤ 1` recoverable error, `NFR-03`) and caught missing allergen/dish-quantity columns early (`R-02` mitigation). | `NFR-03`, `02_UML_and_Design_Package.md` UI flows |

---

## 8. Comparisons, Advantages & Limitations (Level 4)

### 8.1 Quick Comparison of All 6 Elicitation Techniques

| Technique | Depth of Detail | Population Scale | Best At Discovering | Major Weakness / Trap |
|---|---|---|---|---|
| **1. Interviews** | High | Small (`1–3` people at once) | Motivations, exceptions, sensitive politics, specialist rules | Slow to scale; people forget routine subconscious steps |
| **2. Questionnaires** | Low–Medium | Very High (`50–1,000+`) | Quantitative preferences across broad users | Zero live follow-up probing; double-barrelled bias risk |
| **3. Observation** | High (Behavioral) | Small | Unofficial workarounds, shadow spreadsheets, real timing | Hawthorne effect (people act differently when watched); needs permission |
| **4. Document Analysis** | High (Structural) | Broad (Existing files) | Field schemas, calculations, formal policies, discrepancies | Old documents may be obsolete (`ISS-04` conflicting sheets!) |
| **5. Workshops** | Medium–High | Group (`4–12` roles) | Cross-team alignment, MoSCoW trade-offs, conflict resolution | Senior voices can dominate; requires strong neutral facilitation |
| **6. Prototypes & Scenarios** | High (UX/Interaction) | Small–Medium | Unclear screen expectations, confusing journeys, error wording | Slick mockups trick sponsors into thinking build is nearly done! |

---

## 9. Common Misconceptions & Examination Mistakes (`Day 11` §13, p. 6)

All 7 common elicitation errors flagged in `Day 11` §13 (p. 6):
1. **Talking only to the project sponsor (`Owner`)** and ignoring daily users (`Sales`, `Kitchen Lead`) or support staff.
2. **Asking leading questions** (*"You want a mobile customer portal in Phase 1, right?"*) instead of neutral discovery questions.
3. **Jumping straight to screens or tech stacks** before diagnosing why errors (`18%` stale Word prices, double-bookings) occur.
4. **Recording unverified assumptions as confirmed facts** (*huge CaterPro rule in `AGENTS.md` §9!*—hence isolating `ASM-02`–`ASM-04` cleanly in `ASSUMPTIONS_REGISTER.md`).
5. **Ignoring exceptions, error paths, privacy, and operations** (cancellations, concurrent collisions, expired quotes).
6. **Failing to confirm written notes back with stakeholders** (leaving terminology mismatches unresolved).
7. **Relying on only one technique** when combining Interviews + Observation + Document Analysis exposes gaps one technique misses completely.

---

## 10. Engineering-Level Insights & Judgement (Level 5)

Notice why **Power–Interest analysis without nuance causes real-world project failures**:
On paper, an individual Sales clerk has **Low formal budget power** compared to the Company Owner. An inexperienced PM places Sales Staff in *"Keep Informed"* and builds whatever the Owner asks for (`Customer Portal`). What happens on Day 32 Go-Live? **Sales Staff reject the tool and continue copying Word files (`Risk R-02`, Exposure = `16`)**, destroying the `₹9,72,000/yr` savings!

Senior Project Managers recognize **Operational Veto Power**: daily operators (`Sales Staff` and `Kitchen Lead`) hold *adoption power*, placing them firmly alongside the Owner in close collaborative engagement! That single judgement explains why CaterPro listened carefully to staff saying *"first want the internal system to work"* (`SWE PS 1.png`) and recorded `DEC-02`.

---

## 11. Difficult Viva Questions & Detailed Model Answers (Day 30 4-Part Pattern)

### Q1. Why wasn't interviewing only the Catering Company Owner enough for CaterPro? Which specific techniques caught what the Owner didn't mention?
- **(1) Define:** **Requirements Elicitation** is multi-source discovery of goals, workflows, hidden rules, and constraints from *all* affected stakeholders—not just the paying sponsor (`Day 11` §2–3, p. 2).
- **(2) Explain How:** Executive sponsors know financial pain and strategic wishes (`"Stop price losses; maybe add a portal"`), whereas frontline operators know daily workarounds, edge collisions, and why manual shortcuts persist (`Day 11` §13).
- **(3) Apply to CaterPro:** While the Owner quantified the `18%` / `₹9,000` quotation loss, **Observation + Document Analysis** of Sales Staff revealed *how* the leak actually happened (copy-pasting old `.docx` quotes across **3 conflicting Excel sheets, `ISS-04`**) and why Sales prioritized internal reliability over the `+25`-day Portal. Meanwhile, **Interview + Physical Diary Inspection** with the **Kitchen Team Lead** exposed the exact mechanism behind the two **Large Kitchen Team double-bookings (`ISS-02`)** and missing paper prep checklists (`FR-08`).
- **(4) Justify / Trade-off:** Multi-technique triangulation across all 4 stakeholder groups takes slightly more time during the 5-day Activity `A`, yet prevents building a useless Customer Portal on top of broken internal data.

### Q2. Explain the 2×2 Power–Interest Matrix and why `Day 11` warns against using it to "dismiss" low-power stakeholders.
- **(1) Define:** The **Power–Interest Matrix** maps stakeholders by their **Influence (Power)** over project decisions/adoption and their **Interest / Day-to-Day Impact**, assigning 4 engagement modes: *Work Closely / Manage Closely* (High/High), *Keep Satisfied* (High/Low), *Keep Informed* (Low/High), and *Monitor* (Low/Low) (`Day 11` §4, p. 3).
- **(2) Explain How:** Teams use it to allocate scarce review and workshop time wisely rather than sending 20-page specs to occasional stakeholders or neglecting executive approvers. However, `Day 11` (p. 3) warns that **low formal authority does not mean low real-world impact**—poor UX or unfair rules still harm powerless users or trigger silent workarounds.
- **(3) Apply to CaterPro:** In CaterPro, **Owner** (`High/High`) and **Sales Staff** (High adoption power + High daily interest) sit in *Manage Closely*; **Kitchen Team Lead** (`Medium Power / High Interest`) stays deeply consulted on capacity rules and checklists (`FR-04`–`FR-08`); and **Customers** (`Low-Medium Influence / Medium Interest` in Release 1) are represented via past complaints/surveys and clear PDF exports (`FR-03`) even though direct portal login waits until Release 2 (`DEC-02`).
- **(4) Justify / Trade-off:** Checking low-authority customer and kitchen voices prevented designing a system that locks sales speed down or emits confusing quotes to clients.

### Q3. Distinguish between "Document Analysis" and "Observation". Why did CaterPro strictly need both?
- **(1) Define:** **Document & Existing-System Analysis** inspects static existing artefacts (forms, Word quotes, spreadsheets, policy sheets, legacy apps) for data fields and rules; **Observation** watches real humans execute live tasks in context (`Day 11` §7–8, p. 4).
- **(2) Explain How:** Documents show how the business *thinks* work is formatted (or how prices were set last year), while Observation captures **real-time shortcuts, interruptions, and undocumented workarounds** that never appear in any manual (`Day 11` §7–8).
- **(3) Apply to CaterPro:** In CaterPro, analyzing existing Word files and Excel sheets revealed exact menu item categories, GST layout, and **3 conflicting unversioned price spreadsheets (`ISS-04`)**; watching Sales Staff live during phone inquiries revealed *why* they copied old customer `.docx` quotes instead of digging through conflicting spreadsheets—driving both `NFR-01` (live lookup) and `NFR-03` (`≤ 3 min` speed).
- **(4) Justify / Trade-off:** Relying solely on old documents risks encoding obsolete rules (`Day 11` p. 4), while Observation alone misses historical tax/receipt fields; pairing both produces clean schema and frictionless workflow.

### Q4. An analyst writes down `"Guest count limit is 20 to 1,000"` during an interview even though nobody actually confirmed the upper cap of 1,000. What elicitation mistake occurred, and how does CaterPro handle it?
- **(1) Define:** Treating an unconfirmed planning hypothesis as an established requirement is **confusing an Assumption with a Confirmed Fact** (`Day 11` §12–13, §16, pp. 6–7).
- **(2) Explain How:** Every elicitation finding must separate raw observed evidence from analyst assumptions/open questions (`Day 11` §12), because downstream design and BVA testing depend heavily on exact threshold numbers.
- **(3) Apply to CaterPro:** Case Study 130 (`SWE PS 1.png`) states *"twice double-booked its only large kitchen team"* and demands guest/date BVA without printing numeric limits. Following `AGENTS.md` §9 and `Day 11` §12, CaterPro explicitly logs `20–149` (2 Standard Teams), `150–1,000` (1 Large Team), `3–365d` lead window, and `≥ 25%` advance in **[ASSUMPTIONS_REGISTER.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/ASSUMPTIONS_REGISTER.md)** (`ASM-02`, `ASM-03`, `ASM-04`)—tagged for formal Owner/Kitchen Lead confirmation before coding Activity `D` (`06_Risk_Register` §6.3).
- **(4) Justify / Trade-off:** Transparently registering `ASM-02`–`ASM-04` lets QA build concrete BVA (`149/150/151`) and Decision Table (`DT-R1`–`DT-R8`) specs today without ever falsely claiming those exact integers came from `SWE PS 1.png`.

---

## 12. Chapter Summary & Quick Revision Notes

- **Elicitation = Active Discovery** (goals, rules, exceptions, hidden workarounds)—not order-taking!
- **Stakeholder Analysis:** Identify beyond the buyer using 6 questions → record 6 fields in **Stakeholder Register** → plan via **Power–Interest Matrix** (`Manage Closely`, `Keep Satisfied`, `Keep Informed`, `Monitor`).
- **6 Techniques (`Day 11` §5–10):** (1) **Interviews** (depth, semi-structured, open→follow-up), (2) **Questionnaires** (scale, avoid double-barrelled), (3) **Observation** (uncovers real workarounds), (4) **Document Analysis** (forms/spreadsheets/policies; check versions!), (5) **Workshops** (30-min facilitated conflict alignment), (6) **Prototypes & Scenarios** (concrete UX reactions; label non-production!).
- **Elicitation Findings Log (`Day 11` §12):** Always separate *exact quote/observation* from *interpretation* and *unresolved assumptions*.
- **CaterPro Proof:** Interviews + Word/spreadsheet/diary inspection across **Owner, Sales, Kitchen Lead, Customers** uncovered `ISS-01`–`ISS-04`, justified `DEC-02`, and anchored `FR-01`–`FR-11`.

---

## 13. Practice Questions with Full Solutions

1. **Q1 (`Day 11` Survey & Interview Critique):** Critique each of the following analyst questions and rewrite it into a neutral, high-signal elicitation question for CaterPro:
   - *(a)* Survey question for CaterPro clients: *"Are our sales quotes fast and accurate?"*
   - *(b)* Interview question for Sales Staff: *"Don't you agree that automating Word templates into a web app will fix everything?"*
   - **Solution:**
     - (a) **Flaw:** *Double-barrelled question* (`Day 11` §6, p. 4)—a quote can arrive in 10 minutes (*fast*) yet quote last year's paneer rate (*inaccurate*). **Fix:** Split into two items: *(1) How quickly did you receive your quote? (`< 2 hrs` / `Same day` / `> 24 hrs`)* and *(2) Did the final invoice match the quoted unit prices? (`Yes` / `No — please explain`)*.
     - (b) **Flaw:** *Leading question* (`Day 11` §13; `Day 9` §6)—pushes a pre-assumed solution (`"fix everything"`) instead of discovering real workflows. **Fix:** *"Walk me through step-by-step how you look up dish prices, check kitchen availability, and send a quote when a client calls today—and where mistakes or delays happen most often."*

2. **Q2 (Technique Selection):** For each CaterPro discovery scenario, select the **best elicitation technique(s)** from `Day 11` §11 and explain why:
   - *(a)* Resolving the disagreement between the Owner (who wants the Customer Portal now) and Sales Staff (who want internal stability first).
   - *(b)* Discovering why old dish prices keep sneaking into quotes despite updated price lists existing in the Owner's folder.
   - *(c)* Checking whether Sales Staff understand the new 5-item Quote-to-Confirm workflow in `≤ 3 minutes`.
   - **Solution:**
     - (a) **Facilitated Workshop** (`Technique 5`) — brings Owner, Sales, and Kitchen together with a 30-min structured agenda to weigh `+25d` impact and agree on `DEC-02`.
     - (b) **Observation + Document Analysis** (`Techniques 3 & 4`) — reveals existing conflicting Excel sheets (`ISS-04`) and watches Sales copy old customer `.docx` templates under time pressure.
     - (c) **Prototype + Scenario Walkthrough** (`Technique 6`) — puts concrete screens and an end-to-end scenario in front of staff to detect confusing fields early (`NFR-03`).

3. **Q3 (Power–Interest Matrix Mapping):** Suppose a catering company hires a new **External Chartered Accountant (CA)** who does not touch CaterPro daily, yet legally dictates GST tax breakdown format on every invoice and can halt annual financial audit sign-off. Where does the CA sit in the **Power–Interest Matrix**, and how should the team engage them?
   - **Solution:** **High Influence / Power, Low Day-to-Day Interest → `Keep Satisfied`**. Do not drag the CA into daily UI workshops, but consult them concisely once during `Activity A` to verify GST tax fields (`FR-02`, `FR-03`) and 7-year `AuditLog` retention (`FR-09`), and deliver a brief sign-off update prior to `M4 Go-Live`.

---

## 14. Source Traceability Log

| Concept / Fact Covered in Chapter 11 | Exact Source Document | Section / Page | Classification |
|---|---|---|---|
| Definition of Elicitation, 6 reasons why difficult, Stakeholder Identification & 6 questions | `Day_11_Requirements_Elicitation_Techniques_and_Stakeholder_Analysis_Student_Book.pdf` | §1–§3, pp. 1–3 | `[College-Sourced]` |
| Stakeholder Register (6 fields) & Power–Interest Matrix (4 quadrants + ethics caution) | `Day_11_Requirements_Elicitation_Techniques_and_Stakeholder_Analysis_Student_Book.pdf` | §4, p. 3 | `[College-Sourced]` |
| All 6 Techniques: Interviews, Questionnaires, Observation, Document Analysis, Workshops (30-min outline), Prototypes/Scenarios | `Day_11_Requirements_Elicitation_Techniques_and_Stakeholder_Analysis_Student_Book.pdf` | §5–§10, pp. 3–5 | `[College-Sourced]` |
| Technique Selection Matrix, 7-field Findings Log, 7 Common Elicitation Mistakes | `Day_11_Requirements_Elicitation_Techniques_and_Stakeholder_Analysis_Student_Book.pdf` | §11–§13, pp. 5–6 | `[College-Sourced]` |
| Triangulation coverage reasoning (`25%` single-voice blind spot vs. `100%`) | Analytical RE synthesis | §6 | `[Supplementary SE Standard]` |
| CaterPro 4 stakeholders, Power–Interest roles, findings log (`ISS-01`–`ISS-04`), `DEC-02`, `ASM-02`–`ASM-04` | `SWE PS 1.png`; `01_SRS_CaterPro.md` §2.3 & §5.1; `02_Stakeholders_and_Requirements_Deep_Dive.md`; `ASSUMPTIONS_REGISTER.md` | §2–§5 | `[Case Study / Project Deliverable]` |
