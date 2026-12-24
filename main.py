import validator

orders = [ 
    {"order_id": "B001", "quantity": "2", "price": "150.0","status": "paid"},       ## pass
    {"order_id": "B002", "quantity": "1", "price": "99.5", "status": "Paid "},      ## pass
    {"order_id": "B003","quantity": "0", "price": "40", "status": "pending"},       ## fail: quantity is 0
    {"order_id": "B004", "quantity": "three", "price": "20","status": "paid"},      ## fail: quantity is not a number
    {"order_id": "B005", "quantity": "4", "price": "25", "status": "shipped"},      ## pass
    {"order_id": "B006","quantity": "2", "status": "paid"},                         ## fail: price is missing
    {"order_id": "B007", "quantity": "5", "price": "-10", "status": "pending"},     ## fail: price is negative
    {"order_id": "B008", "quantity": "3", "price": "80", "status": "refunded"},     ## fail: status is not allowed
    {"order_id": "B009", "quantity": "1","price": "500", "status": "PENDING"},      ## pass
    {"order_id": "B010", "quantity": "10", "price": "12.5", "status":"cancelled"},  ## pass
]

def main():
    """Validate every order, then print the report."""
    valid_orders = []
    rejected_orders = []

    for order in orders:
        try:
            valid = validator.validate_order(order)
        except ValueError as error: ##error catched from validator.py
            rejected_orders.append((order["order_id"], str(error)))
        except KeyError as error: ##error catched from validator.py
            rejected_orders.append((order["order_id"], f"missing field {error}"))
        else:
            valid_orders.append(valid)

    paid_revenue, status_counts = validator.summarize(valid_orders)

    size_counts = {}
    for order in valid_orders:
        size = validator.classify_order(order["total"])
        size_counts[size] = size_counts.get(size, 0) + 1

    print("Nile Gadgets - Order Report")
    print(f"Orders checked: {len(orders)}")
    print(f"Valid orders: {len(valid_orders)}")
    print(f"Rejected orders: {len(rejected_orders)}")
    print(f"Paid revenue: {paid_revenue}")

    print("Valid orders per status:")
    for status, count in status_counts.items():
        print(f"  {status}: {count}")

    print("Valid orders per size:")
    for size in ("large", "medium", "small"):
        print(f"  {size}: {size_counts.get(size, 0)}")

    print("Rejected:")
    for order_id, reason in rejected_orders:
        print(f"  {order_id}: {reason}")


if __name__ == "__main__":
    main()
