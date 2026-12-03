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

## Bug 6: Bangla filename collision

- Location: app/utils.py - safe_filename()
- Root cause: ASCII-only filtering removed Bangla
  characters and produced identical empty filenames.
- Fix: Used SHA-256 hashing to generate distinct
  filenames for different non-ASCII names.
- Testing: Filename tests passed.

## Bug 7: Optional address handling

- Location: app/services.py - build_context()
- Root cause: Calling strip() on a missing or None
  address caused an exception.
- Fix: Used a safe empty-string fallback.
- Testing: Optional address test passed.

## Bug 8: Applicant data leakage

- Location: app/services.py - build_context()
- Root cause: A mutable default dictionary was shared
  across multiple function calls.
- Fix: Replaced the mutable default argument with
  None and initialized a fresh dictionary when needed.
- Testing: Applicant data isolation test passed.

## Bug 9: Incorrect database field mapping

- Location: app/db.py - save_document()
- Root cause: The SQL parameter order did not match
  the database column order.
- Fix: Corrected the order of applicant_name and
  file_path in the INSERT statement parameters.
- Testing: Both existing database tests passed.

## Bug 10: SQL injection vulnerability (Hidden Bug)

- Location: app/db.py - search_documents()
- Root cause: User input was directly interpolated
  into the SQL query.
- Fix: Replaced string interpolation with a
  parameterized SQL query.
- Security: Prevented SQL injection through the
  applicant name search.
- Testing: Added regression tests for apostrophes
  and SQL injection attempts. All database and
  search security tests passed.

## Bug 11: Missing amount in Word template

- Location: templates/application_template.docx
- Root cause: The template variable was misspelled
  as item.amount_dispaly.
- Fix: Corrected the template variable to
  item.amount_display.
- Testing: Template variable test passed.

# New Features

## Feature 1: Optional reference number

- Added an optional reference_number field.
- Updated the template context.
- Added conditional paragraph rendering in Word.

## Feature 2: Currency support

- Added an optional currency field, defaulting to BDT.
- Added currency formatting for fee amounts and totals.
- Preserved existing context variables for compatibility.

## Feature 3: Input validation

- Prevented empty item lists.
- Required positive, finite amounts.
- Validated ISO application dates.
- Rejected future dates.

Regression testing: All 14 tests passed.
End-to-end feature testing: Pending.

## Feature 4: Database migration and monthly report

- Location: app/db.py
- Added application_date to the database schema.
- Implemented automatic migration using ALTER TABLE.
- Preserved existing database records.
- Used created_at dates to backfill legacy records.
- Updated save_document() to store application_date.
- Added monthly_report() using SQL COUNT, SUM
  and GROUP BY.
- Included all 12 months, with zero values for
  months without documents.
- Testing: All 14 regression tests passed.
- Legacy database migration and API testing pending.
- Limitation: Monthly totals do not convert
  different currencies into a common currency.

## Monthly report API integration

- Location: app/main.py
- Updated generate() to store application_date.
- Added GET /reports/monthly with year validation.

## Feature 5: Document download

- Location: app/main.py
- Added GET /documents/{id}/download.
- Returns HTTP 404 for missing records or files.
- Added file path validation for security.
- Used FileResponse to download Word documents.
- Regression testing: All 14 tests passed.
- End-to-end API testing: Pending.

# Project Understanding

1. The FastAPI /generate endpoint receives applicant data as JSON.
2. Pydantic models validate the incoming request.
3. The request is converted into a Python dictionary.
4. build_context() prepares applicant details, formatted dates,
   fee amounts and calculated totals.
5. render_document() renders the Word template using docxtpl.
6. The generated document is saved in the output directory.
7. save_document() stores document metadata in SQLite.
8. The API returns the document ID, file path and total.
9. Original design risks included shared mutable dictionaries,
   SQL injection, filename collisions and incorrect calculations.
10. Remaining risks include repeated-name file overwrites,
    missing authentication and mixed-currency report totals.

    # Final Verification Results

- Automated tests: 14 out of 14 passed.
- FastAPI server startup: Successful.
- DOCX generation from request_new_fields.json: Successful.
- Reference number and USD currency rendering: Verified.
- Generated document total: USD 40.75.
- Invalid request: HTTP 422 with validation details.
- Existing document download: HTTP 200.
- Non-existing document download: HTTP 404.
- Legacy database record count: 6.
- Record count after migration and generation: 7.
- Records with missing application dates: 0.
- Monthly report endpoint: Successfully returned JSON.

## Known Limitations

- Repeated applicant names may overwrite existing files.
- Monthly totals do not convert different currencies.
- PDF and AI summary bonus features were not implemented.
- Full legacy record-by-record comparison is pending.
