import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "381",
  "slug": "str-investor-dataroom-due-diligence",
  "title": "Organizing an Investor-Ready Data Room for Due Diligence",
  "description": "Builds a clean, indexed venture due diligence data room covering corporate, financial, commercial, product, legal, and HR records to accelerate term-sheet closing.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Corporate & Cap Table Docs",
      "detail": "Incorporation charter, bylaws, board consents, cap table export, and issued SAFEs/notes."
    },
    {
      "field": "Financial & Tax Package",
      "detail": "Monthly P&L/balance sheet, 3-year model, bank statements, and prior tax filings."
    },
    {
      "field": "Commercial & Customer Proof",
      "detail": "Top customer contracts, cohort retention workbook, pipeline report, and churn log."
    },
    {
      "field": "IP & Employment Records",
      "detail": "Signed PIIAs/IP assignments for all founders and contractors, plus key vendor agreements."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Create Standardized Folder Taxonomy",
      "actions": [
        "Set up numbered root folders: 01_Company_Overview, 02_Corporate_Legal, 03_CapTable_Financing, 04_Financials, 05_Commercial_GTM, 06_Product_Tech_Security, 07_Team_HR.",
        "Define a master index spreadsheet tracking document status, owner, and access tier (Tier 1 vs Tier 2)."
      ]
    },
    {
      "stepTitle": "Audit Corporate and IP Hygiene",
      "actions": [
        "Verify every founder, employee, and contractor has a signed Invention Assignment (PIIA) and valid 83(b) election where applicable.",
        "Confirm cap table totals match signed stock purchase agreements, option grants, and SAFE instruments."
      ]
    },
    {
      "stepTitle": "Reconcile Financial and Commercial Evidence",
      "actions": [
        "Cross-check pitch deck ARR, NRR, and burn figures against the 3-year model and accounting exports.",
        "Include anonymized customer cohort data and sample MSAs in Tier 1, reserving named contracts for Tier 2."
      ]
    },
    {
      "stepTitle": "Prepare Product, Security, and Compliance Packet",
      "actions": [
        "Compile architecture overview, product roadmap, SOC 2/GDPR posture, and open-source license inventory.",
        "Redact sensitive credentials, API keys, or personal home addresses from all uploaded PDFs."
      ]
    },
    {
      "stepTitle": "Run Pre-Launch Mock Diligence Check",
      "actions": [
        "Test all links, permissions, and file readability using a guest viewer account.",
        "Draft a 1-page 'Read Me First' guide explaining folder structure and any known historical anomalies."
      ]
    }
  ],
  "rules": [
    "Tier 1 (Pre-Term Sheet): Deck, financial model, anonymized cohort data, high-level cap table summary, product roadmap.",
    "Tier 2 (Post-Term Sheet / Confirmatory): Named customer contracts, employee comp, full bank statements, source code audit.",
    "Zero unexecuted ('draft' or unsigned) legal agreements allowed in final diligence folders."
  ],
  "pitfalls": [
    "Sharing raw accounting dumps with mismatched numbers compared to the fundraising deck.",
    "Discovering a missing contractor IP assignment mid-diligence, stalling closing for weeks.",
    "Granting full download access to unredacted customer lists and employee salaries to early-stage tire-kickers."
  ],
  "checklist": [
    "7-folder numbered due diligence data room structure",
    "Master Diligence Readiness Tracker with Tier 1 / Tier 2 access tags",
    "IP, 83(b), and cap table hygiene audit log",
    "Data Room 'Read Me First' index and metric reconciliation note"
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
