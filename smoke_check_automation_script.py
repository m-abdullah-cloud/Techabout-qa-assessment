import time
from playwright.sync_api import sync_playwright

def run_smoke_check():
    """
    Lightweight Smoke Check for Travel.pk & techabout.com
    Status: Submitted as an unrun reference script per assessment instructions.
    Includes 5 assertions and polite delays between requests.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()

        # 1. Travel.pk Flight Search Page Load
        page.goto("https://travel.pk/air/search/", timeout=20000)
        assert "Travel" in page.title(), "Assertion 1 Failed: Travel.pk title missing"
        time.sleep(2)  # Polite delay

        # 2. Travel.pk Search Flights CTA Visibility
        search_btn = page.locator("button:has-text('Search Flights')")
        assert search_btn.is_visible(), "Assertion 2 Failed: Search Flights button not visible"

        # 3. Travel.pk Departure & Destination Inputs Present
        from_input = page.locator("input[placeholder*='Departure']").first
        to_input = page.locator("input[placeholder*='Destination']").first
        assert from_input.is_visible() and to_input.is_visible(), "Assertion 3 Failed: Route inputs missing"
        time.sleep(2)  # Polite delay

        # 4. TechAbout Homepage Load & Primary Navigation
        page.goto("https://www.techabout.com", timeout=20000)
        assert "TechAbout" in page.title(), "Assertion 4 Failed: TechAbout title mismatch"
        assert page.locator("nav").first.is_visible(), "Assertion 5 Failed: Primary navigation missing"
        time.sleep(2)  # Polite delay

        # 5. TechAbout /our-assets Route Accessibility
        page.goto("https://www.techabout.com/our-assets", timeout=20000)
        assert "/our-assets" in page.url, "Assertion 6 Failed: /our-assets route did not load"

        browser.close()
        print("Smoke check completed: all 6 assertions passed.")

if __name__ == "__main__":
    run_smoke_check()