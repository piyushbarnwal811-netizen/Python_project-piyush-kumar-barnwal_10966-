"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.1 - Modular Retail Inventory & Billing System (Driver Script)
"""

from datetime import datetime
import math

import billing_utils


def main() -> None:
    """Interactive driver for the retail inventory and billing system."""
    inventory = billing_utils.create_default_inventory()
    promo_categories = billing_utils.get_promotional_categories()
    cart: list[dict] = []

    print("=" * 72)
    print("       MODULAR RETAIL INVENTORY & BILLING SYSTEM (Q2.1)")
    print(f"       Session Started: {datetime.now().strftime('%d %b %Y, %I:%M %p')}")
    print("=" * 72)

    while True:
        print("\nMenu:")
        print("1. View Store Inventory")
        print("2. Add Item to Cart")
        print("3. View Current Cart")
        print("4. Generate Invoice & Checkout")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            billing_utils.display_inventory(inventory)

        elif choice == "2":
            billing_utils.display_inventory(inventory)
            code = input("Enter product code to add: ").strip()
            raw_qty = input("Enter quantity: ").strip()
            try:
                qty = int(raw_qty)
            except ValueError:
                print("Invalid quantity! Please enter a whole number.")
                continue
            success, message = billing_utils.add_to_cart(inventory, cart, code, qty)
            print(message)

        elif choice == "3":
            if not cart:
                print("\nYour cart is currently empty.")
            else:
                print("\nCurrent Cart Items:")
                running_total = math.fsum(entry["line_total"] for entry in cart)
                for idx, entry in enumerate(cart, start=1):
                    print(
                        f"  {idx}. {entry['name']} ({entry['code']}) - "
                        f"{entry['quantity']} x Rs. {entry['price']:.2f} = Rs. {entry['line_total']:.2f}"
                    )
                print(f"Current Subtotal: Rs. {running_total:.2f}")

        elif choice == "4":
            if not cart:
                print("\nCannot generate invoice: cart is empty.")
                continue
            bill = billing_utils.compute_bill(cart)
            cat_report = billing_utils.analyze_categories(cart, promo_categories)
            billing_utils.print_invoice(cart, bill, cat_report)
            cart.clear()

        elif choice == "5":
            print("\nExiting Retail Billing System. Have a great day!")
            break

        else:
            print("Invalid choice! Please select a number between 1 and 5.")


if __name__ == "__main__":
    main()
