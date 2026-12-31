import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from utils.data_loader import cases


@pytest.mark.functional
@pytest.mark.parametrize("case", cases("search_terms.json"))
def test_search_shows_matching_products(page, case):
    home = HomePage(page).open()
    home.search(case["term"])
    expect(home.search_caption).to_be_visible()
    expect(home.product_names.first).to_contain_text(re.compile(case["term"], re.I))


@pytest.mark.negative
def test_search_without_matches(page):
    home = HomePage(page).open()
    home.search("zzzz-no-such-product")
    expect(home.no_results).to_be_visible()
