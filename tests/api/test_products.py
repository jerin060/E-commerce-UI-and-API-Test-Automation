import pytest
from jsonschema import validate

from utils.schemas import PRODUCT, PRODUCT_PAGE


@pytest.mark.functional
@pytest.mark.smoke
def test_product_list_matches_contract(api):
    res = api.get("/products")
    assert res.status == 200
    validate(res.json(), PRODUCT_PAGE)


@pytest.mark.functional
def test_product_details(api, product):
    res = api.get(f"/products/{product['id']}")
    assert res.status == 200
    validate(res.json(), PRODUCT)
    assert res.json()["id"] == product["id"]


@pytest.mark.functional
def test_search_returns_matching_products(api):
    res = api.get("/products/search", params={"q": "pliers"})
    assert res.status == 200
    names = [p["name"].lower() for p in res.json()["data"]]
    assert names and all("pliers" in name for name in names)


@pytest.mark.negative
def test_unknown_product_returns_404(api):
    assert api.get("/products/does-not-exist").status == 404
