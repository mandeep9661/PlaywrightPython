import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pageObjects.loginPage import LoginPage
from utils.apiBaseFramework import APIUtils

scenarios('features/orderTransaction.feature')

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('place the item order with {username} and {password}'))
def place_item_order(playwright, username, password, shared_data):
    user_credentials = {"userEmail": username, "userPassword": password}
    api_utils = APIUtils()
    order_id = api_utils.create_order(playwright, user_credentials)
    shared_data['order_id'] = order_id

@given('the user is landing on page')
def user_is_landing_page(browser_instance, shared_data):
    login_page = LoginPage(browser_instance)
    login_page.navigation()
    shared_data['login_page'] = login_page

@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username, password, shared_data):
    login_page = shared_data['login_page']
    dashboard_page = login_page.login(username, password)
    shared_data['dashboard_page'] = dashboard_page

@when('navigate to order page')
def navigate_to_order_page(shared_data):
    dashboard_page = shared_data['dashboard_page']
    order_history_page = dashboard_page.selectOrdersNavLink()
    shared_data['order_history_page'] = order_history_page

@when('select the orderId')
def select_order_Id(shared_data):
    order_history_page = shared_data['order_history_page']
    order_details_page = order_history_page.selectOrder(shared_data['order_id'])
    shared_data['order_details_page'] = order_details_page

@then('order message is successfully display')
def order_message(shared_data):
    order_details_page = shared_data['order_details_page']
    order_details_page.verifyOrderMessage()