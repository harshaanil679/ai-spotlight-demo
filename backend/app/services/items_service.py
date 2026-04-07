_store = [
    {"id": 1, "name": "Widget", "price": 9.99},
    {"id": 2, "name": "Gadget", "price": 24.99},
    {"id": 3, "name": "Doohickey", "price": 4.49},
]

_next_id = 4


def get_items():
    return list(_store)


def create_item(name: str, price: float):
    global _next_id
    if not name.strip():
        raise ValueError("name must not be blank")
    if price <= 0:
        raise ValueError("price must be positive")
    item = {"id": _next_id, "name": name, "price": price}
    _store.append(item)
    _next_id += 1
    return item
