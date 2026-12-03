"""Helper functions used when building application documents."""

import re
from datetime import datetime
from decimal import Decimal
import hashlib


def calculate_total(items):
    """Return the sum of all item amounts."""
    total = Decimal("0")
    for item in items:
        total += Decimal(str(item["amount"]))
    return float(total)


def format_amount(amount):
    """Format a money amount with two decimal places."""
    return f"{amount:,.2f}"


def format_date(date_string):
    """Convert '2026-12-03' (ISO) to '03/12/2026' (DD/MM/YYYY)."""
    d = datetime.strptime(date_string, "%Y-%m-%d")
    return d.strftime("%d/%m/%Y")


def safe_filename(applicant_name):
    """Build a safe .docx file name from the applicant's name."""
    name = re.sub(r"[^A-Za-z0-9]+", "_", applicant_name).strip("_")

    if not name or not applicant_name.isascii():
        unique_id = hashlib.sha256(
            applicant_name.encode("utf-8")
        ).hexdigest()[:16]
        name = f"applicant_{unique_id}"

    return f"{name}.docx"
