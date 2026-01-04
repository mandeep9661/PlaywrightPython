from http.client import responses

from playwright.sync_api import Playwright
orderPayload = {"orders":[{"country":"India","productOrderedId":"68a961459320a140fe1ca57a"}]}

class APIUtils:

    def get_token(self, playwright: Playwright, user_credentials):
        user_email = user_credentials["userEmail"]
        user_password = user_credentials["userPassword"]
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/auth/login", data={"userEmail":user_email,"userPassword":user_password})
        assert response.ok
        print(response.json())
        response_body = response.json()
        return response_body["token"]

    def create_order(self, playwright : Playwright, user_credentials):
        token = self.get_token(playwright, user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/order/create-order",
                                 data=orderPayload,
                                 headers={"Authorization": token,
                                          "content-type" : "application/json"})
        print(response.json())
        response_body = response.json()
        return response_body["orders"][0]