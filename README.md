# QA Tester Practical Assessment — Travel.pk & techabout.com

## Overview
This repository contains the complete Quality Assurance (QA) assessment deliverables for **Travel.pk** (`https://travel.pk`) and **techabout.com** (`https://techabout.com`). All testing was executed in a guest/unauthenticated browser session using synthetic, non-production inputs only, with zero form submissions or live booking transactions triggered.

* **Candidate:** Muhammad Abdullah
* **Execution Date & Timezone:** December 14, 2026 (PKT / UTC+5)
* **Total Timebox:** 5.5 Hours
* **Browser & Viewport:** Desktop Chromium (1366×768) & Mobile Emulation (390×844)

---

## Repository Contents

| File / Folder | Description |
| :--- | :--- |
| `README.md` | Project overview, execution scope, and quick summary of deliverables. |
| `test-plan.md` | Risk-based exploratory test plan covering scope, test matrix, guest-mode constraints, and pass/fail criteria. |
| `bugs.md` | Detailed defect log documenting **8 verified bugs** (5 on Travel.pk, 3 on techabout.com) with reproduction steps, expected vs. actual behavior, and environment details. |
| `triage.md` | Release readiness assessment, severity/priority matrix, root-cause grouping, and recommended fix order. |
| `smoke_check.py` | Unrun Playwright (Python) smoke-check script designed to verify core routes, navigation elements, and key UI states. |
| `SQA_Master_Report_Updated.docx` | Formatted executive QA report combining the test plan, defect summary, triage analysis, and sign-off recommendation. |
| `Bug_Evidence_Report_Updated.docx` | Visual defect dossier pairing each bug report with its corresponding timestamped screenshot evidence. |
| `evidence/` | Folder containing annotated screenshot proofs (`BUG-001.png` through `BUG-008.png`). |

---

## Summary of Findings

* **Total Verified Defects:** 8 (Travel.pk: 5 | techabout.com: 3)
* **Severity Breakdown:**
  * **High / Major:** 3
  * **Medium / Moderate:** 4
  * **Low / Minor:** 1
* **Safety & Compliance:** Zero real PII, payment credentials, or production database writes were performed during testing.
