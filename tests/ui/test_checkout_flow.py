import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.product_page import ProductPage


def go_to_payment(page, product):
    product_page = ProductPage(page, product["id"]).open()
    product_page.add_to_cart()
    expect(product_page.cart_count).to_have_text("1")
    CartPage(page).open().proceed.click()
    checkout = CheckoutPage(page)
    checkout.proceed_signed_in.click()
    checkout.fill_address()
    return checkout


@pytest.mark.e2e
def test_place_order_with_cash_on_delivery(logged_in_page, product):
    checkout = go_to_payment(logged_in_page, product)
    checkout.pay("cash-on-delivery")
    expect(checkout.confirmation).to_contain_text("INV-")


@pytest.mark.negative
def test_confirm_disabled_without_payment_method(logged_in_page, product):
    checkout = go_to_payment(logged_in_page, product)
    expect(checkout.finish).to_be_disabled()


@pytest.mark.negative
def test_bank_transfer_rejects_letters_in_account_number(logged_in_page, product):
    checkout = go_to_payment(logged_in_page, product)
    checkout.payment_method.select_option("bank-transfer")
    checkout.bank_name.fill("Test Bank")
    checkout.account_name.fill("Test Customer")
    checkout.account_number.fill("ABC123")
    expect(checkout.finish).to_be_disabled()


@pytest.mark.negative
def test_empty_guest_form_shows_error(cart_page):
    cart_page.proceed.click()
    checkout = CheckoutPage(cart_page.page)
    checkout.submit_empty_guest_form()
    expect(checkout.guest_email_error).to_be_visible()
