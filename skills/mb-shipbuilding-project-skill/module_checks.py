"""Optional offline checks for authorized rows / İzinli kayıtlar için çevrimdışı kontroller."""
import re
from datetime import date
from decimal import Decimal


def check_value(spec, value, unit="", reason=""):
    """Return a diagnostic code without echoing project data."""
    if spec.get("state", "active") != "active":
        return "inactive"
    if not isinstance(value, str) or not isinstance(unit, str):
        return "format"
    value = value.strip()
    if value in ("", "TBD"):
        return "missing" if spec.get("required") else "unknown"
    if value == "N/A":
        return "ok" if reason.strip() else "reason"
    kind = spec.get("type")
    expected = spec.get("unit", "%" if kind == "percent" else "")
    if kind == "money" and not re.fullmatch("[A-Z]{3}", expected):
        return "currency"
    if expected != unit or (kind == "percent" and unit != "%"):
        return "unit"
    if kind in ("number", "money", "percent"):
        if not re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]+)?", value):
            return "number"
        if kind == "percent" and not 0 <= Decimal(value) <= 100:
            return "range"
    elif kind == "date":
        try:
            if date.fromisoformat(value).isoformat() != value:
                return "date"
        except ValueError:
            return "date"
    elif kind == "choice":
        choices = spec.get("choices")
        if not isinstance(choices, list) or value not in choices:
            return "choice"
    elif kind == "document":
        if not re.fullmatch(r"[^#\s][^#]*#[^#\s].*", value):
            return "locator"
    elif kind != "text":
        return "type"
    return "ok"


def visible_actions(rows, hidden=()):
    """Only accept pre-cleared summaries. Never return raw source rows or prices."""
    for row in rows:
        if row.get("critical"):
            yield row["safe_impact"]
        elif row["module"] not in hidden:
            yield row["safe_summary"]
