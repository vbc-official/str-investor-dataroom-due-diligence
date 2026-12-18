#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="381"
SKILL_SLUG="str-investor-dataroom-due-diligence"
REPO_URL="https://github.com/vbc-official/str-investor-dataroom-due-diligence.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Corporate & Cap Table Docs" "Incorporation charter, bylaws, board consents, cap table export, and issued SAFEs/notes."
  printf '  - %s: %s\n' "Financial & Tax Package" "Monthly P&L/balance sheet, 3-year model, bank statements, and prior tax filings."
  printf '  - %s: %s\n' "Commercial & Customer Proof" "Top customer contracts, cohort retention workbook, pipeline report, and churn log."
  printf '  - %s: %s\n' "IP & Employment Records" "Signed PIIAs/IP assignments for all founders and contractors, plus key vendor agreements."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] 7-folder numbered due diligence data room structure"
  printf '%s\n' "2. [ ] Master Diligence Readiness Tracker with Tier 1 / Tier 2 access tags"
  printf '%s\n' "3. [ ] IP, 83(b), and cap table hygiene audit log"
  printf '%s\n' "4. [ ] Data Room 'Read Me First' index and metric reconciliation note"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
