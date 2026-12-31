import pytest
from playwright.sync_api import expect

from pages.product_page import ProductPage


@pytest.mark.functional
@pytest.mark.smoke
def test_add_product_to_cart(page, product):
    product_page = ProductPage(page, product["id"]).open()
    expect(product_page.name).to_have_text(product["name"])
    product_page.add_to_cart()
    expect(product_page.cart_count).to_have_text("1")
