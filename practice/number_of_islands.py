# Problem: https://leetcode.com/problems/number-of-islands/
from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        visited = set()
        rows = len(grid)
        cols = len(grid[0])

        # get unvisited valid adjecent nodes
        def getUnVistedAdjecentNodes(i, j):
            adjecents = []

            for a, b in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                if (a, b) in visited:
                    continue
                if a < 0 or b < 0 or a >= rows or b >= cols:
                    continue
                adjecents.append((a, b))

            return adjecents

        # mark all adjecent nodes as visited
        def dfs(i, j):
            visited.add((i, j))
            for a, b in getUnVistedAdjecentNodes(i, j):
                if grid[a][b] == "1":
                    dfs(a, b)

        # for every unvisited land, count and mark all adjecent visited, so that we dont double count
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i, j) not in visited:
                    count += 1
                    dfs(i, j)

        return count


if __name__ == "__main__":
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    print(Solution().numIslands(grid))
