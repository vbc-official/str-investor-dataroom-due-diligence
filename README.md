# Organizing an Investor-Ready Data Room for Due Diligence (Tổ chức Data Room chuẩn nhà đầu tư phục vụ thẩm định Due Diligence)

> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-investor-dataroom-due-diligence` | **License:** MIT

- **EN:** Builds a clean, indexed venture due diligence data room covering corporate, financial, commercial, product, legal, and HR records to accelerate term-sheet closing.
- **VI:** **Tổ chức Data Room chuẩn nhà đầu tư phục vụ thẩm định Due Diligence** - Thiết lập kho tài liệu thẩm định đầu tư gọn gàng, đánh chỉ mục đầy đủ từ hồ sơ pháp nhân, tài chính, thương mại, sản phẩm, pháp lý đến nhân sự để rút ngắn thời gian chốt term sheet.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Organizing an Investor-Ready Data Room for Due Diligence** (**Tổ chức Data Room chuẩn nhà đầu tư phục vụ thẩm định Due Diligence**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing ahead of a Seed, Series A, or strategic M&A process before investors request documents.
- Eliminating diligence delays caused by missing IP assignments, unsigned contracts, or unreconciled financials.
- Controlling tiered document access between initial partner review and post-term-sheet confirmatory diligence.

**Sample Prompts (EN / VI):**
- *"Use `str-investor-dataroom-due-diligence` to execute Organizing an Investor-Ready Data Room for Due Diligence for my current project."*
- *"Áp dụng skill `str-investor-dataroom-due-diligence` (Tổ chức Data Room chuẩn nhà đầu tư phục vụ thẩm định Due Diligence) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Organizing an Investor-Ready Data Room for Due Diligence."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Organize folders by standard investor diligence categories with consistent numbering and clean PDF/XLSX naming.
- Gate sensitive customer PII, source code, and employee salaries behind Tier 2 (post-term-sheet) permissions.
- Ensure every metric in the pitch deck reconciles exactly to the financial model and billing exports in the room.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Corporate & Cap Table Docs** | Incorporation charter, bylaws, board consents, cap table export, and issued SAFEs/notes. |
| **Financial & Tax Package** | Monthly P&L/balance sheet, 3-year model, bank statements, and prior tax filings. |
| **Commercial & Customer Proof** | Top customer contracts, cohort retention workbook, pipeline report, and churn log. |
| **IP & Employment Records** | Signed PIIAs/IP assignments for all founders and contractors, plus key vendor agreements. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Corporate & Cap Table Docs": "<Incorporation charter, bylaws, board consents, c>",
  "Financial & Tax Package": "<Monthly P&L/balance sheet, 3-year model, bank st>",
  "Commercial & Customer Proof": "<Top customer contracts, cohort retention workboo>",
  "IP & Employment Records": "<Signed PIIAs/IP assignments for all founders and>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Create Standardized Folder Taxonomy
  - Set up numbered root folders: 01_Company_Overview, 02_Corporate_Legal, 03_CapTable_Financing, 04_Financials, 05_Commercial_GTM, 06_Product_Tech_Security, 07_Team_HR.
  - Define a master index spreadsheet tracking document status, owner, and access tier (Tier 1 vs Tier 2).

### Step 2: Audit Corporate and IP Hygiene
  - Verify every founder, employee, and contractor has a signed Invention Assignment (PIIA) and valid 83(b) election where applicable.
  - Confirm cap table totals match signed stock purchase agreements, option grants, and SAFE instruments.

### Step 3: Reconcile Financial and Commercial Evidence
  - Cross-check pitch deck ARR, NRR, and burn figures against the 3-year model and accounting exports.
  - Include anonymized customer cohort data and sample MSAs in Tier 1, reserving named contracts for Tier 2.

### Step 4: Prepare Product, Security, and Compliance Packet
  - Compile architecture overview, product roadmap, SOC 2/GDPR posture, and open-source license inventory.
  - Redact sensitive credentials, API keys, or personal home addresses from all uploaded PDFs.

### Step 5: Run Pre-Launch Mock Diligence Check
  - Test all links, permissions, and file readability using a guest viewer account.
  - Draft a 1-page 'Read Me First' guide explaining folder structure and any known historical anomalies.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Tier 1 (Pre-Term Sheet): Deck, financial model, anonymized cohort data, high-level cap table summary, product roadmap.
- Tier 2 (Post-Term Sheet / Confirmatory): Named customer contracts, employee comp, full bank statements, source code audit.
- Zero unexecuted ('draft' or unsigned) legal agreements allowed in final diligence folders.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Sharing raw accounting dumps with mismatched numbers compared to the fundraising deck.
- [!] Discovering a missing contractor IP assignment mid-diligence, stalling closing for weeks.
- [!] Granting full download access to unredacted customer lists and employee salaries to early-stage tire-kickers.

### Verification Checklist
- [ ] 7-folder numbered due diligence data room structure
- [ ] Master Diligence Readiness Tracker with Tier 1 / Tier 2 access tags
- [ ] IP, 83(b), and cap table hygiene audit log
- [ ] Data Room 'Read Me First' index and metric reconciliation note

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/str-investor-dataroom-due-diligence.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\str-investor-dataroom-due-diligence` (Windows) or `~/.gemini/config/plugins/str-investor-dataroom-due-diligence` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/str-investor-dataroom-due-diligence/` into `.agents/skills/str-investor-dataroom-due-diligence` or `.claude/skills/str-investor-dataroom-due-diligence`.

### Repository Layout / Cấu trúc tệp
```text
str-investor-dataroom-due-diligence/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/str-investor-dataroom-due-diligence/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
