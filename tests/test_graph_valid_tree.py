import unittest

from practice.graph_valid_tree import Graph, Solution


class GraphValidTreeTests(unittest.TestCase):
    def test_graph_builds_undirected_node_connections(self) -> None:
        graph = Graph(4, [[0, 1], [1, 2]])
        self.assertIs(graph.nodes[0].neighbors[0], graph.nodes[1])
        self.assertEqual(graph.nodes[1].neighbors, [graph.nodes[0], graph.nodes[2]])
        self.assertIs(graph.nodes[2].neighbors[0], graph.nodes[1])
        self.assertEqual(graph.nodes[3].neighbors, [])

    def test_examples(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]))
        self.assertFalse(solution.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]))

    def test_single_and_disconnected_nodes(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validTree(1, []))
        self.assertFalse(solution.validTree(2, []))
        self.assertFalse(solution.validTree(4, [[0, 1], [2, 3]]))

    def test_cycle_and_disconnected_node(self) -> None:
        solution = Solution()
        self.assertFalse(solution.validTree(3, [[0, 1], [1, 2], [2, 0]]))
        self.assertFalse(solution.validTree(4, [[0, 1], [1, 2], [2, 0]]))

    def test_unordered_edges_and_long_chain(self) -> None:
        solution = Solution()
        self.assertTrue(solution.validTree(5, [[1, 4], [0, 3], [2, 0], [1, 0]]))
        edges = [[node, node + 1] for node in range(1999)]
        self.assertTrue(solution.validTree(2000, edges))


if __name__ == "__main__":
    unittest.main()
