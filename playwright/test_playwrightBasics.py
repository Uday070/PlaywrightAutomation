import time

import pytest
from playwright.sync_api import Page, Playwright, expect


def test_playwrightBasics(playwright):
     browser = playwright.chromium.launch(headless=False)
     context = browser.new_context()
     page = context.new_page()
     page.goto("https://www.netflix.com")

#chromium headless mode, 1 single context

def test_playwrightShortcut(page:Page):

     page.goto("https://www.netflix.com")
@pytest.mark.smoke
def test_coreLocators(page:Page):
     page.goto("https://rahulshettyacademy.com/loginpagePractise/")
     page.get_by_label("Username:").fill("rahulshettyacademy")
     page.get_by_label("Password:").fill("Learning@830$3K2")
     page.get_by_role("combobox").select_option("teach")
     page.get_by_role("link", name="terms and conditions").click()
     page.locator("#terms").check()
     page.get_by_role("button", name="Sign In").click()
     expect(page.get_by_text("Incorrect  username/password.")).to_be_visible()
     time.sleep(5)

def test_firefoxBrowser(playwright: Playwright):
     browser = playwright.firefox.launch(headless=False)
     context = browser.new_context()
     page = context.new_page()
     page.goto("https://www.netflix.com")