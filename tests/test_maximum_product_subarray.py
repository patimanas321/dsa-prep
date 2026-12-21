import unittest

from practice.maximum_product_subarray import Solution, SolutionOptimal


class MaximumProductSubarrayTests(unittest.TestCase):
    def assert_max_product(self, nums: list[int], expected: int) -> None:
        solution = Solution()
        self.assertEqual(solution.maxProduct(nums), expected)
        self.assertEqual(SolutionOptimal().maxProduct(nums), expected)

    def test_examples(self) -> None:
        self.assert_max_product([2, 3, -2, 4], 6)
        self.assert_max_product([-2, 0, -1], 0)

    def test_single_value(self) -> None:
        self.assert_max_product([-2], -2)
        self.assert_max_product([0], 0)
        self.assert_max_product([3], 3)

    def test_negative_values_and_zeros(self) -> None:
        self.assert_max_product([-2, 3, -4], 24)
        self.assert_max_product([2, -5, -2, -4, 3], 24)
        self.assert_max_product([0, -2, 0], 0)

    def test_maximum_length(self) -> None:
        self.assert_max_product([1] * 20000, 1)


if __name__ == "__main__":
    unittest.main()
