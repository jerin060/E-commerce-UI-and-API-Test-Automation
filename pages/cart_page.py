from pages.base_page import BasePage


class CartPage(BasePage):
    """Step 1 of checkout: the cart."""
    path = "/checkout"

    def __init__(self, page):
        super().__init__(page)
        self.titles = page.get_by_test_id("product-title")
        self.quantity = page.get_by_test_id("product-quantity")
        self.line_price = page.get_by_test_id("line-price").first
        self.remove_button = page.locator("a.btn-danger")
        self.proceed = page.get_by_test_id("proceed-1")

    def set_quantity(self, value):
        self.quantity.first.fill(str(value))
        self.quantity.first.press("Tab")

    def remove_first_item(self):
        self.remove_button.first.click()
