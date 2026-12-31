import re
import pytest

from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.functional
def test_open_product_from_home(page, product):
    HomePage(page).open().open_product(product["id"])
    expect(page).to_have_url(re.compile(f"/product/{product['id']}"))
    expect(ProductPage(page, product["id"]).name).to_have_text(product["name"])
