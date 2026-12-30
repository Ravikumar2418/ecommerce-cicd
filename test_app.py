from app import products, cart, calculate_total


def test_products_exist():
    assert len(products) == 3


def test_laptop_price():
    assert products[1]["price"] == 50000


def test_mouse_price():
    assert products[2]["price"] == 500


def test_keyboard_price():
    assert products[3]["price"] == 1200
def test_empty_cart_total():
    cart.clear()

    assert calculate_total() == 0


def test_cart_total():
    cart.clear()

    cart.append({
        "name": "Mouse",
        "price": 500,
        "quantity": 3
    })

    cart.append({
        "name": "Keyboard",
        "price": 1200,
        "quantity": 2
    })

    assert calculate_total() == 3900

    cart.clear() 