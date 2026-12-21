import unittest

from practice.partition_equal_subset_sum import Solution


class PartitionEqualSubsetSumTests(unittest.TestCase):
    def test_examples(self) -> None:
        solution = Solution()
        self.assertIs(solution.canPartition([1, 5, 11, 5]), True)
        self.assertIs(solution.canPartition([1, 2, 3, 5]), False)

    def test_single_and_equal_elements(self) -> None:
        solution = Solution()
        self.assertIs(solution.canPartition([2]), False)
        self.assertIs(solution.canPartition([2, 2]), True)
        self.assertIs(solution.canPartition([1, 1, 1, 1]), True)

    def test_even_total_without_partition(self) -> None:
        solution = Solution()
        self.assertIs(solution.canPartition([1, 2, 5]), False)
        self.assertIs(solution.canPartition([1, 1, 4]), False)

    def test_each_element_can_be_used_only_once(self) -> None:
        self.assertIs(Solution().canPartition([2, 3, 7]), False)


if __name__ == "__main__":
    unittest.main()
