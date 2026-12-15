import unittest

from hackaday_cover.layout import boundary_at


class BoundaryAtTests(unittest.TestCase):
    def test_top_and_bottom_endpoints(self):
        self.assertEqual(boundary_at(10, 30, 0, 100), 10)
        self.assertEqual(boundary_at(10, 30, 100, 100), 30)

    def test_midpoint(self):
        self.assertEqual(boundary_at(10, 30, 50, 100), 20)


if __name__ == "__main__":
    unittest.main()
