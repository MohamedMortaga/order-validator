"""Known-case checks for validator.py. Every line should print True."""

import validator

# By hand: 2 x 150.0 = 300.0
good_order = {"order_id": "T001", "quantity": "2", "price": "150.0", "status": "paid"}
print(validator.validate_order(good_order)["total"] == 300.0)

# By hand: 500 >= 500, so the order is large
print(validator.classify_order(500) == "large")

# By hand: 499.99 < 500 but 499.99 >= 200, so the order is medium
print(validator.classify_order(499.99) == "medium")

# By hand: 0 is not greater than 0, so ValueError must be raised
zero_order = {"order_id": "T002", "quantity": "0", "price": "40", "status": "paid"}
try:
    validator.validate_order(zero_order)
    print(False)
except ValueError:
    print(True)

# By hand: no orders means revenue 0.0 and nothing to count
print(validator.summarize([]) == (0.0, {}))

# By hand: 200 >= 200, so the order is medium
print(validator.classify_order(200) == "medium")

# By hand: 199.99 < 200, so the order is small
print(validator.classify_order(199.99) == "small")
