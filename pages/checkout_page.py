from playwright.sync_api import expect

from pages.base_page import BasePage

from config import API_URL


class CheckoutPage(BasePage):
    """Steps 2 to 4 of checkout: sign in, billing address, payment."""
    path = "/checkout"

    def __init__(self, page):
        super().__init__(page)
        self.proceed_signed_in = page.get_by_test_id("proceed-2")
        self.guest_tab = page.locator('a[href="#guest-tab"]')
        self.guest_submit = page.get_by_test_id("guest-submit")
        self.guest_email_error = page.get_by_test_id("guest-email-error")
        self.country = page.get_by_test_id("country")
        self.postal_code = page.get_by_test_id("postal_code")
        self.house_number = page.get_by_test_id("house_number")
        self.street = page.get_by_test_id("street")
        self.city = page.get_by_test_id("city")
        self.state = page.get_by_test_id("state")
        self.proceed_address = page.get_by_test_id("proceed-3")
        self.payment_method = page.get_by_test_id("payment-method")
        self.bank_name = page.get_by_test_id("bank_name")
        self.account_name = page.get_by_test_id("account_name")
        self.account_number = page.get_by_test_id("account_number")
        self.finish = page.get_by_test_id("finish")
        self.payment_success = page.get_by_test_id("payment-success-message")
        self.confirmation = page.locator("#order-confirmation")

    def fill_address(self, country_code="BD", postal_code="1207", house_number="1"):
        # Wait for the saved profile address, so it cannot overwrite our input.
        expect(self.street).not_to_have_value("")

        response = self.page.request.get(
            f"{API_URL}/postcode-lookup",
            params={"country": country_code, "postcode": postal_code, "house_number": house_number},
        )
        assert response.ok, response.text()
        found = response.json()
        address = {
            "street": found.get("street") or "Test street 1",
            "city": found.get("city") or "Dhaka",
            "state": found.get("state") or "Dhaka",
        }
        # The page's own lookup now gets the same answer at once.
        self.page.route(
            "**/postcode-lookup*",
            lambda route: route.fulfill(json=address, headers={"Access-Control-Allow-Origin": "*"}),
        )

        self.country.select_option(country_code)
        self.postal_code.fill(postal_code)
        self.house_number.fill(house_number)
        self.street.fill(address["street"])
        self.city.fill(address["city"])
        self.state.fill(address["state"])
        expect(self.proceed_address).to_be_enabled()
        self.proceed_address.click()

    def pay(self, method):
        self.payment_method.select_option(method)
        self.finish.click()                      # checks the payment
        expect(self.payment_success).to_be_visible()
        self.finish.click()                      # places the order

    def submit_empty_guest_form(self):
        self.guest_tab.click()
        self.guest_submit.click()
