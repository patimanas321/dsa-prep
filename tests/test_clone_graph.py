import unittest

from practice.clone_graph import Node, Solution


class CloneGraphTests(unittest.TestCase):
    def test_empty_and_single_node(self) -> None:
        solution = Solution()
        self.assertIsNone(solution.cloneGraph(None))

        original = Node(1)
        cloned = solution.cloneGraph(original)
        self.assertIsNotNone(cloned)
        self.assertIsNot(cloned, original)
        self.assertEqual(cloned.val, 1)
        self.assertEqual(cloned.neighbors, [])

    def test_two_node_cycle(self) -> None:
        first = Node(1)
        second = Node(2)
        first.neighbors = [second]
        second.neighbors = [first]

        cloned = Solution().cloneGraph(first)
        self.assertIsNotNone(cloned)
        self.assertIsNot(cloned, first)
        cloned_second = cloned.neighbors[0]
        self.assertIsNot(cloned_second, second)
        self.assertEqual(cloned_second.val, 2)
        self.assertIs(cloned_second.neighbors[0], cloned)

    def test_shared_neighbors_and_independent_copies(self) -> None:
        first, second, third, fourth = Node(1), Node(2), Node(3), Node(4)
        first.neighbors = [second, fourth]
        second.neighbors = [first, third]
        third.neighbors = [second, fourth]
        fourth.neighbors = [first, third]

        solution = Solution()
        cloned = solution.cloneGraph(first)
        self.assertIsNotNone(cloned)
        cloned_second, cloned_fourth = cloned.neighbors
        cloned_third = cloned_second.neighbors[1]
        self.assertIs(cloned_fourth.neighbors[1], cloned_third)
        self.assertIs(cloned_second.neighbors[0], cloned)
        self.assertIs(cloned_fourth.neighbors[0], cloned)
        self.assertEqual([cloned.val, cloned_second.val, cloned_third.val, cloned_fourth.val], [1, 2, 3, 4])
        for copy, original in zip(
            (cloned, cloned_second, cloned_third, cloned_fourth),
            (first, second, third, fourth),
        ):
            self.assertIsNot(copy, original)

        cloned_third.val = 99
        self.assertEqual(third.val, 3)
        self.assertIsNot(solution.cloneGraph(first), cloned)


if __name__ == "__main__":
    unittest.main()
