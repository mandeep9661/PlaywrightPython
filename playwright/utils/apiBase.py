from http.client import responses

from playwright.sync_api import Playwright
orderPayload = {"orders":[{"country":"India","productOrderedId":"68a961459320a140fe1ca57a"}]}

class APIUtils:

    def get_token(self, playwright: Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/auth/login", data={"userEmail":"mkc9661@gmail.com","userPassword":"Maddy@123"})
        assert response.ok
        print(response.json())
        response_body = response.json()
        return response_body["token"]

    def create_order(self, playwright : Playwright):
        token = self.get_token(playwright)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(url="/api/ecom/order/create-order",
                                 data=orderPayload,
                                 headers={"Authorization": token,
                                          "content-type" : "application/json"})
        print(response.json())
        response_body = response.json()
        return response_body["orders"][0]