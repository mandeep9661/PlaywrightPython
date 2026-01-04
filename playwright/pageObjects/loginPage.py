from .dashboardPage import DashboardPage


class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigation(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, user_email, user_password):
        # self.page.locator("#userEmail").fill("mkc9661@gmail.com")
        # self.page.locator("#userPassword").fill("Maddy@123")
        self.page.get_by_placeholder("email@example.com").fill(user_email)
        self.page.get_by_placeholder("enter your passsword").fill(user_password)
        self.page.get_by_role("button", name="login").click()
        return DashboardPage(self.page)