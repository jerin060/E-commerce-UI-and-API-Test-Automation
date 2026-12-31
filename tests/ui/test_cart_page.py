import pytest
from playwright.sync_api import expect


@pytest.mark.functional
def test_cart_shows_added_product(cart_page, product):
    expect(cart_page.titles.first).to_contain_text(product["name"])
    expect(cart_page.quantity.first).to_have_value("1")


@pytest.mark.functional
def test_change_quantity_updates_line_total(cart_page, product):
    cart_page.set_quantity(3)
    expect(cart_page.line_price).to_have_text(f"${product['price'] * 3:,.2f}")


@pytest.mark.functional
def test_remove_product_empties_cart(cart_page):
    cart_page.remove_first_item()
    expect(cart_page.titles).to_have_count(0)
    expect(cart_page.proceed).to_be_hidden()
