"""Evaluates critical material availability and resolves shortages via approved substitute graphs."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass(frozen=True)
class MaterialStock:
    sku: str
    description: str
    on_hand_qty: int
    safety_stock_qty: int


@dataclass(frozen=True)
class SubstituteEdge:
    primary_sku: str
    substitute_sku: str
    equivalence_type: str  # BIDIRECTIONAL or UPGRADE_ONLY
    priority: int


def resolve_availability(
    requested_sku: str,
    required_qty: int,
    inventory: Dict[str, MaterialStock],
    edges: List[SubstituteEdge],
) -> Dict[str, Any]:
    primary = inventory[requested_sku]
    direct_alloc = min(required_qty, primary.on_hand_qty)
    remaining = required_qty - direct_alloc
    allocations = [{"sku": requested_sku, "allocated_qty": direct_alloc, "source": "PRIMARY"}]

    if remaining > 0:
        candidates = sorted(
            [e for e in edges if e.primary_sku == requested_sku],
            key=lambda e: e.priority,
        )
        for edge in candidates:
            if remaining <= 0:
                break
            sub = inventory.get(edge.substitute_sku)
            if not sub:
                continue
            # Only allocate surplus above substitute's own safety stock to prevent cascading stockouts
            surplus = max(0, sub.on_hand_qty - sub.safety_stock_qty)
            take = min(remaining, surplus)
            if take > 0:
                allocations.append(
                    {
                        "sku": sub.sku,
                        "allocated_qty": take,
                        "source": f"SUBSTITUTE ({edge.equivalence_type})",
                    }
                )
                remaining -= take

    fulfilled_qty = required_qty - remaining
    availability_pct = round((fulfilled_qty / required_qty) * 100.0, 2) if required_qty > 0 else 100.0
    return {
        "dataset_type": "100_PERCENT_SYNTHETIC_DEMO",
        "requested_sku": requested_sku,
        "required_qty": required_qty,
        "fulfilled_qty": fulfilled_qty,
        "unmet_shortage_qty": remaining,
        "effective_availability_pct": availability_pct,
        "allocations": allocations,
    }


def run_demo() -> Dict[str, Any]:
    inv = {
        "MAT-SYN-100": MaterialStock("MAT-SYN-100", "Aluminum Conductor 50mm (Synthetic)", 40, 20),
        "MAT-SYN-101": MaterialStock("MAT-SYN-101", "Aluminum Conductor 50mm Spec-B (Synthetic)", 135, 40),
        "MAT-SYN-102": MaterialStock("MAT-SYN-102", "Aluminum Conductor 70mm Upgrade (Synthetic)", 80, 30),
    }
    edges = [
        SubstituteEdge("MAT-SYN-100", "MAT-SYN-101", "BIDIRECTIONAL", 1),
        SubstituteEdge("MAT-SYN-100", "MAT-SYN-102", "UPGRADE_ONLY", 2),
    ]
    return resolve_availability("MAT-SYN-100", 120, inv, edges)


if __name__ == "__main__":
    print(json.dumps(run_demo(), indent=2))
