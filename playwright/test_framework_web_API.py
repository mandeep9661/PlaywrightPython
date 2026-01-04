import json
import time

import pytest
from playwright.sync_api import Playwright, expect

from pageObjects.loginPage import LoginPage
from utils.apiBaseFramework import APIUtils

# Json file -> util -> access into test
with open('playwright/data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]

@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browser_instance, user_credentials):
    user_email = user_credentials["userEmail"]
    user_password = user_credentials["userPassword"]
    #Create order -> orderID
    api_utils = APIUtils()
    order_id = api_utils.create_order(playwright, user_credentials)
    # Login
    login = LoginPage(browser_instance)
    login.navigation()
    dashboard = login.login(user_email, user_password)
    #order History page -> order is present
    order_history_page = dashboard.selectOrdersNavLink()
    order_details_page = order_history_page.selectOrder(order_id)
    order_details_page.verifyOrderMessage()



