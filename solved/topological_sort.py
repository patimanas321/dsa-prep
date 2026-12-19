# Problem: https://leetcode.com/problems/course-schedule-ii/
from collections import deque
from typing import List

class GraphNode:
    def __init__(self, val):
        self.val = val
        self.inbound = set()
        self.outbound = set()
            
class Graph:
    def __init__(self, numCourses: int, prerequisites: list[list[int]]):
        self.map = {i: GraphNode(i) for i in range(numCourses)}

        for to, fr in prerequisites:
            frNode = self.map[fr]
            toNode = self.map[to]
            frNode.outbound.add(toNode)
            toNode.inbound.add(frNode)


class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = Graph(numCourses, prerequisites)
        res = []
        queue = [n for n in graph.map.values() if len(n.inbound) == 0]

        print(graph)
        print(queue)

        while queue:
            newQueue = []
            for entry in queue:
                res.append(entry.val)
                for out in entry.outbound:
                    out.inbound.remove(entry)

                    if len(out.inbound) == 0:
                        newQueue.append(out)

            queue = newQueue

        return res if len(res) == numCourses else []


if __name__ == "__main__":
    numCourses = 4
    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    print(Solution().findOrder(numCourses, prerequisites))
