import unittest

from practice.product_of_array_except_self import Solution


class ProductExceptSelfTests(unittest.TestCase):
    def test_example_without_zeros(self) -> None:
        self.assertEqual(
            Solution().productExceptSelf([1, 2, 3, 4]),
            [24, 12, 8, 6],
        )

    def test_handles_zero_without_division(self) -> None:
        self.assertEqual(
            Solution().productExceptSelf([-1, 1, 0, -3, 3]),
            [0, 0, 9, 0, 0],
        )

    def test_handles_multiple_zeros(self) -> None:
        self.assertEqual(Solution().productExceptSelf([0, 0]), [0, 0])

    def test_handles_empty_and_single_element_inputs(self) -> None:
        self.assertEqual(Solution().productExceptSelf([]), [])
        self.assertEqual(Solution().productExceptSelf([7]), [1])


if __name__ == "__main__":
    unittest.main()
