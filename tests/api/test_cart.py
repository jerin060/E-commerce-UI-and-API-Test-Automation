import pytest

from utils.data_loader import cases


def add(api, cart_id, product_id, quantity):
    return api.post(f"/carts/{cart_id}", data={"product_id": product_id, "quantity": quantity})


def items(api, cart_id):
    res = api.get(f"/carts/{cart_id}")
    assert res.status == 200, res.text()
    return res.json()["cart_items"]


@pytest.mark.functional
@pytest.mark.smoke
def test_add_item(api, cart_id, product):
    assert add(api, cart_id, product["id"], 2).status == 200
    [item] = items(api, cart_id)
    assert (item["product_id"], item["quantity"]) == (product["id"], 2)


@pytest.mark.functional
def test_adding_same_item_increases_quantity(api, cart_id, product):
    for quantity in (1, 2):
        assert add(api, cart_id, product["id"], quantity).status == 200
    assert items(api, cart_id)[0]["quantity"] == 3


@pytest.mark.functional
def test_update_quantity(api, cart_id, product):
    assert add(api, cart_id, product["id"], 1).status == 200
    res = api.put(f"/carts/{cart_id}/product/quantity", data={"product_id": product["id"], "quantity": 5})
    assert res.status == 200
    assert items(api, cart_id)[0]["quantity"] == 5


@pytest.mark.functional
def test_remove_item(api, cart_id, product):
    assert add(api, cart_id, product["id"], 1).status == 200
    assert api.delete(f"/carts/{cart_id}/product/{product['id']}").status == 204
    assert items(api, cart_id) == []


@pytest.mark.boundary
@pytest.mark.parametrize("case", cases("invalid_quantities.json"))
def test_quantity_outside_1_to_99_is_rejected(api, cart_id, product, case):
    assert add(api, cart_id, product["id"], case["quantity"]).status == 422
    assert items(api, cart_id) == []


@pytest.mark.negative
def test_add_unknown_product_is_rejected(api, cart_id):
    assert add(api, cart_id, "does-not-exist", 1).status == 422
