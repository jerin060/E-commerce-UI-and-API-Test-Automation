import secrets
import uuid


def new_customer():
    """A unique customer per test, so runs never depend on shared accounts."""
    return {
        "first_name": "Test",
        "last_name": "Customer",
        "email": f"qa_{uuid.uuid4().hex[:12]}@example.com",
        # Random, because the API rejects passwords found in known leaks.
        "password": f"Qa!7{secrets.token_urlsafe(12)}",
        "dob": "1995-05-05",
        "phone": "0123456789",
        "address": {
            "street": "Test street 1",
            "city": "Dhaka",
            "state": "Dhaka",
            "country": "Bangladesh",
            "postal_code": "1207",
        },
    }
