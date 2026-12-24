ALLOWED_STATUSES = {"paid", "pending", "shipped", "cancelled"}

def validate_order(order):
    """Return a cleaned copy of order, or raise ValueError or KeyError if it is bad."""
    ## quantity validation
    try:
        quantity = int(order["quantity"])
    except ValueError:
        raise ValueError(f"quantity must be a whole number, got '{order['quantity']}'") ##raise error
    if quantity <= 0:
        raise ValueError(f"quantity must be greater than 0, got {quantity}") ##raise error
    
    ## price validation
    try:
        price = float(order["price"]) 
    except ValueError:
        raise ValueError(f"price must be a number, got '{order['price']}'") ##raise error
    if price <= 0:
        raise ValueError(f"price must be greater than 0, got {price}") ##raise error
    
    ## status validation
    status = order["status"].strip().lower()   
    if status not in ALLOWED_STATUSES:
        raise ValueError(f"status is not allowed, got '{status}'") ##raise error


    ## Return the validated order with total calculation
    return {
        "order_id": order["order_id"],
        "quantity": quantity,
        "price": price,
        "status": status,
        "total": round(quantity * price, 2),
    }
    
def summarize(valid_orders):
    """Return (paid_revenue, status_counts) for the cleaned orders."""
    paid_revenue = 0.0
    status_counts = {}
    
    for order in valid_orders:
        status = order["status"]
        
        status_counts[status] = status_counts.get(status, 0) + 1

        if status == "paid":
            paid_revenue += order["total"]
    return round(paid_revenue, 2), status_counts

def classify_order(total):
    """Return the order size: large, medium or small."""
    if total >= 500:
        return "large"
    elif total >= 200:
        return "medium"
    else:
        return "small"
