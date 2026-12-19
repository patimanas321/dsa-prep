import unittest

from practice.topological_sort import Solution


class TopologicalSortTests(unittest.TestCase):
    def test_find_order_respects_prerequisites(self) -> None:
        prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]

        order = Solution().findOrder(4, prerequisites)

        self.assertEqual(set(order), {0, 1, 2, 3})
        self.assertEqual(len(order), 4)
        positions = {course: index for index, course in enumerate(order)}
        for course, prerequisite in prerequisites:
            self.assertLess(positions[prerequisite], positions[course])

    def test_find_order_returns_empty_for_a_cycle(self) -> None:
        self.assertEqual(Solution().findOrder(2, [[1, 0], [0, 1]]), [])

    def test_find_order_returns_empty_for_a_self_cycle(self) -> None:
        self.assertEqual(Solution().findOrder(1, [[0, 0]]), [])

    def test_find_order_includes_courses_without_prerequisites(self) -> None:
        order = Solution().findOrder(4, [])

        self.assertEqual(set(order), {0, 1, 2, 3})
        self.assertEqual(len(order), 4)

    def test_find_order_with_no_courses(self) -> None:
        self.assertEqual(Solution().findOrder(0, []), [])


if __name__ == "__main__":
    unittest.main()
