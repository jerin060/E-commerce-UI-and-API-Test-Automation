PRODUCT = {
    "type": "object",
    "required": ["id", "name", "price"],
    "properties": {
        "id": {"type": "string"},
        "name": {"type": "string", "minLength": 1},
        "price": {"type": "number", "exclusiveMinimum": 0},
    },
}

PRODUCT_PAGE = {
    "type": "object",
    "required": ["current_page", "data", "total"],
    "properties": {"data": {"type": "array", "minItems": 1, "items": PRODUCT}},
}
