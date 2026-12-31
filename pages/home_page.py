from pages.base_page import BasePage


class HomePage(BasePage):
    path = "/"

    def __init__(self, page):
        super().__init__(page)
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.search_caption = page.get_by_test_id("search-caption")
        self.product_names = page.get_by_test_id("product-name")
        self.no_results = page.get_by_test_id("no-results")

    def search(self, term):
        self.search_input.fill(term)
        self.search_button.click()

    def open_product(self, product_id):
        self.page.get_by_test_id(f"product-{product_id}").click()
