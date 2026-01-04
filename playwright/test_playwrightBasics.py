import time

from playwright.sync_api import Page, expect, Playwright


def test_playwrightBasics(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.google.com")

def test_playwrightShortCut(page : Page):
    page.goto("https://www.google.com")

def test_coreLocators(page : Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.locator("#terms").check()
    page.get_by_role("combobox").select_option("teach")
    # page.get_by_role("checkbox").click()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    time.sleep(5)

def test_loginFailed(page : Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("fkad")
    page.locator("#terms").check()
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name = "Sign In").click()
    expect(page.get_by_text(" username/password.")).to_be_visible()

def test_firefoxBrowser(playwright: Playwright):
    firefoxbrowser = playwright.firefox.launch(headless=False)
    page = firefoxbrowser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("fkad")
    page.locator("#terms").check()
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text(" username/password.")).to_be_visible()
