import unittest

from practice.number_of_connected_components_in_an_undirected_graph import Graph, Solution


class ConnectedComponentsTests(unittest.TestCase):
    def test_graph_builds_undirected_node_connections(self) -> None:
        graph = Graph(4, [[0, 1], [1, 2]])
        self.assertIs(graph.nodes[0].neighbors[0], graph.nodes[1])
        self.assertEqual(graph.nodes[1].neighbors, [graph.nodes[0], graph.nodes[2]])
        self.assertIs(graph.nodes[2].neighbors[0], graph.nodes[1])
        self.assertEqual(graph.nodes[3].neighbors, [])

    def test_examples(self) -> None:
        solution = Solution()
        self.assertEqual(solution.countComponents(5, [[0, 1], [1, 2], [3, 4]]), 2)
        self.assertEqual(solution.countComponents(5, [[0, 1], [1, 2], [2, 3], [3, 4]]), 1)

    def test_single_and_isolated_nodes(self) -> None:
        solution = Solution()
        self.assertEqual(solution.countComponents(1, []), 1)
        self.assertEqual(solution.countComponents(4, []), 4)
        self.assertEqual(solution.countComponents(5, [[0, 1]]), 4)

    def test_cycles_and_disconnected_groups(self) -> None:
        solution = Solution()
        self.assertEqual(solution.countComponents(4, [[0, 1], [1, 2], [2, 0]]), 2)
        self.assertEqual(solution.countComponents(6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]]), 2)
        self.assertEqual(solution.countComponents(4, [[2, 3], [0, 2], [1, 2]]), 1)

    def test_large_chain(self) -> None:
        edges = [[node, node + 1] for node in range(1999)]
        self.assertEqual(Solution().countComponents(2000, edges), 1)


if __name__ == "__main__":
    unittest.main()
