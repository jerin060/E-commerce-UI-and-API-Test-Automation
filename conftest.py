import re

import pytest
from playwright.sync_api import expect

from config import API_URL, UI_URL
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from utils.data import new_customer

JSON_HEADERS = {"Accept": "application/json"}


@pytest.fixture(scope="session")
def base_url():
    return UI_URL


@pytest.fixture(scope="session", autouse=True)
def test_id_attribute(playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def api(playwright):
    context = playwright.request.new_context(base_url=API_URL, extra_http_headers=JSON_HEADERS)
    yield context
    context.dispose()


def register_and_login(api):
    user = new_customer()
    created = api.post("/users/register", data=user)
    assert created.status == 201, created.text()
    login = api.post("/users/login", data={"email": user["email"], "password": user["password"]})
    assert login.status == 200, login.text()
    user["id"] = created.json()["id"]
    user["headers"] = {"Authorization": f"Bearer {login.json()['access_token']}"}
    return user


@pytest.fixture
def customer(api):
    return register_and_login(api)


@pytest.fixture
def other_customer(api):
    return register_and_login(api)


@pytest.fixture(scope="session")
def product(api):
    res = api.get("/products")
    assert res.status == 200, res.text()
    # Skip out-of-stock items and Thor Hammer, which has a one-per-cart rule.
    return next(
        p for p in res.json()["data"]
        if p.get("in_stock", True) and p["name"] != "Thor Hammer"
    )


@pytest.fixture
def cart_id(api):
    res = api.post("/carts", data={})
    assert res.status == 201, res.text()
    return res.json()["id"]


@pytest.fixture
def logged_in_page(page, customer):
    login_page = LoginPage(page).open()
    login_page.login(customer["email"], customer["password"])
    expect(page).to_have_url(re.compile("/account"))
    return page


@pytest.fixture
def cart_page(page, product):
    """A browser with one product already in the cart, opened at checkout."""
    product_page = ProductPage(page, product["id"]).open()
    product_page.add_to_cart()
    expect(product_page.cart_count).to_have_text("1")
    return CartPage(page).open()


def pytest_collection_modifyitems(items):
    """Mark every test as api or ui from its folder, and as regression."""
    for item in items:
        level = "ui" if "ui" in item.path.parts else "api"
        item.add_marker(level)
        item.add_marker("regression")
