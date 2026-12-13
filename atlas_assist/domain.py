"""Explain why corrections can invalidate a seemingly matching closure."""

import re
from datetime import datetime

DESCRIPTION = (
    "Audit a fictional Tallystick closure against value-changing revisions only. "
    "Supply the active closure and every value change in one event, period and metric. "
    "Use UTC receipt times and unique ledger positions in append order."
)
RECORD = {
    "fact_id": {"type": "string", "minLength": 1, "maxLength": 80},
    "received_at": {"type": "string", "minLength": 20, "maxLength": 27},
    "position": {"type": "integer", "minimum": 0, "maximum": 100000},
}
COUNT = {"type": "integer", "minimum": 0, "maximum": 100000}
BIT = {"type": "integer", "enum": [0, 1]}
CLOSURE = {
    "type": "object", "additionalProperties": False,
    "properties": dict(RECORD, value=COUNT), "required": [*RECORD, "value"],
}
CORRECTION = {
    "type": "object", "additionalProperties": False,
    "properties": dict(RECORD, old_value=BIT, value=BIT),
    "required": [*RECORD, "old_value", "value"],
}
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "closure": CLOSURE, "active_count": COUNT,
        "corrections": {"type": "array", "maxItems": 64, "items": CORRECTION},
    },
    "required": ["closure", "active_count", "corrections"],
}
EXAMPLE = {
    "closure": {"fact_id": "fictional-close", "value": 5,
                "position": 10, "received_at": "2026-01-01T14:10:00Z"},
    "active_count": 5,
    "corrections": [
        {"fact_id": "fictional-remove", "old_value": 1, "value": 0,
         "position": 11, "received_at": "2026-01-01T14:10:00Z"},
        {"fact_id": "fictional-restore", "old_value": 0, "value": 1,
         "position": 12, "received_at": "2026-01-01T14:10:01Z"},
    ],
}


def _receipt(row):
    if not re.fullmatch(r"[!-~]+", row["fact_id"]):
        raise ValueError("Expected a printable ASCII fact ID without spaces")
    value = row["received_at"]
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z", value):
        raise ValueError("Use a UTC timestamp ending in Z")
    return datetime.fromisoformat(value[:-1])


def analyse(data: dict) -> dict:
    closure, changes = data["closure"], data["corrections"]
    rows = [closure, *changes]
    for field in ("fact_id", "position"):
        if len({row[field] for row in rows}) != len(rows):
            raise ValueError("Duplicate fact ID or ledger position")
    at = _receipt(closure)
    outstanding = []
    for change in sorted(changes, key=lambda row: row["position"]):
        if change["old_value"] == change["value"]:
            raise ValueError("Supply value changes only")
        later = _receipt(change) > at
        appended = change["position"] > closure["position"]
        if later or appended:
            outstanding.append({"fact_id": change["fact_id"], "received_later": later,
                                "appended_later": appended, "delta": change["value"] - change["old_value"]})
    return {
        "active_minus_declared": data["active_count"] - closure["value"],
        "unacknowledged": outstanding,
        "unacknowledged_net_change": sum(row["delta"] for row in outstanding),
        "next": ("Inspect the outstanding revisions and obtain an updated closure."
                 if outstanding else "Reconcile the counts and replay the complete ledger."),
        "scope": "Diagnostic on selected inputs. No history, source rights, authority or settlement verified.",
    }
