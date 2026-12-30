
products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mouse", "price": 500},
    3: {"name": "Keyboard", "price": 1200}
}

cart = []


# Display available products
def show_products():
    print("\nWelcome to Ravi's Online Store")
    print("--------------------------------")

    for product_id, details in products.items():
        print(
            product_id,
            details["name"],
            "- Rs.",
            details["price"]
        )


# Add products to shopping cart
def add_to_cart():

    # Validate product ID
    while True:
        try:
            product_id = int(input("\nEnter product ID: "))

            if product_id in products:
                break
            else:
                print("Invalid product ID. Please try again.")

        except ValueError:
            print("Please enter a valid number.")

    # Validate quantity
    while True:
        try:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                break
            else:
                print("Quantity must be greater than zero.")

        except ValueError:
            print("Please enter a valid quantity.")

    # Add product to cart
    cart.append({
        "name": products[product_id]["name"],
        "price": products[product_id]["price"],
        "quantity": quantity
    })

    print("Product added to cart successfully!")


# Calculate total amount
def calculate_total():
    total = 0

    for item in cart:
        subtotal = item["price"] * item["quantity"]
        total = total + subtotal

    return total


# Display shopping cart
def show_cart():
    print("\n========== YOUR SHOPPING CART ==========")

    for item in cart:
        subtotal = item["price"] * item["quantity"]

        print("Product:", item["name"])
        print("Price: Rs.", item["price"])
        print("Quantity:", item["quantity"])
        print("Subtotal: Rs.", subtotal)
        print("---------------------------------------")

    calculate_total()


# Main application
def main():
    while True:
        show_products()
        add_to_cart()

        choice = input(
            "\nDo you want to add another product? (yes/no): "
        )

        if choice.lower() != "yes":
            break

    show_cart()


if __name__ == "__main__":
    main()