import pytest
from pytest_bdd import given, when, then, parser, scenario, scenarios, parsers

from pageObjects.login import LoginPage
from utils.apiBaseFramework import APIUtils

scenarios('features/orderTransaction.feature')

@pytest.fixture
def shared_data():
    return {}


@given(parsers.parse('place the item order with {userEmail} and {userPassword}'))
def place_item_order(playwright, userEmail, userPassword, shared_data):
    user_credentials = {"userEmail": userEmail, "userPassword": userPassword}
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    shared_data['orderId'] = orderId

@given('the user is on landing page')
def user_is_on_landing_page(browserInstance, shared_data):
    loginPage = LoginPage(browserInstance)  # object for login page class
    loginPage.navigate()
    shared_data['loginPage'] = loginPage

@when(parsers.parse('I login to the portal with {userEmail} and {userPassword}'))
def login_to_portal(browserInstance, userEmail, userPassword, shared_data):
    loginPage = shared_data['loginPage']
    dashboardPage = loginPage.login(userEmail, userPassword)
    shared_data['dashboardPage'] = dashboardPage


@when('navigate to orders page')
def navigate_to_orders_page(browserInstance, shared_data):
    dashboardPage = shared_data['dashboardPage']
    orderHistory = dashboardPage.OrdersNavigation()
    shared_data['orderHistory'] = orderHistory

@when('select the orderId')
def select_order_id(shared_data):
    orderId = shared_data['orderId']
    orderHistory = shared_data['orderHistory']
    orderDetails = orderHistory.selectOrder(orderId)
    shared_data['orderDetails'] = orderDetails

@then('order message is successfully displayed')
def order_message_successfully_displayed(shared_data):
    orderDetails = shared_data['orderDetails']
    orderDetails.verifyOrderMessage()