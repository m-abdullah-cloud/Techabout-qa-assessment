# Defect Triage & Business Impact Analysis

**Date:** December 14, 2026 (PKT)  
**Prepared By:** Muhammad Abdullah

---

## Top 5 Findings Ranked by Business Impact

### 1. BUG-001: Unhandled Checkout Exception ("Flight booking is temporarily unavailable")
* **Product:** Travel.pk | **Severity:** Critical | **Priority:** P1
* **Business Impact:** Total conversion blocker. Users can search and compare live PKR fares (`Rs 77,350`), but clicking `Select` redirects to `/checkout/?offerId=...` and fails 100% of the time, resulting in zero completed bookings.
* **What to Fix First & Developer Guidance:** **Fix #1 (Immediate Hotfix).** Inspect the `/checkout` route handler and supplier offer-verification API call (`off_...`). Ensure valid offer IDs transition to the passenger details form, and wrap supplier timeouts in a structured retry/fallback state rather than a dead-end error page.

### 2. BUG-002: Domestic Route Search (`ISB -> KHI`) Rejected Post-Submission
* **Product:** Travel.pk | **Severity:** High | **Priority:** P1
* **Business Impact:** Blocks all domestic Pakistani flight searches (e.g., `ISB -> KHI`, `LHE -> KHI`) after the user has already filled out the search form, causing immediate bounce and frustration.
* **Developer Guidance:** If domestic flight APIs are intentionally disabled in production, filter out domestic-to-domestic airport combinations upfront in the search widget or display an inline badge in the autocomplete dropdown before the user clicks `Search Flights`.

### 3. BUG-007: Live Site Count Contradiction Between `/portfolio` (`46 Live`) and `/our-assets` (`0 Live`)
* **Product:** techabout.com | **Severity:** Medium | **Priority:** P2
* **Business Impact:** TechAbout's homepage explicitly instructs visitors to *"Verify the linked evidence"* before relying on public records. Showing `0 Live sites` on `/our-assets` while `/portfolio` shows `46 Live sites` undermines enterprise client trust during due diligence.
* **Developer Guidance:** Align the status filter query on `/our-assets` so it reads the same `status === 'Live'` field used by `/portfolio` (`46 Live sites`, `85 Held domains`).

### 4. BUG-006: Currency Switcher (`USD`) Fails to Convert Service Investment Pricing
* **Product:** techabout.com | **Severity:** Medium | **Priority:** P2
* **Business Impact:** Local Pakistani and regional MENA/UK prospects using the header currency selector still see hardcoded USD pricing (`From $30,000` on `/services/ai-ml-solutions`), creating friction during project scoping.
* **Developer Guidance:** Connect the header currency context state to pricing components across `/services/*` or hide the currency switcher on pages that only support USD quotes.

### 5. BUG-003: Search Widget Accepts Invalid Passenger Ratio (`1 Adult, 3 Children, 1 Infant`)
* **Product:** Travel.pk | **Severity:** Medium | **Priority:** P2
* **Business Impact:** Permits unbookable or policy-violating passenger ratios to be queried against live airline suppliers, wasting API quota and risking checkout rejection once checkout is restored.
* **Developer Guidance:** Enforce standard GDS passenger validation rules in the Travellers popover (`Infants <= Adults`, and cap unaccompanied/under-supervised child ratios per airline rules).

---

## Triage Exclusions & Judgment Calls

### 1. Ruled Out as "Not a Bug": Past Date Selection in Flight Calendar & Negative `adults=-1` Crash Recovery
* **Details:** Tested selecting dates prior to `December 14, 2026` on the Travel.pk departure calendar—past dates are properly disabled and unclickable. Additionally, unlike older builds where `adults=-1` caused an infinite skeleton loader, the live app now gracefully recovers and loads `1 traveler` results (logged only as a P3 URL hygiene note in `BUG-005`, not a crash).

### 2. Chosen Not to File: Footer vs. Header Navigation Link Grouping Variance on `techabout.com`
* **Details:** On `techabout.com`, `Our Assets` appears under `Work` in the top header while `Careers` appears under `Company`, whereas the footer groups `Our Assets`, `Careers & Culture`, and `Newsroom` together under `Company`.
* **Why Excluded:** Both routes resolve cleanly (`200 OK`) without broken links; filing an information-architecture preference as a defect would add low-value noise over functional data and checkout bugs.