import json
import os
from pathlib import Path

import pytest
from playwright.sync_api import Playwright, expect
from pageObjects.login import LoginPage
from pageObjects.dashboard import DashboardPage
from utils.apiBaseFramework import APIUtils

#JSON file -> util -> access into test
file_path = Path(__file__).parent / "data" / "credentials.json"

with open(file_path) as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']
@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
    userName = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]


    #Create Order -> Order ID
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    #Login
    loginPage = LoginPage(browserInstance) # object for login page class
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, userPassword)

    #order History page -> order is present
    orderHistory = dashboardPage.OrdersNavigation()
    orderDetails = orderHistory.selectOrder(orderId)
    orderDetails.verifyOrderMessage()


