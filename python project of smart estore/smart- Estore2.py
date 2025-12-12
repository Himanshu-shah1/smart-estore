import os

# ---------- Product Data ----------
products = {
    1: {"name": "iPhone 16", "price": 85000, "model": "!!6 pro"},
    2: {"name": "TV 16", "price": 50000, "model": "!!6"},
    3: {"name": "Headphone 16", "price": 5000, "model": "!!new"},
    4: {"name": "Camera 16", "price": 95000, "model": "!!latest"},
    5: {"name": "Laptop", "price": 75000, "model": "!!pavilion"},
}

cart = []  # Cart storage
GST_RATE = 18  # GST percentage

# ---------- Functions ----------

def view_products():
    """Displays available products."""
    print("\n---------- Available Products ----------")
    for id, details in products.items():
        print(f"{id}) {details['name']} - Price: ₹{details['price']} - Model: {details['model']}")

def add_to_cart(product_id):
    """Adds a product to the cart."""
    if product_id in products:
        cart.append(products[product_id])
        print(f"Added {products[product_id]['name']} to cart.")
    else:
        print("Invalid product ID.")

def view_cart():
    """Displays items in the cart."""
    if not cart:
        print("Your cart is empty.")
    else:
        print("\n---------- Your Cart ----------")
        for i, item in enumerate(cart, start=1):
            print(f"{i}) {item['name']} - Price: ₹{item['price']}")

def remove_from_cart(index):
    """Removes a product from the cart by index."""
    if 0 <= index < len(cart):
        removed_item = cart.pop(index)
        print(f"Removed {removed_item['name']} from cart.")
    else:
        print("Invalid item number.")

def clear_cart():
    """Clears the cart."""
    cart.clear()
    print("Your cart has been cleared.")

def calculate_gst(price):
    """Calculates GST and total price after tax."""
    gst_amount = (price * GST_RATE) / 100
    return gst_amount, price + gst_amount

def generate_bill():
    """Generates the final bill and saves it to a text file."""
    if not cart:
        print("Cart is empty. Cannot generate bill.")
        return

    bill_text = "\n---------- BILL ----------\n"
    total_amount = 0
    total_gst = 0

    for item in cart:
        gst_amount, final_price = calculate_gst(item['price'])
        total_gst += gst_amount
        total_amount += final_price
        bill_text += f"{item['name']} - Price: ₹{item['price']} | GST: ₹{gst_amount:.2f} | Final Price: ₹{final_price:.2f}\n"

    bill_text += f"\nTotal GST: ₹{total_gst:.2f}\n"
    bill_text += f"Grand Total: ₹{total_amount:.2f}\n"
    bill_text += "----------------------------"

    print(bill_text)

    # Save bill to a text file
    os.makedirs("output", exist_ok=True)
    with open("output/bill.txt", "w") as file:
        file.write(bill_text)

    print("\nBill saved as 'output/bill.txt'")

# ---------- Main Menu ----------

def main():
    while True:
        print("\n------ MENU --------")
        print("1) View Products")
        print("2) Add to Cart")
        print("3) View Cart")
        print("4) Remove from Cart")
        print("5) Generate Bill")
        print("6) Clear Cart")
        print("7) Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_products()
        elif choice == "2":
            product_id = int(input("Enter product ID to add to cart: "))
            add_to_cart(product_id)
        elif choice == "3":
            view_cart()
        elif choice == "4":
            view_cart()
            index = int(input("Enter the item number to remove: ")) - 1
            remove_from_cart(index)
        elif choice == "5":
            generate_bill()
        elif choice == "6":
            clear_cart()
        elif choice == "7":
            print("Thank you for shopping! Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
