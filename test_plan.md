# Test Plan: Travel.pk Flight Booking Flow & TechAbout Charter

**Author:** Muhammad Abdullah  
**Date:** December 14, 2026 (PKT / UTC+5)  
**Target Platforms:**  
- Primary: [Travel.pk](https://travel.pk) (Flight Search & Checkout Flow)  
- Charter: [techabout.com](https://www.techabout.com)  
**Timebox Allocation:** 5.5 Hours Total (Part A: 3.25 Hours | Part B: 45 Mins | Triage, Scripting & Docs: 1.5 Hours)  
**Testing Strategy:** Risk-Based Manual Exploratory Testing & Synthetic Data Validation

---

## 1. Scope & Out-of-Scope

### In-Scope (Part A — Travel.pk):
* Landing page and `/air/search/` flight widget mechanics (`One Way`, `Round Trip`, `Multi-City` switching).
* Input validations (From/To airport autocomplete, same-city checks, date picker boundaries).
* Traveller count combinations (`Adults`, `Children`, `Infants`) and cabin class selection.
* Search results page: PKR fare presentation, fare tiers (`Lite`, `Standard`, `Freedom`), filters, sorting, and fare consistency from results card to checkout transition.
* **Self-Selected Risk Areas & Justifications:**
  1. **Traveller Count Ratios (GDS Compliance):** Testing extreme/invalid ratios (e.g., `1 Adult, 3 Children, 1 Infant`) because airline rules strictly cap lap infants at 1 per accompanying adult; frontend misses cause downstream booking failures.
  2. **Deep Links & URL Query Tampering:** Modifying search query parameters (`adults=-1`) directly in the browser bar to test frontend parameter sanitization and fallback resilience.
  3. **Mobile Viewport Responsiveness (`412x915`):** Auditing touch targets, date picker popovers, and horizontal overflow on mobile viewports where most Pakistani consumer traffic originates.

### In-Scope (Part B — techabout.com 45-Minute Charter):
* Header navigation mega menus (`Services`, `Work`, `Ventures`, `Company`, `Insights`) and currency switcher (`USD`).
* Core charter routes: `/careers` (via Company), `/our-assets` (and `/portfolio` cross-check), and `/news`.

### Out-of-Scope:
* Completing live flight bookings or entering real credit card, JazzCash, Easypaisa, CNIC, or personal credentials.
* Non-flight verticals on Travel.pk (`Plan a stay` hotels, `Packages`, `Umrah/Hajj`, `Visa`, `Insurance`).
* Automated vulnerability scanning, penetration testing, load/stress testing, or behind-login portals.

---

## 2. Risk-Based Priorities

* **P1 (Critical/High — Revenue & Conversion Blockers):** Checkout transition crashes, domestic route search blocks, or fare mismatches between search results and checkout.
* **P2 (Medium — Functional & Data Integrity):** Invalid traveller ratios accepted by search widget, currency switcher failing to update service pricing, asset count discrepancies across pages, and desktop dropdown hover failures.
* **P3 (Low — Edge Cases & Archive UX):** Silent query parameter fallbacks without user feedback, missing pagination on multi-year news archives, and minor cosmetic alignment issues.

---

## 3. Configurations & Environments Tested

| Config ID | OS & Device | Browser | Viewport | Focus |
| :--- | :--- | :--- | :--- | :--- |
| **ENV-01** | Windows 11 Pro (64-bit) | Google Chrome (Latest) | 1920x1080 (Desktop) | Primary booking flow & TechAbout charter |
| **ENV-02** | Windows 11 Pro (64-bit) | Mozilla Firefox (Latest) | 1920x1080 (Desktop) | Cross-browser traveller widget & filter checks |
| **ENV-03** | Mobile Emulation (Pixel 7) | Chrome DevTools | 412x915 (Mobile) | Mobile search form & responsive layout |

---

## 4. Entry & Exit Criteria

* **Entry Criteria:** Public availability of `travel.pk` and `techabout.com` in guest mode without credentials or paid tools.
* **Exit Criteria:** End-to-end flight search-to-checkout transition tested across domestic and international routes; 45-minute charter completed on `techabout.com`; 8+ reproducible bugs logged with timestamped evidence; triage report and smoke check script delivered.

---

## 5. What 8 More Hours Would Buy

1. **Physical Mobile Device Testing:** Testing native iOS Safari and Android Chrome date pickers and touch gestures on real hardware rather than DevTools emulation.
2. **Round-Trip & Multi-City Fare Matrix:** Testing multi-leg itinerary fare calculations, currency conversions, and fare-rule modal consistency across airlines.
3. **Network Throttling & Timeout Resilience:** Simulating slow 3G/4G connections and 5xx API responses during live fare fetches to verify loading states and retry mechanisms.
4. **Keyboard & Screen-Reader Accessibility (a11y):** Auditing tab order, focus traps in modals, and ARIA labels across the flight search widget and filter sidebar.