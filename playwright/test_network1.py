import time

from playwright.sync_api import Page

fakePayloadOrderResponse = {"data":[],"message":"No Orders"}

# api call from browser -> api call content server return back response back to browser -> browser use response to generate html

def intercept_response(route):
    route.fulfill(
        json= fakePayloadOrderResponse
    )

def test_network_1(page : Page):
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("mkc9661@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Maddy@123")
    page.get_by_role("button", name="login").click()
    page.get_by_role("navigation").get_by_role("button", name="ORDERS").click()
    time.sleep(4)
    result = page.locator(".mt-4").text_content()
    print(result)
