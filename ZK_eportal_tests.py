from playwright.sync_api import Page, expect
from playwright.sync_api import sync_playwright



def test_news_detail_load():


    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=300)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://eportal-test.zlinskykraj.cz/")
        news_folder = page.locator("a", has_text=("Aktuality"))
        news_folder.click()
        page.wait_for_load_state("load")
        expect(page.locator("h1", has_text="Aktuality")).to_be_visible(timeout=5000)
        button = page.locator("a:has-text('Zobrazit')").nth(0)
        expect(page.locator("h1")).to_be_visible(timeout=5000)
        button.click()
        page.wait_for_timeout(1000)
        browser.close()