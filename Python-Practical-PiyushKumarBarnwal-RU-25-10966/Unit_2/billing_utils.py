"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.1 - Modular Retail Inventory & Billing System (Helper Module)
"""

from datetime import datetime
import math

GST_RATE = 0.18  # 18% GST


def create_default_inventory() -> dict[str, dict]:
    """Return sample store inventory as a nested dictionary."""
    return {
        "P101": {"name": "Wireless Mouse", "price": 750.0, "stock": 20, "category": "Electronics"},
        "P102": {"name": "Mechanical Keyboard", "price": 2400.0, "stock": 12, "category": "Electronics"},
        "P103": {"name": "Cotton T-Shirt", "price": 599.0, "stock": 30, "category": "Apparel"},
        "P104": {"name": "Running Shoes", "price": 2999.0, "stock": 10, "category": "Footwear"},
        "P105": {"name": "Notebook Pack (5)", "price": 250.0, "stock": 40, "category": "Stationery"},
        "P106": {"name": "Stainless Bottle", "price": 450.0, "stock": 25, "category": "Lifestyle"},
    }


def get_promotional_categories() -> set[str]:
    """Return the set of currently promoted categories."""
    return {"Electronics", "Footwear", "Fitness"}


def display_inventory(inventory: dict[str, dict]) -> None:
    """Display the current store inventory table."""
    print("\n" + "-" * 72)
    print(f"{'Code':<8} {'Item Name':<24} {'Category':<15} {'Price (Rs.)':>11} {'Stock':>8}")
    print("-" * 72)
    for code, details in inventory.items():
        print(
            f"{code:<8} {details['name']:<24} {details['category']:<15} "
            f"{details['price']:>11.2f} {details['stock']:>8}"
        )
    print("-" * 72)


def add_to_cart(
    inventory: dict[str, dict], cart: list[dict], code: str, quantity: int
) -> tuple[bool, str]:
    """Validate and add an item to the cart list while reducing stock."""
    code = code.strip().upper()
    if code not in inventory:
        return False, f"Product code '{code}' not found."
    if quantity <= 0:
        return False, "Quantity must be greater than zero."

    item = inventory[code]
    if quantity > item["stock"]:
        return False, f"Insufficient stock for {item['name']} (available: {item['stock']})."

    item["stock"] -= quantity
    cart.append(
        {
            "code": code,
            "name": item["name"],
            "category": item["category"],
            "price": item["price"],
            "quantity": quantity,
            "line_total": round(item["price"] * quantity, 2),
        }
    )
    return True, f"Added {quantity} x {item['name']} to cart."


def analyze_categories(cart: list[dict], promo_categories: set[str]) -> dict[str, set[str]]:
    """Use set operations to compare purchased categories with promotional categories."""
    purchased = {entry["category"] for entry in cart}
    return {
        "purchased": purchased,
        "promotional": promo_categories,
        "promo_matched": purchased & promo_categories,
        "non_promo": purchased - promo_categories,
        "missed_promo": promo_categories - purchased,
        "all_categories": purchased | promo_categories,
    }


def calculate_discount_rate(subtotal: float) -> float:
    """Compute tiered discount rate based on cart subtotal."""
    if subtotal >= 5000:
        return 0.15  # 15% off
    if subtotal >= 2500:
        return 0.10  # 10% off
    if subtotal >= 1000:
        return 0.05  # 5% off
    return 0.0


def compute_bill(cart: list[dict], gst_rate: float = GST_RATE) -> dict[str, float]:
    """Calculate subtotal, tiered discount, GST, exact total, and rounded payable amount."""
    subtotal = math.fsum(entry["line_total"] for entry in cart)
    discount_rate = calculate_discount_rate(subtotal)
    discount_amount = round(subtotal * discount_rate, 2)
    taxable_amount = round(subtotal - discount_amount, 2)
    gst_amount = round(taxable_amount * gst_rate, 2)
    grand_total = round(taxable_amount + gst_amount, 2)
    payable_rounded = math.ceil(grand_total)
    return {
        "subtotal": round(subtotal, 2),
        "discount_rate": discount_rate,
        "discount_amount": discount_amount,
        "taxable_amount": taxable_amount,
        "gst_rate": gst_rate,
        "gst_amount": gst_amount,
        "grand_total": grand_total,
        "payable_rounded": float(payable_rounded),
    }


def print_invoice(cart: list[dict], bill: dict[str, float], cat_report: dict[str, set[str]]) -> None:
    """Print a formatted timestamped retail invoice."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    invoice_id = f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}"

    print("\n" + "=" * 72)
    print("                     RETAIL TAX INVOICE")
    print("=" * 72)
    print(f"Invoice No. : {invoice_id}")
    print(f"Date & Time : {timestamp}")
    print("-" * 72)
    print(f"{'Code':<8} {'Item Name':<24} {'Qty':>5} {'Rate':>10} {'Amount':>12}")
    print("-" * 72)
    for entry in cart:
        print(
            f"{entry['code']:<8} {entry['name']:<24} {entry['quantity']:>5} "
            f"{entry['price']:>10.2f} {entry['line_total']:>12.2f}"
        )
    print("-" * 72)
    print(f"{'Subtotal':<49} : Rs. {bill['subtotal']:>10.2f}")
    print(
        f"{'Tiered Discount (' + str(int(bill['discount_rate'] * 100)) + '%)':<49} "
        f": -Rs. {bill['discount_amount']:>9.2f}"
    )
    print(f"{'Taxable Amount':<49} : Rs. {bill['taxable_amount']:>10.2f}")
    print(
        f"{'GST (' + str(int(bill['gst_rate'] * 100)) + '%)':<49} "
        f": Rs. {bill['gst_amount']:>10.2f}"
    )
    print(f"{'Grand Total':<49} : Rs. {bill['grand_total']:>10.2f}")
    print(f"{'Payable Amount (Rounded Up via math.ceil)':<49} : Rs. {bill['payable_rounded']:>10.2f}")
    print("=" * 72)
    print("Category Set Analysis:")
    print(f"  Purchased Categories       : {sorted(cat_report['purchased'])}")
    print(f"  Promotional Categories     : {sorted(cat_report['promotional'])}")
    print(f"  Matched Promo (Intersect)  : {sorted(cat_report['promo_matched'])}")
    print(f"  Non-Promo Purchased (Diff) : {sorted(cat_report['non_promo'])}")
    print(f"  Missed Promo (Diff)        : {sorted(cat_report['missed_promo'])}")
    print("=" * 72)
