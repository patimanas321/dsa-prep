# Trees and Binary Search Trees

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 5 | 7 | 0 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).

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
| [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=hTM3phVI6YQ) | [Code](../practice/maximum_depth_of_binary_tree.py) |
| [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=K81C31ytOZE) | [Code](../practice/diameter_of_binary_tree.py) |
| [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=OnSn2XEQ4MY) | [Code](../practice/invert_binary_tree.py) |
| [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) (NC150) | Easy | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=QfJsau0ItOY) | [Code](../practice/balanced_binary_tree.py) |
| [Same Tree](https://leetcode.com/problems/same-tree/) (NC150) | Easy | O(min(n, m)) | O(h) | [NeetCode](https://www.youtube.com/watch?v=vRbbcKXCxOw) | [Code](../practice/same_tree.py) |
| [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=gs2LMfuOR9k) | [Code](../practice/lowest_common_ancestor_of_a_binary_tree.py) |
| [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) (NC150) | Medium | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=ihj4IQGZ2zc) | [Code](../practice/construct_binary_tree_from_preorder_and_inorder_traversal.py) |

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
| [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) (NC150) | Medium | O(n) | O(w), excluding output | [NeetCode](https://www.youtube.com/watch?v=6ZnyEApgFYg) | [Code](../practice/binary_tree_level_order_traversal.py) |

## 3. Use BST ordering

**Use it when:** The tree is a valid BST and comparisons can rule out one
entire subtree while searching or validating.

Compare the target with the current value and continue into only the branch
that can contain it.

For deletion, return the node's only child when it has at most one child. If it
has two children, replace its value with the inorder successor (the smallest
value in its right subtree), then delete that successor from the right subtree.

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
| [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) (NC150) | Medium | O(n) | O(h) | [NeetCode](https://www.youtube.com/watch?v=s6ATEkipzow) | [Code](../practice/validate_binary_search_tree.py) |
| [Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) (NC150) | Medium | O(h) | O(1) | [NeetCode](https://www.youtube.com/watch?v=gs2LMfuOR9k) | [Code](../practice/lowest_common_ancestor_of_a_binary_search_tree.py) |
| [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) (NC150) | Medium | O(h + k) | O(h) | [NeetCode](https://www.youtube.com/watch?v=5LUXSvjmGCw) | [Code](../practice/kth_smallest_element_in_a_bst.py) |
| [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium | O(h) | O(h) | [Video](https://www.youtube.com/watch?v=LFzAoJJt92M) | [Code](../practice/delete_node_in_a_bst.py) |
