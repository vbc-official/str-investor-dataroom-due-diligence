---
name: str-investor-dataroom-due-diligence
description: >-
  Use when: Preparing ahead of a Seed, Series A, or strategic M&A process before investors request documents. Builds a clean, indexed venture due diligence data room covering corporate, financial, commercial, product, legal, and HR records to accelerate term-sheet closing. Produces: 7-folder numbered due diligence data room structure. | Kích hoạt khi cần: Tổ chức Data Room chuẩn nhà đầu tư phục vụ thẩm định Due Diligence - Thiết lập kho tài liệu thẩm định đầu tư gọn gàng, đánh chỉ mục đầy đủ từ hồ sơ pháp nhân, tài chính, thương mại, sản phẩm, pháp lý đến nhân sự để rút ngắn thời gian chốt term sheet..
---

# Organizing an Investor-Ready Data Room for Due Diligence (Tổ chức Data Room chuẩn nhà đầu tư phục vụ thẩm định Due Diligence)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Startup, SaaS & Business Finance | **Repository:** `vbc-official/str-investor-dataroom-due-diligence`
> **VI Summary:** Thiết lập kho tài liệu thẩm định đầu tư gọn gàng, đánh chỉ mục đầy đủ từ hồ sơ pháp nhân, tài chính, thương mại, sản phẩm, pháp lý đến nhân sự để rút ngắn thời gian chốt term sheet.

## 1. When to Use / Khi nào kích hoạt
- Preparing ahead of a Seed, Series A, or strategic M&A process before investors request documents.
- Eliminating diligence delays caused by missing IP assignments, unsigned contracts, or unreconciled financials.
- Controlling tiered document access between initial partner review and post-term-sheet confirmatory diligence.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Organize folders by standard investor diligence categories with consistent numbering and clean PDF/XLSX naming.
- Gate sensitive customer PII, source code, and employee salaries behind Tier 2 (post-term-sheet) permissions.
- Ensure every metric in the pitch deck reconciles exactly to the financial model and billing exports in the room.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Corporate & Cap Table Docs** | Incorporation charter, bylaws, board consents, cap table export, and issued SAFEs/notes. |
| **Financial & Tax Package** | Monthly P&L/balance sheet, 3-year model, bank statements, and prior tax filings. |
| **Commercial & Customer Proof** | Top customer contracts, cohort retention workbook, pipeline report, and churn log. |
| **IP & Employment Records** | Signed PIIAs/IP assignments for all founders and contractors, plus key vendor agreements. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Tier 1 (Pre-Term Sheet): Deck, financial model, anonymized cohort data, high-level cap table summary, product roadmap.
- Tier 2 (Post-Term Sheet / Confirmatory): Named customer contracts, employee comp, full bank statements, source code audit.
- Zero unexecuted ('draft' or unsigned) legal agreements allowed in final diligence folders.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Sharing raw accounting dumps with mismatched numbers compared to the fundraising deck.
- [!] Discovering a missing contractor IP assignment mid-diligence, stalling closing for weeks.
- [!] Granting full download access to unredacted customer lists and employee salaries to early-stage tire-kickers.

### Verification Checklist
- [ ] 7-folder numbered due diligence data room structure
- [ ] Master Diligence Readiness Tracker with Tier 1 / Tier 2 access tags
- [ ] IP, 83(b), and cap table hygiene audit log
- [ ] Data Room 'Read Me First' index and metric reconciliation note
