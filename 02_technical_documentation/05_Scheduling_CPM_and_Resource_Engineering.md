# 05 — Project Scheduling, CPM Mathematics & Resource Engineering

**Series:** CaterPro Technical Learning Companion (Phase 4)  
**Related Deliverables:** [03_Project_Plan_and_Schedule.md](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/03_Project_Plan_and_Schedule.md) | [CPM_Schedule_and_WBS.xlsx](file:///Users/danishshaikh1423/SWE%20Case%20Study/01_project_deliverables/tables/CPM_Schedule_and_WBS.xlsx)

---

## 1. Beginner Intuition — Why Adding Durations (`55 days`) Is Wrong

If you add up all 8 CaterPro tasks: $5 + 8 + 10 + 12 + 6 + 5 + 6 + 3 = \mathbf{55\text{ days}}$. Yet the project finishes in **32 working days**! Why?
Think of cooking dinner: boiling rice takes 20 minutes and chopping salad takes 10 minutes. If two people cook simultaneously (parallel paths), dinner isn't $20 + 10 = 30$ minutes—it's $\max(20, 10) = 20$ minutes!

---

## 2. Why the Longest Dependency Path Sets Minimum Project Duration

A **project path** is an unbroken chain of prerequisite activities from Start to Finish. Because `Testing (G)` **cannot begin** until *all three* incoming paths (`Quotation C`, `Payment E`, and `Event checklist F`) finish, `Testing` must wait for the **slowest** incoming chain:
- Branch 1 (`B → C`): $8 + 10 = 18$ days after `Requirements (A)`.
- Branch 2a (`D → E`): $12 + 6 = 18$ days after `Requirements (A)`.
- Branch 2b (`D → F`): $12 + 5 = 17$ days after `Requirements (A)`.

Thus `G` waits until Day $5 + 18 = \mathbf{23}$ (not Day $22$!). Any shortcut shorter than 32 days still leaves either `C` or `E` unfinished before `G`. Therefore, the **longest dependency-constrained path** determines the **minimum possible project duration** (`32 days`).

---

## 3. Manual Forward Pass, Backward Pass & Float Explained

1. **Forward Pass (Left → Right):** Computes Earliest Start ($ES$) and Earliest Finish ($EF = ES + D$). At merge node `G` (`C, E, F → G`), we take **`MAX`** because `G` waits for *every* predecessor: $\max(23, 23, 22) = 23$.
2. **Backward Pass (Right → Left):** Starts from project finish (`LF_H = 32`) and computes Latest Finish ($LF$) and Latest Start ($LS = LF - D$). At burst nodes `D` (`D → E, F`) and `A` (`A → B, D`), we take **`MIN`** because a parent cannot finish later than its *most urgent* child: $\min(LS_E=17, LS_F=18) = 17$.
3. **Float (Slack):** $TF = LS - ES = LF - EF$. Zero float means *zero room for delay*.

---

## 4. Why CaterPro Has TWO Tied Critical Paths (`32 days`)

- **Critical Path 1 (`A → B → C → G → H` = 32d):** Directly proves `SWE PS 2.png`'s outcome (*"A critical path that shows master data as a dependency"*). Even though `Price & Menu Master Data (B)` looks like non-coding office data prep, slipping `B` by 1 day pushes `C`, `G`, and `System Live` to Day 33!
- **Critical Path 2 (`A → D → E → G → H` = 32d):** Simultaneously carries zero float because Booking (`12d`) + Payment (`6d`) = `18d`, matching Master Data (`8d`) + Quotation (`10d`) = `18d`.
- **Single Non-Critical Activity (`F`):** `Event checklist (5d)` finishes on Day 22 while `G` starts on Day 23, giving `F` **`Total Float = 1 day`** and **`Free Float = 1 day`**.

---

## 5. Milestones & Resource Reality Check

- **Zero-Duration Milestones (`M0`–`M4`):** Checkpoints take `0` days because they mark **decisions/gates**, not effort (`M1: Master Data Ready @ Day 13`, `M4: System Live @ Day 32`).
- **Why 2 Developers Are Essential (`ASM-09`):** Parallel branches `B→C` and `D→E/F` overlap throughout Days 6–23. With only 1 developer, `C (10d)`, `D (12d)`, `E (6d)`, and `F (5d)` serialize, destroying the 32-day schedule.
