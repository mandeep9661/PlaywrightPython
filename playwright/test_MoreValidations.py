import time

from playwright.sync_api import Page, expect


def test_UIChecks(page : Page):

    #hide/display and placeholder
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    # page.locator("#hide-textbox").click()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #AlertBoxes
    page.on("dialog", lambda dialog : dialog.accept())
    page.on("dialog", lambda dialog: print(dialog.message))
    page.get_by_role("button", name="Confirm").click()
    # page.locator("#confirmbtn").click()

    #frameHandling
    pageFrame = page.frame_locator("#courses-iframe")
    #Using link then multiple elements are there then first navigate to parent and the child element
    pageFrame.get_by_role("navigation").get_by_role("link", name="All-Access").click()
    expect(pageFrame.locator("body")).to_contain_text("Access Plans")
    #Use index
    pageFrame.get_by_role("link", name="Home").first.click()
    expect(pageFrame.locator("body")).to_contain_text("An Academy")
    #Use href
    pageFrame.locator('a[href="/learning-paths"]').first.click()
    expect(pageFrame.locator("body")).to_contain_text("Learning Journey")


    # Check the price of rice is equal to 37
    # identify the price column
    # Identify rice row
    # extract the price of the rice
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count() != 0:
            priceColValue = index
            print(f"Price column value is {priceColValue}")
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    # expect(riceRow.locator("td").nth(priceColValue)).to_contain_text("37")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")


def test_MouseHover(page : Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()


