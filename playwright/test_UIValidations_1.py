import pytest
from playwright.sync_api import Page, expect


def test_UIValidationDynamicScript(page: Page):
    #Iphone X, Nokia Edge -> verify 2 items are showing in cart
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()
    NokiaEdgeProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    NokiaEdgeProduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)


def test_childWindowHandle(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newPage_info:
        page.get_by_role("link", name="Free Access to InterviewQues/ResumeAssistance/Material").click()
        childPage = newPage_info.value
        text = childPage.locator(".red").text_content()
        trimedText = text.split("at")
        words = trimedText[1].strip()
        assert (words.split(" ")[0]) == "mentor@rahulshettyacademy.com"
        #expect(trimedText[1].split(" ")[0]).to_have_text("mentor@rahulshettyacademy.com")
