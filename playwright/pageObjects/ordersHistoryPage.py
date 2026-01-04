from .ordersDetailsPage import OrderDetailsPage


class OrdersHistoryPage:

    def __init__(self, page):
        self.page = page

    def selectOrder(self, order_id):
        row_of_order_id = self.page.locator("tr").filter(has_text=order_id)
        row_of_order_id.get_by_role("button", name="View").click()
        return OrderDetailsPage(self.page)