#!/usr/bin/env python3
"""Generate all 4 CaterPro Excel Workbooks with live formulas and consistent data."""

import os
import xlsxwriter

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def add_formats(wb):
    return {
        "title": wb.add_format({"bold": True, "font_size": 14, "font_color": "#0F172A", "valign": "vcenter"}),
        "subtitle": wb.add_format({"italic": True, "font_size": 10, "font_color": "#475569", "valign": "vcenter"}),
        "banner_warn": wb.add_format({"bold": True, "font_size": 10, "font_color": "#991B1B", "bg_color": "#FEE2E2", "border": 1, "text_wrap": True, "valign": "vcenter"}),
        "hdr": wb.add_format({"bold": True, "font_size": 10.5, "font_color": "#FFFFFF", "bg_color": "#1E293B", "border": 1, "text_wrap": True, "valign": "vcenter", "align": "center"}),
        "cell": wb.add_format({"font_size": 10, "border": 1, "text_wrap": True, "valign": "top"}),
        "cell_c": wb.add_format({"font_size": 10, "border": 1, "text_wrap": True, "valign": "top", "align": "center"}),
        "num": wb.add_format({"font_size": 10, "border": 1, "valign": "top", "align": "right", "num_format": "#,##0"}),
        "dec": wb.add_format({"font_size": 10, "border": 1, "valign": "top", "align": "right", "num_format": "0.00"}),
        "pct": wb.add_format({"font_size": 10, "border": 1, "valign": "top", "align": "right", "num_format": "0.0%"}),
        "crit": wb.add_format({"bold": True, "font_size": 10, "font_color": "#991B1B", "bg_color": "#FEE2E2", "border": 1, "align": "center", "valign": "top"}),
        "noncrit": wb.add_format({"bold": True, "font_size": 10, "font_color": "#1E40AF", "bg_color": "#DBEAFE", "border": 1, "align": "center", "valign": "top"}),
        "must": wb.add_format({"bold": True, "font_size": 10, "font_color": "#991B1B", "bg_color": "#FEE2E2", "border": 1, "align": "center", "valign": "top"}),
        "should": wb.add_format({"bold": True, "font_size": 10, "font_color": "#92400E", "bg_color": "#FEF3C7", "border": 1, "align": "center", "valign": "top"}),
        "could": wb.add_format({"bold": True, "font_size": 10, "font_color": "#1E40AF", "bg_color": "#DBEAFE", "border": 1, "align": "center", "valign": "top"}),
        "wont": wb.add_format({"bold": True, "font_size": 10, "font_color": "#475569", "bg_color": "#F1F5F9", "border": 1, "align": "center", "valign": "top"}),
        "bold": wb.add_format({"bold": True, "font_size": 10, "border": 1, "bg_color": "#F8FAFC", "valign": "top"}),
    }


def build_rtm_workbook():
    path = os.path.join(OUT_DIR, "RTM_CaterPro.xlsx")
    wb = xlsxwriter.Workbook(path)
    fmt = add_formats(wb)

    ws = wb.add_worksheet("Requirements_Traceability")
    ws.set_column("A:A", 11)
    ws.set_column("B:B", 12)
    ws.set_column("C:C", 36)
    ws.set_column("D:D", 14)
    ws.set_column("E:E", 22)
    ws.set_column("F:F", 24)
    ws.set_column("G:G", 28)
    ws.set_column("H:H", 26)
    ws.set_column("I:I", 16)

    ws.write("A1", "CaterPro — Requirements Traceability Matrix (RTM)", fmt["title"])
    ws.write("A2", "Case Study 130 | 11 Functional Requirements (FR-01..FR-11), 6 Measurable NFRs (NFR-01..NFR-06), 1 Deferred Portal Item", fmt["subtitle"])

    headers = ["Req ID", "Category", "Requirement Summary", "MoSCoW", "Stakeholder Source", "Design Module / Class", "UML Coverage", "Mapped Test Case(s)", "Verification Status"]
    for c, h in enumerate(headers):
        ws.write(3, c, h, fmt["hdr"])
    ws.set_row(3, 28)

    rows = [
        ("FR-01", "Functional", "Menu & Price Master Data Management (CRUD + effective dates)", "Must Have", "Owner / Manager", "MasterData / MenuItem, PriceSchedule", "UC-01, Class, Activity", "TC-FR01-01, TC-FR01-02", "Designed (Pending Build)"),
        ("FR-02", "Functional", "Menu-Based Quotation Calculation Using Active Master Prices", "Must Have", "Sales Staff, Owner", "Quotation / Quotation, QuotationService", "UC-02, Class, Seq-Quote, Activity", "TC-FR02-01, TC-FR02-02, TC-NFR01-01", "Designed (Pending Build)"),
        ("FR-03", "Functional", "Quotation Snapshot Price Locking, Validity Expiry & PDF Export", "Must Have", "Sales Staff, Customer", "Quotation / Quotation, QuotationLineItem", "UC-03, Class, Seq-Quote, State", "TC-FR03-01, TC-FR03-02", "Designed (Pending Build)"),
        ("FR-04", "Functional", "Real-Time Kitchen Capacity & Event Date Availability Check", "Must Have", "Kitchen Lead, Sales", "BookingCapacity / CapacityService, KitchenTeam", "UC-04, Class, Seq-Quote, Seq-Book", "TC-BVA-G01..G09, TC-BVA-D01..D06, TC-DT-01..08", "Designed (Pending Build)"),
        ("FR-05", "Functional", "Booking Creation & Server-Side Atomic Double-Booking Prevention", "Must Have", "Owner, Kitchen Lead", "BookingCapacity / BookingService, CapacityAllocation", "UC-05, Class, Seq-Book, Activity, State", "TC-FR05-01, TC-FR05-02, TC-NFR05-01", "Designed (Pending Build)"),
        ("FR-06", "Functional", "Booking Lifecycle State Transitions, Rescheduling & Cancellation", "Must Have", "Sales Staff, Kitchen", "BookingCapacity / EventBooking", "UC-06, Class, State, Activity", "TC-ST-01..TC-ST-06", "Designed (Pending Build)"),
        ("FR-07", "Functional", "Advance (>=25%) & Balance Payment Tracking with Receipts", "Must Have", "Owner, Sales Staff", "Payment / PaymentService, PaymentRecord", "UC-07, Class, Seq-Book, State", "TC-FR07-01, TC-FR07-02, TC-FR07-03", "Designed (Pending Build)"),
        ("FR-08", "Functional", "Event Preparation Checklist Auto-Generation & Task Tracking", "Should Have", "Kitchen Team Lead", "Checklist / ChecklistService, EventChecklist", "UC-08, Class, Seq-Book, Activity", "TC-FR08-01, TC-FR08-02", "Designed (Pending Build)"),
        ("FR-09", "Functional", "Role-Based Access Control (RBAC) & Immutable Audit Logging", "Must Have", "Owner / Security", "SecurityAudit / StaffUser, AuditLog", "UC-09, UC-10, Class, Seq-Quote/Book", "TC-FR09-01, TC-FR09-02, TC-NFR06-01", "Designed (Pending Build)"),
        ("FR-10", "Functional", "Operational Event Calendar, Team Schedule & Payment Dashboard", "Should Have", "Sales, Kitchen, Owner", "BookingCapacity / BookingService", "UC-11, Class", "TC-FR10-01, TC-FR10-02", "Designed (Pending Build)"),
        ("FR-11", "Functional", "Expiring Quote, Provisional Timeout & Overdue Balance Alerts", "Could Have", "Sales, Owner", "Quotation & BookingCapacity", "UC-09, UC-10, Activity", "TC-FR11-01, TC-FR11-02", "Designed (Pending Build)"),
        ("NFR-01", "NFR: Accuracy", "100% active Master Price lookup; <=5s propagation to new quotes", "Must Have", "Owner, Sales Staff", "MasterData & Quotation", "Seq-Quote, Architecture", "TC-NFR01-01, TC-NFR01-02", "Verification Defined"),
        ("NFR-02", "NFR: Availability", ">=99.5% uptime during 08:00-22:00 IST monthly window", "Must Have", "Owner, Sales, Kitchen", "Deployment / App Server & DB", "Architecture", "VER-NFR02-01 (SLA Audit)", "Verification Defined"),
        ("NFR-03", "NFR: Usability", ">=90% staff complete Quote-to-Booking in <=3 min with <=1 error", "Must Have", "Sales Staff, Kitchen", "Presentation Layer UI", "Seq-Quote, Seq-Book, Activity", "VER-NFR03-01 (UAT Observation)", "Verification Defined"),
        ("NFR-04", "NFR: Performance", "p95 server response <=2.0s at 20 concurrent staff sessions", "Should Have", "Sales, Kitchen", "App Controllers & DB Indexes", "Architecture", "TC-NFR04-01 (Load Test)", "Verification Defined"),
        ("NFR-05", "NFR: Concurrency", "0 Large Kitchen Team double-bookings across 100 concurrent races", "Must Have", "Owner, Kitchen Lead", "CapacityService / ACID Lock", "Seq-Book, State, Architecture", "TC-NFR05-01 (Concurrency Test)", "Verification Defined"),
        ("NFR-06", "NFR: Security", "100% RBAC enforcement + immutable AuditLog on price/state edits", "Must Have", "Owner / Compliance", "SecurityAudit / AuthFilter, AuditLog", "Class, Seq-Quote, Seq-Book", "TC-NFR06-01, TC-NFR06-02", "Verification Defined"),
        ("FR-EXT-01", "Deferred Scope", "Online Customer Self-Service Portal (+25 dev days, Release 2)", "Won't Have", "Owner (DEC-02)", "Release 2 External Portal", "Use Case (Deferred Note)", "Deferred to Release 2 Test Plan", "Deferred (DEC-02)"),
    ]

    for idx, r in enumerate(rows):
        row_num = 4 + idx
        ws.set_row(row_num, 32)
        for c, val in enumerate(r):
            if c == 3:
                style = fmt["must"] if val == "Must Have" else (fmt["should"] if val == "Should Have" else (fmt["could"] if val == "Could Have" else fmt["wont"]))
            elif c in (0, 1, 8):
                style = fmt["cell_c"]
            else:
                style = fmt["cell"]
            ws.write(row_num, c, val, style)

    # Summary counts using COUNTIF
    sum_row = 23
    ws.write(sum_row, 0, "Summary Totals", fmt["bold"])
    ws.write(sum_row, 1, "FR Count", fmt["bold"])
    ws.write_formula(sum_row, 2, '=COUNTIF(B5:B22,"Functional")', fmt["num"])
    ws.write(sum_row + 1, 1, "NFR Count", fmt["bold"])
    ws.write_formula(sum_row + 1, 2, '=COUNTIF(B5:B22,"NFR:*")', fmt["num"])
    ws.write(sum_row + 2, 1, "Must Have", fmt["bold"])
    ws.write_formula(sum_row + 2, 2, '=COUNTIF(D5:D22,"Must Have")', fmt["num"])
    ws.write(sum_row + 3, 1, "Should Have", fmt["bold"])
    ws.write_formula(sum_row + 3, 2, '=COUNTIF(D5:D22,"Should Have")', fmt["num"])
    ws.write(sum_row + 4, 1, "Could Have", fmt["bold"])
    ws.write_formula(sum_row + 4, 2, '=COUNTIF(D5:D22,"Could Have")', fmt["num"])
    ws.write(sum_row + 5, 1, "Won't Have", fmt["bold"])
    ws.write_formula(sum_row + 5, 2, '=COUNTIF(D5:D22,"Won\'t Have")', fmt["num"])

    wb.close()
    print("Wrote:", path)


def build_cpm_workbook():
    path = os.path.join(OUT_DIR, "CPM_Schedule_and_WBS.xlsx")
    wb = xlsxwriter.Workbook(path)
    fmt = add_formats(wb)

    # Sheet 1: CPM Network Schedule with Live Excel Formulas!
    ws = wb.add_worksheet("CPM_Schedule")
    ws.set_column("A:A", 8)
    ws.set_column("B:B", 28)
    ws.set_column("C:C", 26)
    ws.set_column("D:D", 11)
    ws.set_column("E:I", 9)
    ws.set_column("J:J", 14)
    ws.set_column("K:K", 26)

    ws.write("A1", "CaterPro — CPM Network Schedule & Float Calculations", fmt["title"])
    ws.write("A2", "Fixed Case Study 130 Data | Working-Day Convention (t=0 start, Day 22) | Live Formulas", fmt["subtitle"])

    headers = ["ID", "Activity", "Predecessors", "Duration (d)", "ES", "EF", "LS", "LF", "Total Float", "Critical?", "Assigned Resource Role(s)"]
    for c, h in enumerate(headers):
        ws.write(3, c, h, fmt["hdr"])
    ws.set_row(3, 28)

    # Rows 5..12 (0-indexed 4..11)
    # Row 5: A, Row 6: B, Row 7: C, Row 8: D, Row 9: E, Row 10: F, Row 11: G, Row 12: H
    activities = [
        ("A", "Requirements", "None", 5, "0", "=E5+D5", "=H5-D5", "=MIN(G6,G8)", "=G5-E5", "PM / BA + All Stakeholders"),
        ("B", "Price and menu master data", "A", 8, "=F5", "=E6+D6", "=H6-D6", "=G7", "=G6-E6", "Owner + Sales + Dev-1"),
        ("C", "Quotation module", "B", 10, "=F6", "=E7+D7", "=H7-D7", "=G11", "=G7-E7", "Dev-1 (Quotation Lead)"),
        ("D", "Booking and capacity module", "A", 12, "=F5", "=E8+D8", "=H8-D8", "=MIN(G9,G10)", "=G8-E8", "Dev-2 (Capacity Lead)"),
        ("E", "Payment tracking", "D", 6, "=F8", "=E9+D9", "=H9-D9", "=G11", "=G9-E9", "Dev-2 + Sales SME"),
        ("F", "Event checklist", "D", 5, "=F8", "=E10+D10", "=H10-D10", "=G11", "=G10-E10", "Dev-1/2 + Kitchen Lead"),
        ("G", "Testing", "C, E, F", 6, "=MAX(F7,F9,F10)", "=E11+D11", "=H11-D11", "=G12", "=G11-E11", "QA Engineer + Dev-1/2 + UAT"),
        ("H", "Staff training", "G", 3, "=F11", "=E12+D12", "=H12-D12", "=F12", "=G12-E12", "PM / BA + Owner + Staff"),
    ]

    for idx, (aid, name, pred, dur, es_f, ef_f, ls_f, lf_f, tf_f, role) in enumerate(activities):
        r = 4 + idx
        excel_r = r + 1
        ws.set_row(r, 24)
        ws.write(r, 0, aid, fmt["cell_c"])
        ws.write(r, 1, name, fmt["cell"])
        ws.write(r, 2, pred, fmt["cell_c"])
        ws.write(r, 3, dur, fmt["num"])
        if es_f == "0":
            ws.write(r, 4, 0, fmt["num"])
        else:
            ws.write_formula(r, 4, es_f, fmt["num"])
        ws.write_formula(r, 5, ef_f, fmt["num"])
        ws.write_formula(r, 6, ls_f, fmt["num"])
        ws.write_formula(r, 7, lf_f, fmt["num"])
        ws.write_formula(r, 8, tf_f, fmt["num"])
        ws.write_formula(r, 9, f'=IF(I{excel_r}=0,"YES (CRITICAL)","NO (Non-Crit)")', fmt["crit"] if aid != "F" else fmt["noncrit"])
        ws.write(r, 10, role, fmt["cell"])

    ws.write(13, 1, "Total Project Duration (Days)", fmt["bold"])
    ws.write_formula(13, 3, "=MAX(F5:F12)", fmt["num"])
    ws.write(14, 1, "Sum of Individual Activity Durations (Effort Days)", fmt["bold"])
    ws.write_formula(14, 3, "=SUM(D5:D12)", fmt["num"])

    # Sheet 2: Path Analysis & Milestones
    ws2 = wb.add_worksheet("Paths_and_Milestones")
    ws2.set_column("A:A", 14)
    ws2.set_column("B:B", 38)
    ws2.set_column("C:C", 18)
    ws2.set_column("D:D", 16)
    ws2.set_column("E:E", 26)
    ws2.write("A1", "CaterPro — All Network Paths & Zero-Duration Milestones", fmt["title"])
    for c, h in enumerate(["Path ID", "Activity Sequence", "Duration Formula", "Path Duration (d)", "Status"]):
        ws2.write(2, c, h, fmt["hdr"])
    ws2.set_row(2, 26)

    paths = [
        ("Path 1", "A -> B -> C -> G -> H", "5 + 8 + 10 + 6 + 3", "=CPM_Schedule!D5+CPM_Schedule!D6+CPM_Schedule!D7+CPM_Schedule!D11+CPM_Schedule!D12", "CRITICAL PATH 1 (Master Data)"),
        ("Path 2", "A -> D -> E -> G -> H", "5 + 12 + 6 + 6 + 3", "=CPM_Schedule!D5+CPM_Schedule!D8+CPM_Schedule!D9+CPM_Schedule!D11+CPM_Schedule!D12", "CRITICAL PATH 2 (Booking/Pay)"),
        ("Path 3", "A -> D -> F -> G -> H", "5 + 12 + 5 + 6 + 3", "=CPM_Schedule!D5+CPM_Schedule!D8+CPM_Schedule!D10+CPM_Schedule!D11+CPM_Schedule!D12", "Non-Critical (1d Float on F)"),
    ]
    for idx, (pid, seq, dstr, df, st) in enumerate(paths):
        r = 3 + idx
        ws2.set_row(r, 24)
        ws2.write(r, 0, pid, fmt["cell_c"])
        ws2.write(r, 1, seq, fmt["cell"])
        ws2.write(r, 2, dstr, fmt["cell_c"])
        ws2.write_formula(r, 3, df, fmt["num"])
        ws2.write(r, 4, st, fmt["crit"] if "CRITICAL" in st else fmt["noncrit"])

    ws2.write("A8", "Zero-Duration Milestones", fmt["title"])
    for c, h in enumerate(["Milestone ID", "Milestone Name", "Trigger Activity", "Target Day", "Exit Criteria"]):
        ws2.write(9, c, h, fmt["hdr"])
    milestones = [
        ("M0", "Project Kickoff & Charter Sign-Off", "Start", "=0", "Scope baseline & DEC-02 approved"),
        ("M1", "Master Data Ready", "B (EF)", "=CPM_Schedule!F6", "100% menu items, packages & active prices validated"),
        ("M2", "Core Modules Development Complete", "C, E, F (max EF)", "=MAX(CPM_Schedule!F7,CPM_Schedule!F9,CPM_Schedule!F10)", "Quotation, Booking/Capacity, Payment, Checklist ready for test"),
        ("M3", "Testing & UAT Sign-Off", "G (EF)", "=CPM_Schedule!F11", "All BVA, Decision Table & UAT checks passed"),
        ("M4", "System Live (Release 1)", "H (EF)", "=CPM_Schedule!F12", "Staff trained; internal CaterPro operational"),
    ]
    for idx, (mid, mname, trig, df, crit) in enumerate(milestones):
        r = 10 + idx
        ws2.set_row(r, 24)
        ws2.write(r, 0, mid, fmt["cell_c"])
        ws2.write(r, 1, mname, fmt["cell"])
        ws2.write(r, 2, trig, fmt["cell_c"])
        ws2.write_formula(r, 3, df, fmt["num"])
        ws2.write(r, 4, crit, fmt["cell"])

    # Sheet 3: Business Case Loss Calculation
    ws3 = wb.add_worksheet("Business_Case_Loss")
    ws3.set_column("A:A", 42)
    ws3.set_column("B:B", 18)
    ws3.set_column("C:C", 38)
    ws3.write("A1", "CaterPro — Annual Quotation Error Loss Calculation", fmt["title"])
    ws3.write("A3", "Metric / Input Parameter", fmt["hdr"])
    ws3.write("B3", "Value", fmt["hdr"])
    ws3.write("C3", "Basis / Formula", fmt["hdr"])

    bc_rows = [
        ("Annual Events Handled (Assumed All Quoted)", 600, "Fixed Case Study 130 Input", "num"),
        ("Percentage of Quotations Using Outdated Prices", 0.18, "Fixed Case Study 130 Input (18%)", "pct"),
        ("Estimated Number of Affected Quotations / Year", "=B4*B5", "600 × 18% = 108 events", "num"),
        ("Average Financial Loss per Affected Event (INR)", 9000, "Fixed Case Study 130 Input (₹9,000)", "num"),
        ("Estimated Annual Quotation-Error Financial Loss (INR)", "=B6*B7", "108 × ₹9,000 = ₹9,72,000 / year", "num"),
        ("Estimated Monthly Average Loss Run-Rate (INR)", "=B8/12", "₹9,72,000 ÷ 12 = ₹81,000 / month", "num"),
    ]
    for idx, (lbl, val, note, vtype) in enumerate(bc_rows):
        r = 3 + idx
        ws3.set_row(r, 24)
        ws3.write(r, 0, lbl, fmt["bold"] if idx in (2, 4) else fmt["cell"])
        if isinstance(val, str) and val.startswith("="):
            ws3.write_formula(r, 1, val, fmt[vtype])
        else:
            ws3.write(r, 1, val, fmt[vtype])
        ws3.write(r, 2, note, fmt["cell"])

    wb.close()
    print("Wrote:", path)


def build_testing_workbook():
    path = os.path.join(OUT_DIR, "Test_Cases_and_Defect_Log.xlsx")
    wb = xlsxwriter.Workbook(path)
    fmt = add_formats(wb)

    # Sheet 1: Decision Table (Kitchen Capacity Booking Rules)
    ws1 = wb.add_worksheet("Kitchen_Decision_Table")
    ws1.set_column("A:A", 10)
    ws1.set_column("B:E", 19)
    ws1.set_column("F:H", 24)
    ws1.write("A1", "CaterPro — Kitchen-Capacity Booking Rules Decision Table", fmt["title"])
    ws1.write("A2", "Based on ASM-02 (1 Large Team: 150-1000 guests; 2 Standard Teams: 20-149 guests), ASM-03 (Lead 3-365d), ASM-04 (>=25% Advance)", fmt["subtitle"])

    dt_headers = ["Rule ID", "Guest Tier", "Date Lead Valid (3-365d)?", "Required Team Free?", "Advance >= 25%?", "Expected Booking Outcome", "Capacity Action", "Mapped Test ID"]
    for c, h in enumerate(dt_headers):
        ws1.write(3, c, h, fmt["hdr"])
    ws1.set_row(3, 30)

    dt_rows = [
        ("DT-R1", "Invalid (<20 or >1000)", "Any", "N/A", "Any", "Reject: Guest count out of valid range (20-1000)", "No capacity lock", "TC-DT-01"),
        ("DT-R2", "Standard or Large", "No (<3d or >365d)", "Any", "Any", "Reject: Event date outside 3-365 day booking window", "No capacity lock", "TC-DT-02"),
        ("DT-R3", "Standard (20-149)", "Yes", "Yes (>=1 Std Team free)", "No (<25%)", "Allow PROVISIONAL hold (48h timeout)", "Temporary HELD on Std Team", "TC-DT-03"),
        ("DT-R4", "Standard (20-149)", "Yes", "Yes (>=1 Std Team free)", "Yes (>=25%)", "Allow CONFIRMED booking + generate checklist", "LOCK 1 Standard Team", "TC-DT-04"),
        ("DT-R5", "Standard (20-149)", "Yes", "No (Both Std Teams busy)", "Any", "Reject: Standard kitchen capacity full for date", "No lock; suggest alt date", "TC-DT-05"),
        ("DT-R6", "Large (150-1000)", "Yes", "Yes (Large Team free)", "No (<25%)", "Allow PROVISIONAL hold (48h timeout)", "Temporary HELD on Large Team", "TC-DT-06"),
        ("DT-R7", "Large (150-1000)", "Yes", "Yes (Large Team free)", "Yes (>=25%)", "Allow CONFIRMED booking + generate checklist", "LOCK single Large Team", "TC-DT-07"),
        ("DT-R8", "Large (150-1000)", "Yes", "No (Large Team busy)", "Any", "Reject: Large Kitchen Team already booked (double-book blocked)", "No lock; suggest alt date", "TC-DT-08"),
    ]
    for idx, r in enumerate(dt_rows):
        row_n = 4 + idx
        ws1.set_row(row_n, 28)
        for c, val in enumerate(r):
            ws1.write(row_n, c, val, fmt["cell_c"] if c in (0, 2, 3, 4, 7) else fmt["cell"])

    # Sheet 2: Illustrative Defect Log (18 Pre-Release + 2 Post-Release)
    ws2 = wb.add_worksheet("Illustrative_Defect_Log")
    ws2.set_column("A:A", 11)
    ws2.set_column("B:B", 16)
    ws2.set_column("C:C", 18)
    ws2.set_column("D:D", 38)
    ws2.set_column("E:F", 13)
    ws2.set_column("G:G", 20)
    ws2.set_column("H:H", 16)

    ws2.write("A1", "CaterPro — Illustrative Defect Log (Pre-Implementation Simulation Data)", fmt["title"])
    ws2.merge_range("A2:H2", "IMPORTANT NOTICE (AGENTS.md §5.E): No software code exists. All defects below are ILLUSTRATIVE SIMULATION DATA to demonstrate Defect Density and DRE calculations transparently.", fmt["banner_warn"])
    ws2.set_row(1, 30)

    def_headers = ["Defect ID", "Detection Phase", "Module", "Illustrative Defect Summary", "Severity", "Priority", "Linked Requirement / Test", "Illustrative Status"]
    for c, h in enumerate(def_headers):
        ws2.write(3, c, h, fmt["hdr"])
    ws2.set_row(3, 28)

    defects = [
        ("DEF-01", "Pre-Release (Unit)", "Quotation", "Stale cached price used if PriceSchedule updated mid-session", "Critical", "P1", "FR-02 / NFR-01 / TC-NFR01-01", "Fixed & Retested"),
        ("DEF-02", "Pre-Release (Unit)", "BookingCapacity", "Off-by-one: 150 guests routed to Standard instead of Large Team", "Critical", "P1", "FR-04 / TC-BVA-G05", "Fixed & Retested"),
        ("DEF-03", "Pre-Release (Unit)", "BookingCapacity", "Guest count 19 accepted due to > instead of >= 20 check", "Major", "P2", "FR-04 / TC-BVA-G01", "Fixed & Retested"),
        ("DEF-04", "Pre-Release (Unit)", "BookingCapacity", "Event date lead-time check allowed today + 2 days", "Major", "P2", "FR-04 / TC-BVA-D01", "Fixed & Retested"),
        ("DEF-05", "Pre-Release (Unit)", "Payment", "24.9% advance rounding edge accepted as 25% threshold", "Major", "P1", "FR-07 / TC-FR07-02", "Fixed & Retested"),
        ("DEF-06", "Pre-Release (Integ)", "BookingCapacity", "Concurrent confirm requests both passed pre-check before lock", "Critical", "P1", "FR-05 / NFR-05 / TC-NFR05-01", "Fixed & Retested"),
        ("DEF-07", "Pre-Release (Integ)", "BookingCapacity", "Cancelled Provisional booking failed to release CapacityAllocation", "Critical", "P1", "FR-06 / TC-ST-04", "Fixed & Retested"),
        ("DEF-08", "Pre-Release (Integ)", "Quotation", "Issued quotation price mutated after Master Price revision", "Critical", "P1", "FR-03 / TC-FR03-01", "Fixed & Retested"),
        ("DEF-09", "Pre-Release (Integ)", "Checklist", "Checklist creation failed when booking had custom package", "Major", "P2", "FR-08 / TC-FR08-01", "Fixed & Retested"),
        ("DEF-10", "Pre-Release (Integ)", "SecurityAudit", "Sales role API call reached MasterPrice update endpoint", "Critical", "P1", "FR-09 / NFR-06 / TC-NFR06-01", "Fixed & Retested"),
        ("DEF-11", "Pre-Release (System)", "Quotation", "PDF export wrapped long dish names across page boundary", "Minor", "P3", "FR-03 / TC-FR03-02", "Fixed & Retested"),
        ("DEF-12", "Pre-Release (System)", "Quotation", "GST calculation rounding differed by ₹1 on fractional line items", "Major", "P2", "FR-02 / TC-FR02-02", "Fixed & Retested"),
        ("DEF-13", "Pre-Release (System)", "BookingCapacity", "366-day future date check failed on leap-year boundary", "Minor", "P3", "FR-04 / TC-BVA-D06", "Fixed & Retested"),
        ("DEF-14", "Pre-Release (System)", "Payment", "Duplicate receipt reference number allowed on retry click", "Major", "P2", "FR-07 / TC-FR07-03", "Fixed & Retested"),
        ("DEF-15", "Pre-Release (System)", "SecurityAudit", "AuditLog omitted previous unit price on PriceSchedule edit", "Major", "P2", "FR-09 / NFR-06 / TC-NFR06-02", "Fixed & Retested"),
        ("DEF-16", "Pre-Release (UAT)", "Quotation", "Tax breakdown label unclear to Sales Staff during UAT", "Minor", "P3", "NFR-03 / VER-NFR03-01", "Fixed & Retested"),
        ("DEF-17", "Pre-Release (UAT)", "Checklist", "Kitchen checklist print view missed allergen notes column", "Major", "P2", "FR-08 / TC-FR08-02", "Fixed & Retested"),
        ("DEF-18", "Pre-Release (UAT)", "BookingCapacity", "Calendar filter defaulted to past month instead of current week", "Minor", "P3", "FR-10 / TC-FR10-01", "Fixed & Retested"),
        ("DEF-19", "Post-Release (Escaped)", "Checklist", "Large wedding >600 guests missed extra chafing-dish task rule", "Major", "P2", "FR-08 (Post-Release Escaped)", "Escaped (Patch Logged)"),
        ("DEF-20", "Post-Release (Escaped)", "Quotation", "Expired quote reminder alert fired at 00:00 UTC instead of IST", "Minor", "P3", "FR-11 (Post-Release Escaped)", "Escaped (Patch Logged)"),
    ]

    for idx, r in enumerate(defects):
        rn = 4 + idx
        ws2.set_row(rn, 24)
        for c, val in enumerate(r):
            ws2.write(rn, c, val, fmt["cell_c"] if c in (0, 1, 4, 5, 7) else fmt["cell"])

    # Sheet 3: Defect Density & DRE Calculations (Live Formulas)
    ws3 = wb.add_worksheet("QA_Metrics_DD_and_DRE")
    ws3.set_column("A:A", 44)
    ws3.set_column("B:B", 18)
    ws3.set_column("C:C", 46)
    ws3.write("A1", "CaterPro — Illustrative Defect Density & DRE Calculations", fmt["title"])
    ws3.merge_range("A2:C2", "All figures below reference the Illustrative Defect Log and Illustrative 8.0 KLOC Size Benchmark (ASM-08).", fmt["banner_warn"])
    ws3.write("A4", "Metric", fmt["hdr"])
    ws3.write("B4", "Calculated Value", fmt["hdr"])
    ws3.write("C4", "Formula & Methodology", fmt["hdr"])

    metrics = [
        ("Pre-Release Defects Removed Before Delivery (E)", '=COUNTIF(Illustrative_Defect_Log!B5:B24,"Pre-Release*")', "Count of Unit/Integ/System/UAT defects = 18", "num"),
        ("Post-Release Escaped Defects (D)", '=COUNTIF(Illustrative_Defect_Log!B5:B24,"Post-Release*")', "Count of escaped post-release defects = 2", "num"),
        ("Total Combined Defects (E + D)", "=B5+B6", "E + D = 18 + 2 = 20", "num"),
        ("Illustrative Estimated Size Benchmark (KLOC)", 8.0, "ASM-08 Benchmark (1.2+1.8+2.4+1.3+1.3 KLOC)", "dec"),
        ("Pre-Release Defect Density (Defects / KLOC)", "=B5/B8", "E ÷ KLOC = 18 ÷ 8.0 = 2.25 defects/KLOC (Day 20 p. 3)", "dec"),
        ("Total Lifecycle Defect Density (Defects / KLOC)", "=B7/B8", "(E + D) ÷ KLOC = 20 ÷ 8.0 = 2.50 defects/KLOC", "dec"),
        ("Defect Removal Efficiency (DRE %)", "=B5/(B5+B6)", "DRE = E ÷ (E + D) × 100% = 18 ÷ 20 = 90.0%", "pct"),
    ]
    for idx, (lbl, formula, note, ftype) in enumerate(metrics):
        rn = 4 + idx
        ws3.set_row(rn, 24)
        ws3.write(rn, 0, lbl, fmt["bold"] if idx in (4, 6) else fmt["cell"])
        if isinstance(formula, str) and formula.startswith("="):
            ws3.write_formula(rn, 1, formula, fmt[ftype])
        else:
            ws3.write(rn, 1, formula, fmt[ftype])
        ws3.write(rn, 2, note, fmt["cell"])

    wb.close()
    print("Wrote:", path)


def build_risk_workbook():
    path = os.path.join(OUT_DIR, "Risk_and_Issue_Register.xlsx")
    wb = xlsxwriter.Workbook(path)
    fmt = add_formats(wb)

    ws1 = wb.add_worksheet("Risk_Register")
    ws1.set_column("A:A", 9)
    ws1.set_column("B:B", 24)
    ws1.set_column("C:C", 34)
    ws1.set_column("D:F", 10)
    ws1.set_column("G:G", 9)
    ws1.set_column("H:H", 13)
    ws1.set_column("I:J", 30)
    ws1.set_column("K:K", 18)

    ws1.write("A1", "CaterPro — Project Risk Register (Future Uncertain Events)", fmt["title"])
    ws1.write("A2", "Scale: Probability (1-5) × Impact (1-5) = Exposure (1-25) [Day 29 Convention] | Top 3 Ranked Risks Receive Full RMMM Plans", fmt["subtitle"])

    headers = ["Risk ID", "Risk Title", "Cause -> Event -> Effect (Day 23 Format)", "Prob (1-5)", "Imp (1-5)", "Exposure (P×I)", "Rank", "Strategy", "Preventive / Mitigation Action", "Contingency Plan", "Risk Owner"]
    for c, h in enumerate(headers):
        ws1.write(3, c, h, fmt["hdr"])
    ws1.set_row(3, 30)

    risks = [
        ("R-01", "Master-Data Delays", "Menu/price lists scattered across Word & spreadsheets -> B delayed >8d -> Critical Path 1 slips System Live date", 4, 5, 1, "Mitigate", "Start menu extraction during Req phase; assign dedicated Sales SME; freeze initial 80% catalog by Day 9", "Use verified top-20 package rates for Day 13 M1 gate; import long-tail seasonal dishes post-live", "Owner / Manager"),
        ("R-02", "Staff Resistance to System", "Sales & Kitchen staff accustomed to Word/diary -> revert to shadow spreadsheets -> stale quotes & double-books persist", 4, 4, 2, "Mitigate", "Co-design UI mockups in Req phase; highlight 3-min quote speed; run hands-on role-based training (H)", "Mandate digital quote IDs on all advance receipts; Owner conducts weekly adoption spot-checks", "Sales Lead & Owner"),
        ("R-03", "Capacity Logic / Concurrency Bug", "Complex guest-tier + concurrent confirms -> double-booking of single Large Kitchen Team -> catastrophic event failure", 3, 5, 3, "Avoid / Mitigate", "Enforce server-side ACID DB row locks; complete BVA + Decision Table + 100-thread race testing", "Manual Owner sign-off gate on all >=150 guest events during first 14 days post-live", "Dev-2 (Capacity Lead)"),
        ("R-04", "Incorrect Initial Price Data", "Manual migration typos in PriceSchedule -> systematic under-quoting -> continued financial margin leakage", 3, 4, 4, "Mitigate", "Dual-person verification of top-50 items against vendor invoices; automated range sanity checks", "Enable immediate Owner hotfix price revision with AuditLog alert on active quotes", "Owner / Manager"),
        ("R-05", "Scope Expansion (Portal Pressure)", "Owner requests Customer Portal inside Release 1 -> +25 dev days injected -> 32-day schedule & budget collapse", 3, 4, 4, "Avoid", "Formal DEC-02 deferral sign-off; formal Change Control Board gate for any Release 1 scope additions", "Demonstrate PDF quotation export + Release 2 backlog roadmap to satisfy customer sharing need", "Project Manager / BA"),
        ("R-06", "Testing Compression / Delays", "Dev delays in C or E shrink 6-day Testing window -> skipped regression or edge-case checks -> escaped bugs", 3, 4, 4, "Mitigate", "Write test cases & BVA matrices in parallel during Days 10-22; automate unit/capacity tests early", "Prioritize P1 capacity/pricing test execution; extend Testing via Weekend crunch or defer P3 UI polish", "QA / Test Engineer"),
        ("R-07", "Incomplete Capacity Requirements", "Ambiguous edge rules (e.g., 2 standard vs 1 large overlap) -> late design rework in Booking module", 2, 5, 7, "Mitigate", "Walk through 8-rule Decision Table with Kitchen Lead & Owner before Day 5 Requirements sign-off", "Configure conservative single-team lock rules initially until Kitchen Lead verifies prep-bay capacity", "PM / BA & Kitchen Lead"),
        ("R-08", "Training Difficulties", "3-day Staff Training insufficient for less tech-savvy staff -> high entry errors or slow quote turnaround", 3, 3, 9, "Mitigate", "Provide 1-page laminated quick-reference cards & sandbox practice events during Days 30-32", "Shadow-support sales desk for Week 1 post-live; schedule 1-on-1 refresher coaching", "PM / BA"),
        ("R-09", "Data Integrity / Backup Loss", "Hardware/DB crash or accidental deletion -> loss of active bookings & advance payment records", 2, 4, 8, "Mitigate", "Automated daily encrypted DB backups + ACID foreign-key constraints + immutable AuditLog", "Restore latest point-in-time snapshot and reconcile against issued PDFs/bank receipts", "Dev-2 / SysAdmin"),
        ("R-10", "Infrastructure / Network Outage", "Local office internet/server hiccup blocks browser access during client call -> stalled sales quote", 2, 3, 10, "Accept / Mitigate", "Provide reliable office broadband + mobile hotspot fallback + printed master rate sheet backup", "Log manual inquiry on contingency pad & sync into CaterPro immediately upon reconnect", "Owner / Operations"),
    ]

    for idx, (rid, title, cee, p, imp, rnk, strat, mit, cont, own) in enumerate(risks):
        rn = 4 + idx
        er = rn + 1
        ws1.set_row(rn, 46)
        ws1.write(rn, 0, rid, fmt["cell_c"])
        ws1.write(rn, 1, title, fmt["bold"])
        ws1.write(rn, 2, cee, fmt["cell"])
        ws1.write(rn, 3, p, fmt["num"])
        ws1.write(rn, 4, imp, fmt["num"])
        ws1.write_formula(rn, 5, f"=D{er}*E{er}", fmt["crit"] if p * imp >= 15 else fmt["num"])
        ws1.write_formula(rn, 6, f"=RANK(F{er},$F$5:$F$14)", fmt["num"])
        ws1.write(rn, 7, strat, fmt["cell_c"])
        ws1.write(rn, 8, mit, fmt["cell"])
        ws1.write(rn, 9, cont, fmt["cell"])
        ws1.write(rn, 10, own, fmt["cell"])

    # Sheet 2: Separate Issue Log (Already Occurred Problems — SWE PS 2.png & Day 23/29)
    ws2 = wb.add_worksheet("Issue_Log")
    ws2.set_column("A:A", 10)
    ws2.set_column("B:B", 14)
    ws2.set_column("C:C", 34)
    ws2.set_column("D:D", 32)
    ws2.set_column("E:E", 14)
    ws2.set_column("F:F", 28)
    ws2.set_column("G:G", 16)

    ws2.write("A1", "CaterPro — Issue Log (Historical / Already-Occurred Operational & Project Issues)", fmt["title"])
    ws2.write("A2", "Maintained strictly separate from future Risks (SWE PS 2.png Objective & Day 23/29 Rule)", fmt["subtitle"])

    for c, h in enumerate(["Issue ID", "Logged Date", "Actual Occurred Problem", "Observed Business / Project Impact", "Severity", "Action Taken / Resolution Owner", "Status"]):
        ws2.write(3, c, h, fmt["hdr"])
    ws2.set_row(3, 28)

    issues = [
        ("ISS-01", "Pre-Project (Last Yr)", "Sales staff issued Word quotations using outdated menu prices across 18% of 600 annual events", "Estimated ₹9,72,000 annual margin loss (108 events × ₹9,000 avg)", "Critical", "Triggered CaterPro project; resolved structurally via FR-01..FR-03 (Owner)", "In Remediation (Rel 1)"),
        ("ISS-02", "Pre-Project (Last Yr)", "Only Large Kitchen Team double-booked twice in paper diary last year", "Severe operational disruption, emergency outsourcing cost & reputation risk", "Critical", "Resolved structurally via FR-04/FR-05 atomic server lock (Booking Module)", "In Remediation (Rel 1)"),
        ("ISS-03", "Day 2 (Req Phase)", "Owner vs. Staff scope conflict: Owner requested Customer Portal while staff demanded internal fix first", "Blocked initial requirement sign-off until scope & schedule impact evaluated", "High", "Evaluated +25d impact; recorded formal DEC-02 deferral to Release 2 (Owner/PM)", "Resolved (DEC-02)"),
        ("ISS-04", "Day 3 (Req Phase)", "Legacy price lists scattered across 3 unversioned spreadsheets with conflicting dish rates", "Delayed clean initial baseline compilation during Requirements elicitation", "Medium", "Consolidated authoritative rate sheet flagged for Activity B verification (Sales Lead)", "Resolved / Tracked"),
    ]
    for idx, r in enumerate(issues):
        rn = 4 + idx
        ws2.set_row(rn, 36)
        for c, val in enumerate(r):
            ws2.write(rn, c, val, fmt["cell_c"] if c in (0, 1, 4, 6) else fmt["cell"])

    wb.close()
    print("Wrote:", path)


if __name__ == "__main__":
    build_rtm_workbook()
    build_cpm_workbook()
    build_testing_workbook()
    build_risk_workbook()
