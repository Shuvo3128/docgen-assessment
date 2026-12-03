# CHANGES

## Bug 1: Incorrect module import

- Location: app/services.py
- Root cause: The package was incorrectly imported as
  docx_tpl instead of docxtpl.
- Fix: Changed the import to docxtpl.
- Testing: Pytest successfully collected all 12 tests.

## Bug 2: Incorrect date formatting

- Location: app/utils.py - format_date()
- Root cause: %M was used instead of %m, displaying
  minutes instead of months.
- Fix: Changed the date format to %d/%m/%Y.
- Testing: Date formatting test passed.

## Bug 3: Incorrect total calculation

- Location: app/utils.py - calculate_total()
- Root cause: The loop excluded the last item
  because of range(len(items) - 1).
- Fix: Changed the loop to include all items.
- Testing: Total calculation test passed.

## Bug 4: Money calculation precision

- Location: app/utils.py - calculate_total()
- Root cause: Floating-point arithmetic caused
  inaccurate monetary totals.
- Fix: Used Decimal for monetary calculations
  while preserving the existing return type.
- Testing: Money precision test passed.

## Bug 5: Incorrect amount formatting

- Location: app/utils.py - format_amount()
- Root cause: Converting amounts to integers removed
  the decimal portion.
- Fix: Used comma-separated formatting with two
  decimal places.
- Testing: Amount formatting test passed.
