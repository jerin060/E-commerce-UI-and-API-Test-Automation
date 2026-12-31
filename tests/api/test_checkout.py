import pytest


def order(cart_id):
    return {
        "payment_method": "cash-on-delivery",
        "payment_details": {},
        "billing_street": "Test street 1",
        "billing_city": "Dhaka",
        "billing_state": "Dhaka",
        "billing_country": "Bangladesh",
        # No postal code: the shop only cross-checks city and state when one is sent.
        "cart_id": cart_id,
    }


def filled_cart(api, cart_id, product):
    res = api.post(f"/carts/{cart_id}", data={"product_id": product["id"], "quantity": 1})
    assert res.status == 200, res.text()
    return cart_id


@pytest.mark.e2e
@pytest.mark.smoke
def test_logged_in_customer_can_place_order(api, customer, cart_id, product):
    filled_cart(api, cart_id, product)
    res = api.post("/invoices", data=order(cart_id), headers=customer["headers"])
    assert res.status == 201, res.text()
    assert res.json()["invoice_number"].startswith("INV-")


@pytest.mark.security
def test_checkout_requires_login(api, cart_id, product):
    filled_cart(api, cart_id, product)
    assert api.post("/invoices", data=order(cart_id)).status == 401


@pytest.mark.security
def test_customer_cannot_read_another_invoice(api, customer, other_customer, cart_id, product):
    filled_cart(api, cart_id, product)
    created = api.post("/invoices", data=order(cart_id), headers=customer["headers"])
    assert created.status == 201, created.text()
    res = api.get(f"/invoices/{created.json()['id']}", headers=other_customer["headers"])
    assert res.status in (403, 404), res.text()


@pytest.mark.negative
def test_order_without_billing_street_is_rejected(api, customer, cart_id, product):
    filled_cart(api, cart_id, product)
    body = order(cart_id)
    del body["billing_street"]
    res = api.post("/invoices", data=body, headers=customer["headers"])
    assert res.status == 422, res.text()
