"""Offline tests for the price math module."""

import unittest

from resale_comps.pricing import (
    average,
    count,
    maximum,
    median_price,
    minimum,
    price_list,
    stats,
)


class TestPriceList(unittest.TestCase):
    def test_sorts_and_converts_to_float(self):
        self.assertEqual(price_list(["10", 3, 5.5]), [3.0, 5.5, 10.0])

    def test_empty(self):
        self.assertEqual(price_list([]), [])


class TestCount(unittest.TestCase):
    def test_counts_prices(self):
        self.assertEqual(count([1.0, 2.0, 3.0]), 3)

    def test_zero_for_empty(self):
        self.assertEqual(count([]), 0)


class TestMinimum(unittest.TestCase):
    def test_returns_lowest(self):
        self.assertEqual(minimum([10.0, 2.0, 5.0]), 2.0)

    def test_none_for_empty(self):
        self.assertIsNone(minimum([]))


class TestMaximum(unittest.TestCase):
    def test_returns_highest(self):
        self.assertEqual(maximum([10.0, 2.0, 5.0]), 10.0)

    def test_none_for_empty(self):
        self.assertIsNone(maximum([]))


class TestAverage(unittest.TestCase):
    def test_returns_mean(self):
        self.assertEqual(average([1.0, 2.0, 3.0]), 2.0)

    def test_none_for_empty(self):
        self.assertIsNone(average([]))


class TestMedianPrice(unittest.TestCase):
    def test_odd_count(self):
        self.assertEqual(median_price([1.0, 2.0, 3.0]), 2.0)

    def test_even_count(self):
        self.assertEqual(median_price([1.0, 2.0, 3.0, 4.0]), 2.5)

    def test_none_for_empty(self):
        self.assertIsNone(median_price([]))


class TestStats(unittest.TestCase):
    def test_returns_all_fields(self):
        result = stats([10.0, 20.0, 30.0])
        self.assertEqual(result["count"], 3)
        self.assertEqual(result["min"], 10.0)
        self.assertEqual(result["max"], 30.0)
        self.assertEqual(result["average"], 20.0)
        self.assertEqual(result["median"], 20.0)

    def test_empty(self):
        result = stats([])
        self.assertEqual(result["count"], 0)
        self.assertIsNone(result["min"])
        self.assertIsNone(result["max"])
        self.assertIsNone(result["average"])
        self.assertIsNone(result["median"])


if __name__ == "__main__":
    unittest.main()
