import unittest
from copy import deepcopy

from domain import analyse, EXAMPLE


class ClosureTests(unittest.TestCase):
    def test_offsetting_and_tied(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["unacknowledged_net_change"], 0)
        self.assertEqual(len(result["unacknowledged"]), 2)
        self.assertFalse(result["unacknowledged"][0]["received_later"])
        self.assertTrue(result["unacknowledged"][0]["appended_later"])

    def test_time_only_and_covering_closure(self):
        data = deepcopy(EXAMPLE)
        data["closure"]["position"] = 13
        self.assertEqual(len(analyse(data)["unacknowledged"]), 1)
        data["closure"]["received_at"] = "2026-01-01T14:10:01.000Z"
        self.assertEqual(analyse(data)["unacknowledged"], [])

    def test_duplicate_order_and_unchanged_values_rejected(self):
        for edit in ({"position": 10}, {"old_value": 0}):
            data = deepcopy(EXAMPLE)
            data["corrections"][0].update(edit)
            with self.assertRaises(ValueError):
                analyse(data)
