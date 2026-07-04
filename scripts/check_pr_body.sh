#!/usr/bin/env bash
set -euo pipefail

# Guardrails PR body check — Level 4 compliance gate
#
#   PR_BODY="$(gh pr view 42 --json body -q .body)" bash scripts/check_pr_body.sh

body="${PR_BODY:-}"

if [ -z "$body" ]; then
  echo "ERROR: PR_BODY is empty. Set PR_BODY to the pull request description."
  exit 1
fi

fail() {
  echo "guardrails-pr-check: FAIL — $1"
  exit 1
}

risk_checked=$(
  printf '%s' "$body" | grep -cE '^- \[[xX]\] (Low|Medium|High|Critical) —' || true
)
if [ "$risk_checked" -eq 0 ]; then
  fail "Risk Level section must have exactly one level checked ([x] Low/Medium/High/Critical)."
fi
if [ "$risk_checked" -gt 1 ]; then
  fail "Risk Level section has $risk_checked levels checked; pick exactly one."
fi

extract_fenced_after() {
  local label="$1"
  awk -v label="$label" '
    $0 ~ label { want=1; next }
    want && /^```/ {
      if (inblock) { exit }
      inblock=1
      next
    }
    want && inblock { print }
  ' <<< "$body"
}

commands="$(extract_fenced_after "Commands run:")"
results="$(extract_fenced_after "Results:")"

trimmed_commands="$(printf '%s\n' "$commands" | sed '/^[[:space:]]*$/d')"
trimmed_results="$(printf '%s\n' "$results" | sed '/^[[:space:]]*$/d')"

if [ -z "$trimmed_commands" ]; then
  fail "Validation Evidence → Commands run: block is empty. Paste the exact commands you ran."
fi
if [ -z "$trimmed_results" ]; then
  fail "Validation Evidence → Results: block is empty. Paste real output (or state why validation could not run)."
fi

if printf '%s' "$trimmed_results" | grep -qiE '^(n/a|todo|tbd|pending|\.\.\.)[[:space:]]*$'; then
  fail "Validation Evidence → Results looks like a placeholder. Paste real command output."
fi

doc_updated=$(
  printf '%s' "$body" | grep -cE '^- \[[xX]\] (\*\*)?Updated(\*\*)? —' || true
)
doc_na=$(
  printf '%s' "$body" | grep -cE '^- \[[xX]\] (\*\*)?N/A(\*\*)? —' || true
)
doc_checked=$((doc_updated + doc_na))
if [ "$doc_checked" -eq 0 ]; then
  fail "Documentation section must have exactly one box checked ([x] Updated or [x] N/A). See docs/doc-freshness.md."
fi
if [ "$doc_checked" -gt 1 ]; then
  fail "Documentation section has $doc_checked boxes checked; pick exactly one (Updated or N/A)."
fi

echo "guardrails-pr-check: PASS — risk level selected, validation evidence present, documentation declared."
