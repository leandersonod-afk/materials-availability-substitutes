"""Unit tests for Materials Availability & Substitutes Engine."""

import unittest

from src.substitutes_engine import MaterialStock, SubstituteEdge, resolve_availability, run_demo


class TestSubstitutesEngine(unittest.TestCase):
    def test_01_demo_resolves_shortage_without_breaching_safety_stock(self) -> None:
        res = run_demo()
        self.assertEqual(res["fulfilled_qty"], 120)
        self.assertEqual(res["unmet_shortage_qty"], 0)
        self.assertEqual(res["effective_availability_pct"], 100.0)
        self.assertEqual(len(res["allocations"]), 2)

    def test_02_protects_substitute_safety_stock(self) -> None:
        inv = {
            "A": MaterialStock("A", "Primary", 10, 5),
            "B": MaterialStock("B", "Sub", 50, 45),  # Only 5 units surplus
        }
        edges = [SubstituteEdge("A", "B", "BIDIRECTIONAL", 1)]
        res = resolve_availability("A", 30, inv, edges)
        self.assertEqual(res["fulfilled_qty"], 15)
        self.assertEqual(res["unmet_shortage_qty"], 15)


if __name__ == "__main__":
    unittest.main()
