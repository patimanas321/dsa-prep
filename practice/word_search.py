# Problem: https://leetcode.com/problems/word-search/


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited: set[tuple[int, int]] = set()

        def search(row: int, col: int, word_index: int) -> bool:
            # current letters does not match
            if board[row][col] != word[word_index]:
                return False
            # nothing left in the word - all matched
            if word_index == len(word) - 1:
                return True

            # Prevent this path from reusing the current cell.
            visited.add((row, col))
            found = False
            adjacent_cells = [(row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)]
            for i, j in adjacent_cells:
                # invalid cells - out of bound
                if i < 0 or j < 0 or i >= rows or j >= cols or (i, j) in visited:
                    continue

                if search(i, j, word_index + 1):
                    found = True
                    break

            # Backtrack so another candidate path can use this cell.
            visited.remove((row, col))
            return found

        for row in range(rows):
            for column in range(cols):
                if search(row, column, 0):
                    return True

        return False


if __name__ == "__main__":
    examples = (
        (
            [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
            "ABCCED",
            True,
        ),
        (
            [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
            "SEE",
            True,
        ),
        (
            [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]],
            "ABCB",
            False,
        ),
    )
    for values, word, expected in examples:
        board = [row.copy() for row in values]
        print(f"{Solution().exist(board, word)} (expected {expected})")
