# Trees and Binary Search Trees

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 7 | 8 | 1 |

Tree algorithms usually combine results from child subtrees (DFS) or process
nodes level by level (BFS). A BST adds an ordering rule: left values are smaller
and right values are larger. Let n and m be input tree sizes and h their height.
Time bounds include work to produce results; extra-space bounds exclude
returned output.

## 1. Recursive DFS

**Use it when:** The answer for a node can be built from answers for its
children, such as subtree properties or root-to-leaf paths.

Use a base case for an empty node, solve the child subproblems, then combine
their results at the current node.

- Video: [Maximum Depth of Binary Tree](https://www.youtube.com/watch?v=hTM3phVI6YQ) — NeetCode

```python
def dfs(node):
    if node is None:
        return base_value
    left_result = dfs(node.left)
    right_result = dfs(node.right)
    return combine(node, left_result, right_result)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) (NC150) | Easy | O(n) | O(h) | [Maximum Depth of Binary Tree](https://www.youtube.com/watch?v=hTM3phVI6YQ) |  |
| [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCodeIO](https://www.youtube.com/watch?v=K81C31ytOZE) | [Code](../practice/diameter_of_binary_tree.py) |
| [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=OnSn2XEQ4MY) |  |
| [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=QfJsau0ItOY) |  |
| [Same Tree](https://leetcode.com/problems/same-tree/) (NC150) | Easy | O(min(n, m)) | O(h) | [NeetCode](https://www.youtube.com/watch?v=vRbbcKXCxOw) |  |
| [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) (NC150) | Easy | O(n * m) worst case | O(h_root + h_subRoot) | [NeetCode](https://www.youtube.com/watch?v=E36O5SWp-LE) | [Code](../practice/subtree_of_another_tree.py) |
| [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=gs2LMfuOR9k) | [Code](../practice/lowest_common_ancestor_of_a_binary_tree.py) |
| [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) (NC150) | Medium | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=7cp5imvDzl4) |  |
| [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) (NC150) | Medium | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=ihj4IQGZ2zc) |  |
| [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) (NC150) | Hard | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=Hr5cWUld4vU) |  |

## 2. Level-order BFS

**Use it when:** The problem asks for nodes or values by depth, or for the
shortest path in an unweighted tree.

Use a queue to process all nodes at one depth before moving to the next.

- Video: [Binary Tree Level Order Traversal](https://www.youtube.com/watch?v=6ZnyEApgFYg) — NeetCode

```python
from collections import deque

queue = deque([root])
while queue:
    for _ in range(len(queue)):
        node = queue.popleft()
        process(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) (NC150) | Medium | O(n) | O(w), excluding output | [Binary Tree Level Order Traversal](https://www.youtube.com/watch?v=6ZnyEApgFYg) |  |
| [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) (NC150) | Medium | O(n) | O(w), excluding output | [NeetCode](https://www.youtube.com/watch?v=d4zLyf32e3I) |  |

## 3. Use BST ordering

**Use it when:** The tree is a valid BST and comparisons can rule out one
entire subtree while searching or validating.

Compare the target with the current value and continue into only the branch
that can contain it.

- Video: [Validate Binary Search Tree](https://www.youtube.com/watch?v=s6ATEkipzow) — NeetCode

```python
while node:
    if target == node.val:
        return node
    if target < node.val:
        node = node.left
    else:
        node = node.right
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy | O(h) | O(1) | [Techdose](https://www.youtube.com/watch?v=Lr2oxJlnLMM) |  |
| [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) (NC150) | Medium | O(n) | O(h) | [Validate Binary Search Tree](https://www.youtube.com/watch?v=s6ATEkipzow) | [Code](../practice/validate_binary_search_tree.py) |
| [Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) (NC150) | Medium | O(h) | O(1) | [NeetCode](https://www.youtube.com/watch?v=gs2LMfuOR9k) |  |
| [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) (NC150) | Medium | O(h + k) | O(h) | [NeetCode](https://www.youtube.com/watch?v=5LUXSvjmGCw) |  |
