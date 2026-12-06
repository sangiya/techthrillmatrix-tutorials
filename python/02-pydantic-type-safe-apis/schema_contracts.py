"""Strict boundary payload validation and structured error reporting without brittle dict indexing."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


ALLOWED_CURRENCIES = frozenset({"USD", "EUR", "INR", "GBP"})


class ContractValidationError(ValueError):
    def __init__(self, errors: list[dict[str, str]]) -> None:
        self.errors = errors
        super().__init__(f"Validation failed with {len(errors)} error(s): {errors}")


@dataclass(frozen=True)
class OrderItem:
    sku: str
    qty: int
    unit_cents: int


@dataclass(frozen=True)
class OrderContract:
    order_id: str
    currency: str
    items: tuple[OrderItem, ...]

    @property
    def total_cents(self) -> int:
        return sum(i.qty * i.unit_cents for i in self.items)


def parse_order_payload(raw: dict[str, Any], allow_extra: bool = False) -> OrderContract:
    """Validate incoming API JSON strictly at the boundary with aggregated field errors."""
    errors: list[dict[str, str]] = []
    if not allow_extra:
        unknown = sorted(set(raw.keys()) - {"order_id", "currency", "items"})
        if unknown:
            errors.append({"field": ",".join(unknown), "msg": "unexpected fields forbidden"})

    order_id = str(raw.get("order_id", "")).strip()
    if not order_id:
        errors.append({"field": "order_id", "msg": "must be a non-empty string"})

    currency = str(raw.get("currency", "")).strip().upper()
    if currency not in ALLOWED_CURRENCIES:
        errors.append({"field": "currency", "msg": f"must be one of {sorted(ALLOWED_CURRENCIES)}"})

    raw_items = raw.get("items")
    parsed_items: list[OrderItem] = []
    if not isinstance(raw_items, list) or not raw_items:
        errors.append({"field": "items", "msg": "must be a non-empty list"})
    else:
        for idx, item in enumerate(raw_items):
            if not isinstance(item, dict):
                errors.append({"field": f"items[{idx}]", "msg": "must be an object"})
                continue
            sku = str(item.get("sku", "")).strip()
            qty = item.get("qty")
            unit_cents = item.get("unit_cents")
            if not sku:
                errors.append({"field": f"items[{idx}].sku", "msg": "required non-empty string"})
            if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
                errors.append({"field": f"items[{idx}].qty", "msg": "must be a positive integer (bool rejected)"})
            if isinstance(unit_cents, bool) or not isinstance(unit_cents, int) or unit_cents < 0:
                errors.append({"field": f"items[{idx}].unit_cents", "msg": "must be a non-negative integer"})
            if not errors:
                parsed_items.append(OrderItem(sku=sku, qty=qty, unit_cents=unit_cents))

    if errors:
        raise ContractValidationError(errors)
    return OrderContract(order_id=order_id, currency=currency, items=tuple(parsed_items))


if __name__ == "__main__":
    valid = parse_order_payload({"order_id": "ord-91", "currency": "usd", "items": [{"sku": "K8S-01", "qty": 2, "unit_cents": 1999}]})
    print("Valid contract total:", valid.total_cents, valid.currency)
    try:
        parse_order_payload({"order_id": "", "currency": "XYZ", "items": [{"sku": "A", "qty": True, "unit_cents": -5}]})
    except ContractValidationError as exc:
        print("Aggregated errors:", exc.errors)
