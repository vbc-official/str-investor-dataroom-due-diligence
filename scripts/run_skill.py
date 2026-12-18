#!/usr/bin/env python3
"""Python runner and input validator for str-investor-dataroom-due-diligence."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
