import time

from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils


def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #Create order -> orderID
    api_utils = APIUtils()
    order_id = api_utils.create_order(playwright)
    print("order_id : ", order_id)

    #Login
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    # page.locator("#userEmail").fill("mkc9661@gmail.com")
    # page.locator("#userPassword").fill("Maddy@123")
    page.get_by_placeholder("email@example.com").fill("mkc9661@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Maddy@123")
    page.get_by_role("button", name="login").click()

    #order History page -> order is present
    page.get_by_role("navigation").get_by_role("button", name="ORDERS").click()
    row_of_order_id = page.locator("tr").filter(has_text = order_id)
    row_of_order_id.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
    context.close()



