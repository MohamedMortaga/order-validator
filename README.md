# Order Validator

A small Python tool that checks Nile Gadgets orders against clear rules, rejects bad orders with a readable reason and prints a summary report.

## How to run

You only need Python 3. From the project folder:

```
python main.py
```

To run the known-case checks (every line should print `True`):

```
python checks.py
```

## Expected output

Output of `python main.py`:

```
Nile Gadgets - Order Report
Orders checked: 10
Valid orders: 5
Rejected orders: 5
Paid revenue: 399.5
Valid orders per status:
  paid: 2
  shipped: 1
  pending: 1
  cancelled: 1
Valid orders per size:
  large: 1
  medium: 1
  small: 3
Rejected:
  B003: quantity must be greater than 0, got 0
  B004: quantity must be a whole number, got 'three'
  B006: missing field 'price'
  B007: price must be greater than 0, got -10.0
  B008: status is not allowed, got 'refunded'
```

## Files

- `validator.py`: the business rules (`validate_order`, `classify_order` and `summarize`).
- `main.py`: the 10 sample orders, the error handling and the printed report.
- `checks.py`: checks that compare the functions with results worked out by hand.
- `README.md`: this guide.
- `.gitignore`: keeps generated and private files out of Git.

## Debugging note

While building `validate_order`, running `main.py` stopped with `AttributeError: 'function' object has no attribute 'validate_order'`. I read the traceback from the bottom up, and it pointed to the line `return validator.validate_order(order)` inside `validator.py`. The name `validator` there came from an unneeded import, `from wsgiref.validate import validator`, and not from my own file. I removed the import and returned a new dictionary with the cleaned order instead.

## AI assistance

I used an AI assistant (Claude) to explain errors and to find and fix bugs; parts of `validator.py` and `main.py`, the checks in `checks.py` and this README are based on code and text it wrote.
