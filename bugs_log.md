# Bug Log: Travel.pk (Part A) & techabout.com (Part B)

---

### BUG-001: Unhandled Checkout Exception ("Flight booking is temporarily unavailable") on International Flight Selection
* **ID:** `BUG-001`
* **Title:** Selecting a valid international flight (`ISB -> DXB`) redirects to an unhandled checkout unavailability screen
* **Product:** Travel.pk
* **URL:** `https://travel.pk/checkout/?offerId=off_035EOdOhtlqO8I2H2XM1ZY` (from `https://travel.pk/air/search/?origin=ISB&destination=DXB&departure=2026-12-17&adults=1&passengers=1&cabin=economy`)
* **Severity:** Critical
* **Priority:** P1
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:23:00 PKT (UTC+5)
* **Preconditions:** Guest user on `https://travel.pk/air/search/` with valid international route (`ISB` to `DXB`) and future departure date (`2026-12-17`).
* **Steps to Reproduce:**
  1. Navigate to `https://travel.pk/air/search/`.
  2. Select `One Way`, From: `Islamabad International Airport (ISB)`, To: `Dubai (DXB)`, Departure: `Thu, Dec 17`, `1 Adult`, `Economy`.
  3. Click `Search Flights`.
  4. On the results list (15 flights returned), expand `3 fares` on the PIA flight (`Rs 77,350`).
  5. Click `Select` on the `Lite Economy (Rs 77,350)` fare option.
* **Expected Result:** User transitions to the Passenger Details / Review screen displaying the selected Rs 77,350 fare breakdown before payment.
* **Actual Result:** Application navigates to `/checkout/?offerId=...` and renders a blocking error page: *"Flight booking is temporarily unavailable. Please try again later or contact support for help with an existing booking."* with `Try again` and `Return to flight search` buttons.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-001.png`
* **Notes:** Complete conversion blocker preventing progression to passenger info and payment steps. Also reproduced with multi-passenger searches (`1 Adult, 3 Children, 1 Infant`).

---

### BUG-002: Domestic Route Search (`ISB -> KHI`) Blocked by Generic Rejection Banner
* **ID:** `BUG-002`
* **Title:** Searching a major domestic route (`ISB` to `KHI`) halts with a red "Search Error" banner
* **Product:** Travel.pk
* **URL:** `https://travel.pk/air/search/?origin=ISB&destination=KHI&departure=2026-12-17&adults=1&passengers=1&cabin=economy`
* **Severity:** High
* **Priority:** P1
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:26:00 PKT (UTC+5)
* **Preconditions:** Guest user on Travel.pk flight search widget.
* **Steps to Reproduce:**
  1. Select `One Way` trip type.
  2. Enter From: `Islamabad International Airport (ISB)` and To: `Karachi (KHI)`.
  3. Select Departure date `Thu, Dec 17` and `1 Adult`.
  4. Click `Search Flights`.
* **Expected Result:** Available domestic flights are displayed, or domestic airport pairs are clearly flagged/disabled in the autocomplete selector if domestic inventory is unsupported.
* **Actual Result:** Search executes and fails with a red alert box: *"Search Error: We don't currently sell flights on this domestic route. Contact us for assisted booking, or search an international route."*
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-002.png`
* **Notes:** Allows users to configure and submit domestic searches only to reject them post-submission.

---

### BUG-003: Search Widget Permits Invalid Passenger Ratio (`1 Adult, 3 Children, 1 Infant`)
* **ID:** `BUG-003`
* **Title:** Travellers selector allows 3 Children and 1 Infant with 1 Adult and submits unvalidated query payload
* **Product:** Travel.pk
* **URL:** `https://travel.pk/air/search/?origin=ISB&destination=DXB&departure=2026-12-17&adults=1&children=3&infants=1&passengers=5&cabin=economy`
* **Severity:** Medium
* **Priority:** P2
* **Environment:** ENV-02 (Windows 11 Pro / Firefox & Chrome Desktop)
* **Timestamp + Timezone:** 2026-12-14 11:28:00 PKT (UTC+5)
* **Preconditions:** User has opened the `Travelers` dropdown on the Travel.pk search form.
* **Steps to Reproduce:**
  1. Click the `Travelers` field on `https://travel.pk/air/search/`.
  2. Leave `Adult` = `1`.
  3. Increment `Child` to `3` and `Infant` to `1` (total `5 travelers`).
  4. Click `Done` and submit search for `ISB` to `DXB` on `Thu, Dec 17`.
* **Expected Result:** Frontend enforces airline safety/GDS ratios (e.g., max 2 children per adult or explicit accompaniment rules) and warns the user before dispatching the API query.
* **Actual Result:** Widget accepts `1 Adult, 3 Children, 1 Infant` without validation feedback and queries live inventory (`Rs 294,460` starting fare) with `adults=1&children=3&infants=1&passengers=5`.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-003.png`
* **Notes:** Risk Area 1 finding (Traveller Count Ratios).

---

### BUG-004: Header Navigation Dropdowns (`Services`, `More`) Require Manual Clicks on Desktop
* **ID:** `BUG-004`
* **Title:** Top header dropdown menus (`Services`, `More`) do not expand on mouse hover on desktop viewports
* **Product:** Travel.pk
* **URL:** `https://travel.pk/air/search/`
* **Severity:** Medium
* **Priority:** P2
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:30:00 PKT (UTC+5)
* **Preconditions:** Desktop viewport (`>1024px`) active on Travel.pk.
* **Steps to Reproduce:**
  1. Move mouse cursor over `Services` or `More` in the top navigation header.
  2. Observe menu state without clicking.
  3. Click directly on the `More` label/chevron.
* **Expected Result:** Dropdown menu expands smoothly on desktop pointer hover, consistent with standard desktop navigation patterns.
* **Actual Result:** Hovering triggers no visual state change; users must explicitly click the menu item to reveal sub-links.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-004.png`
* **Notes:** Minor desktop navigation friction.

---

### BUG-005: Negative `adults=-1` Query Parameter Silently Falls Back to `1 traveler` Without User Warning
* **ID:** `BUG-005`
* **Title:** Tampering `adults=-1` in search URL silently resets traveller count to `1 traveler` with no validation notice
* **Product:** Travel.pk
* **URL:** `https://travel.pk/air/search/?origin=ISB&destination=DXB&departure=2026-12-17&adults=-1&passengers=1&cabin=economy`
* **Severity:** Low
* **Priority:** P3
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:33:00 PKT (UTC+5)
* **Preconditions:** Valid search results URL loaded in browser address bar.
* **Steps to Reproduce:**
  1. Execute a flight search from `ISB` to `DXB` for `2026-12-17`.
  2. In the browser address bar, modify `adults=1` to `adults=-1` and press `Enter`.
  3. Observe the search summary header and URL query string.
* **Expected Result:** Frontend normalizes the URL query string (`adults=1`) and/or displays a subtle notice that invalid passenger parameters were adjusted.
* **Actual Result:** The search summary displays `1 traveler` and loads 15 flights (`Rs 77,286`), while leaving the malformed `adults=-1` parameter intact in the URL bar without feedback.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-005.png`
* **Notes:** Risk Area 2 finding (Deep Links). Note: Unlike earlier builds that hung on a skeleton loader, the page no longer crashes, but silent parameter mutation can cause confusion when sharing deep links.

---

### BUG-006: Currency Switcher (`USD`) Is Non-Functional / Static on Service Pricing Pages
* **ID:** `BUG-006`
* **Title:** Service pricing (`From $30,000`) remains hardcoded in USD regardless of header currency selector
* **Product:** techabout.com
* **URL:** `https://www.techabout.com/services/ai-ml-solutions`
* **Severity:** Medium
* **Priority:** P2
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:41:00 PKT (UTC+5)
* **Preconditions:** User on `https://www.techabout.com`.
* **Steps to Reproduce:**
  1. Inspect the currency dropdown (`US USD`) in the top-right navigation bar on the homepage.
  2. Navigate to `Services` -> `AI & Machine Learning` (`/services/ai-ml-solutions`).
  3. Interact with the currency selector and observe the `INVESTMENT` price card (`From $30,000`).
* **Expected Result:** Switching currency dynamically converts displayed service investment estimates (e.g., to PKR/EUR/GBP) and persists across route transitions.
* **Actual Result:** Investment pricing remains static at `From $30,000` in USD without dynamic currency conversion.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-006.png`
* **Notes:** Directly impacts international and local Pakistani visitors evaluating project pricing.

---

### BUG-007: Live Site Count Data Mismatch Between `/portfolio` (`46 Live sites`) and `/our-assets` (`0 Live sites`)
* **ID:** `BUG-007`
* **Title:** `/our-assets` displays `0 Live sites` and `131 Held domains`, contradicting `/portfolio` (`46 Live sites, 85 Held domains`)
* **Product:** techabout.com
* **URL:** `https://www.techabout.com/our-assets` (compared against `https://www.techabout.com/portfolio`)
* **Severity:** Medium
* **Priority:** P2
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:44:00 PKT (UTC+5)
* **Preconditions:** Guest user browsing TechAbout public asset records.
* **Steps to Reproduce:**
  1. Open `https://www.techabout.com/portfolio` and observe the summary counters (`131 properties`: `46 Live sites`, `85 Held domains`, `1998 Oldest registration`).
  2. Navigate to `https://www.techabout.com/our-assets` (via `Work` -> `Our Assets` or footer `Our Assets`).
  3. Inspect the summary stat cards directly below the hero banner.
* **Expected Result:** Both pages query the same asset dataset and display consistent counts (`46 Live sites` and `85 Held domains`).
* **Actual Result:** `/our-assets` reports `0` Live sites and `131` Held domains, contradicting `/portfolio` which lists `Travel.pk`, `TECHi.com`, `WPArena.com`, etc. as `Live`.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-007.png`
* **Notes:** Public proof and data integrity defect on a flagship corporate verification page.

---

### BUG-008: `/news` Archive Lacks Pagination Controls and Renders Blank Image Placeholders on Scroll
* **ID:** `BUG-008`
* **Title:** Newsroom timeline loads all 10 years (2017–2026) on a single unpaginated page with unloaded gray image thumbnails
* **Product:** techabout.com
* **URL:** `https://www.techabout.com/news`
* **Severity:** Low
* **Priority:** P3
* **Environment:** ENV-01 (Windows 11 Pro / Chrome Desktop 1920x1080)
* **Timestamp + Timezone:** 2026-12-14 11:47:00 PKT (UTC+5)
* **Preconditions:** User navigates to `https://www.techabout.com/news`.
* **Steps to Reproduce:**
  1. Open `https://www.techabout.com/news`.
  2. Scroll down through the `2026` entries (`AccountStop.com`, `Travel.pk`) and `2025` section down to `2017`.
  3. Observe article thumbnails and the bottom of the feed.
* **Expected Result:** Long chronological archives use pagination or a `Load more` control (similar to `/portfolio` which uses `Load more (107 left)`), and article thumbnails render reliably on scroll.
* **Actual Result:** All 26 dispatches from 2026 to 2017 render in one continuous vertical scroll with no pagination controls, and multiple article cards (`AccountStop.com`, `Travel.pk`, `2025 Regional expansion`) display empty gray placeholder boxes instead of thumbnails.
* **Reproducibility:** 3/3 (100%)
* **Evidence:** `evidence/BUG-008.png`
* **Notes:** UI consistency and lazy-loading defect compared to `/portfolio`.