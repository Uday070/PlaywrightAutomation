from playwright.sync_api import Page

fakePayloadOrderResponse = {"data":[], "message": "No Orders"}
#-> API calls from browser -> API call contact server return back response -> browser use response to generate html/css

def intercept_response(route):
    route.fulfill(
        json=fakePayloadOrderResponse
    )



def test_Network(page: Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("udaymehrotra42@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Uday@123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    print(page.locator(".mt-4").text_content())