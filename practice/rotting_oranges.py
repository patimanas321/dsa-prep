# Problem: https://leetcode.com/problems/rotting-oranges/
from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        counter = 0
        fresh = 0
        queue = []

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        while queue and fresh:
            counter += 1
            newQueue = []
            for i, j in queue:
                adjecent = self.getAdjecentOranges(i, j, grid)
                for a, b in adjecent:
                    grid[a][b] = 2
                    fresh -= 1
                    newQueue.append((a, b))

            queue = newQueue

        return counter if fresh == 0 else -1

    def getAdjecentOranges(self, i, j, grid):
        rows = len(grid)
        cols = len(grid[0])
        res = []
        for i, j in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
            if i < 0 or i >= rows or j < 0 or j>= cols:
                continue
            if grid[i][j] != 1:
                continue

            res.append((i, j))
        return res


if __name__ == "__main__":
    examples = (
        ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
        ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
        ([[0, 2]], 0),
    )
    for grid, expected in examples:
        print(f"{Solution().orangesRotting(grid)} (expected {expected})")
