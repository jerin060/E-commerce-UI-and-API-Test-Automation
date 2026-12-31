import pytest

from utils.data import new_customer
from utils.data_loader import cases


@pytest.mark.functional
@pytest.mark.smoke
def test_register_login_and_read_profile(api, customer):
    res = api.get("/users/me", headers=customer["headers"])
    assert res.status == 200
    assert res.json()["email"] == customer["email"]
    assert "password" not in res.json()


@pytest.mark.negative
def test_duplicate_email_is_rejected(api, customer):
    user = new_customer()
    user["email"] = customer["email"]
    assert api.post("/users/register", data=user).status == 409


@pytest.mark.negative
@pytest.mark.parametrize("case", cases("invalid_registrations.json"))
def test_invalid_registration_is_rejected(api, case):
    user = new_customer()
    user[case["field"]] = case["value"]
    res = api.post("/users/register", data=user)
    assert res.status == 422, res.text()
    assert case["field"] in res.text()


@pytest.mark.security
def test_wrong_password_is_rejected(api, customer):
    res = api.post("/users/login", data={"email": customer["email"], "password": "Wrong!123"})
    assert res.status == 401


@pytest.mark.security
def test_account_locks_after_three_failures(api, customer):
    for _ in range(3):
        api.post("/users/login", data={"email": customer["email"], "password": "Wrong!123"})
    res = api.post("/users/login", data={"email": customer["email"], "password": customer["password"]})
    assert res.status == 423


@pytest.mark.security
@pytest.mark.parametrize("headers", [{}, {"Authorization": "Bearer not-a-token"}], ids=["missing", "invalid"])
def test_profile_requires_valid_token(api, headers):
    assert api.get("/users/me", headers=headers).status == 401


@pytest.mark.security
def test_customer_cannot_list_all_users(api, customer):
    assert api.get("/users", headers=customer["headers"]).status == 403


@pytest.mark.security
def test_customer_cannot_read_another_profile(api, customer, other_customer):
    res = api.get(f"/users/{other_customer['id']}", headers=customer["headers"])
    assert res.status in (403, 404), res.text()
    assert other_customer["email"] not in res.text()
