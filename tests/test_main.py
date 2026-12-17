import unittest

from main import Solution


class TwoSumTests(unittest.TestCase):
    def test_case_1(self) -> None:
        board = [[-1,-1,-1],[-1,-1,-1],[-1,-1,-1]]
        expected = 2
        self.assertEqual(Solution().merge(board), expected)

    def test_case_2(self) -> None:
            board = [[-1,-1,-1],[-1,-1,-1],[-1,9,-1]]
            expected = 1
            self.assertEqual(Solution().snakesAndLadders(board), expected)


if __name__ == "__main__":
    unittest.main()
