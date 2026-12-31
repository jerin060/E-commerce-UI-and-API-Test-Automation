import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_loader import cases


@pytest.mark.functional
@pytest.mark.smoke
def test_customer_can_log_in(page, customer):
    login_page = LoginPage(page).open()
    login_page.login(customer["email"], customer["password"])
    expect(page).to_have_url(re.compile("/account"))


@pytest.mark.negative
@pytest.mark.parametrize("case", cases("invalid_logins.json"))
def test_invalid_login_shows_error(page, customer, case):
    email = case["email"].replace("{registered}", customer["email"])
    login_page = LoginPage(page).open()
    login_page.login(email, case["password"])
    expect(getattr(login_page, case["error"])).to_be_visible()
    expect(page).to_have_url(re.compile("/auth/login"))
