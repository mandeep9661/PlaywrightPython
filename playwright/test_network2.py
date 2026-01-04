import time

import pytest
from playwright.sync_api import Page, Playwright, expect

from utils.apiBase import APIUtils


# api call from browser -> api call content server return back response back to browser -> browser use response to generate html

def intercept_response(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=693ac50132ed8658712d11db")

def test_network_1(page : Page):
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("mkc9661@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Maddy@123")
    page.get_by_role("button", name="login").click()
    page.get_by_role("navigation").get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    time.sleep(4)
    message = page.locator(".blink_me").text_content()
    print(message)

@pytest.mark.smoke
def test_session_storage(playwright : Playwright):
    api_utils = APIUtils()
    get_token = api_utils.get_token(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    # script to inject token in session local storage
    page.add_init_script(f"""localStorage.setItem('token', '{get_token}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text('Your Orders')).to_be_visible( )

