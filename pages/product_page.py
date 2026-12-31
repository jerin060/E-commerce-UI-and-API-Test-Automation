from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page, product_id):
        super().__init__(page)
        self.path = f"/product/{product_id}"
        self.name = page.get_by_test_id("product-name")
        self.add_button = page.get_by_test_id("add-to-cart")
        self.cart_count = page.get_by_test_id("cart-quantity")

    def add_to_cart(self):
        self.add_button.click()
