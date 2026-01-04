import time

from playwright.sync_api import Page, expect


def test_UiValidation1(page: Page):
    #iphone X Nokia Edge --> verify 2 items are showing
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.locator("#terms").check()
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()
    nokiaProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media")).to_have_count(2)

def test_childWindowHandle(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newPage_Info:
        #Step1
        #Step2
        page.locator(".blinkingText").click()  #New Page
        childPage = newPage_Info.value
        text = childPage.locator(".red").text_content()
        #One way
        # lst =text.split(" ")
        # print(lst[4])

        #second way
        # words = text.split("at") # ['Please email us ', ' mentor@rahulshettyacademy.com with below templ', 'e to receive response ']
        # email = words[1].split(" ")[1]
        # print(email)
        # assert email == "mentor@rahulshettyacademy.com"

        #third way
        words = text.split(
            "at")  # ['Please email us ', ' mentor@rahulshettyacademy.com with below templ', 'e to receive response ']
        email = words[1].strip().split(" ")[0]
        print(email)
        assert email == "mentor@rahulshettyacademy.com"


