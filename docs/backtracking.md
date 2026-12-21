# Backtracking

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 0 | 9 | 0 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).

Backtracking explores choices depth-first, undoing each choice before trying
the next. It is useful for generating combinations and searching constrained
paths. Time bounds include work to generate results; extra-space bounds
exclude returned output.

- Video playlist: [Backtracking by Aditya Verma](https://www.youtube.com/playlist?list=PL_z_8CaSLPWdbOTog8Jxk9XOjzUs3egMP).

## 1. Subsets and combinations

**Use it when:** You need to explore possible selections where order does not
matter, often with a target size or sum.

Advance the start index after choosing an item to avoid generating the same
combination in a different order.

- Video: [Subsets: Backtracking](https://www.youtube.com/watch?v=REOH22Xwdkk) — NeetCode

```python
def search(start, path):
    record(path)
    for index in range(start, len(values)):
        if should_skip_duplicate(index):
            continue
        path.append(values[index])
        search(index + 1, path)
        path.pop()
```

Sort first when duplicates need to be skipped. For combination-sum problems,
reuse or skip the current candidate according to the problem's rules.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Subsets](https://leetcode.com/problems/subsets/) (NC150) | Medium | O(n * 2^n) | O(n) | [Subsets: Backtracking](https://www.youtube.com/watch?v=REOH22Xwdkk) | [Code](../practice/subsets.py) |
| [Subsets II](https://leetcode.com/problems/subsets-ii/) (NC150) | Medium | O(n * 2^n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=Vn2v6ajA7U0) |  |
| [Combination Sum](https://leetcode.com/problems/combination-sum/) (NC150) | Medium | O(candidates^(target / minimum candidate)) worst case | O(target / minimum candidate) | [NeetCode](https://www.youtube.com/watch?v=GBKI9VSKdGg) |  |
| [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) (NC150) | Medium | O(n * 2^n) including output | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=FOyRpNUSFeA) |  |

## 2. Permutations and constrained construction

**Use it when:** The order of choices matters, or a solution is built step by
step under constraints that can prune partial candidates.

Track which choices are already used when order matters. Prune a branch as
soon as its partial solution cannot meet the constraints.

- Video: [Permutations: Backtracking](https://www.youtube.com/watch?v=FZe0UqISmUw) — NeetCode

```python
def search(path, used):
    if len(path) == len(values):
        record(path)
        return
    for index, value in enumerate(values):
        if used[index]:
            continue
        used[index] = True
        path.append(value)
        search(path, used)
        path.pop()
        used[index] = False
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Permutations](https://leetcode.com/problems/permutations/) (NC150) | Medium | O(n * n!) | O(n) | [Permutations: Backtracking](https://www.youtube.com/watch?v=FZe0UqISmUw) | [Code](../practice/permutations.py) |
| [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) (NC150) | Medium | O(C_n * n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=s9fokUqJ76A) |  |
| [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) (NC150) | Medium | O(4^n * n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=0snEunUacZY) |  |

`C_n` is the nth Catalan number, the number of valid parenthesis strings.

## 3. Backtracking over grids and strings

**Use it when:** You search for a valid path or arrangement by making local
choices, with some positions unavailable for reuse along that path.

Build a path one step at a time, mark the current choice as visited, and undo
that mark when returning so other paths can use the cell.

- Video: [Word Search: Backtracking](https://www.youtube.com/watch?v=pfiQ_PS1g8E) — NeetCode

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Word Search](https://leetcode.com/problems/word-search/) (NC150) | Medium | O(rows * cols * 3^L) worst case | O(L) | [Word Search: Backtracking](https://www.youtube.com/watch?v=pfiQ_PS1g8E) | [Code](../practice/word_search.py) |
| [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) (NC150) | Medium | O(n * 2^n) worst case | O(n) | [NeetCode](https://www.youtube.com/watch?v=3jvWodd7ht0) |  |
