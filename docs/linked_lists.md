# Linked Lists

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 4 | 7 | 0 |

A linked list stores values in nodes connected by pointers. Most linked-list
patterns are about changing links safely while keeping track of node identity.
Time bounds include work to produce results; extra-space bounds exclude
returned output.

## 1. Reverse links with three pointers

**Use it when:** You need to reverse a whole list or a section in place while
preserving access to the unprocessed nodes.

Keep the previous, current, and next nodes so rewiring does not lose the
unvisited suffix.

- Video: [Reverse Linked List](https://www.youtube.com/watch?v=G0_I-ZF0S38) — NeetCode

```python
previous = None
current = head
while current:
    next_node = current.next
    current.next = previous
    previous = current
    current = next_node
new_head = previous
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) (NC150) | Easy | O(n) | O(1) | [Reverse Linked List](https://www.youtube.com/watch?v=G0_I-ZF0S38) |  |
| [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=RF_M9tX4Eag) |  |

## 2. Fast and slow pointers

**Use it when:** You need a midpoint or cycle information without storing
visited nodes.

Move pointers at different speeds to find a midpoint or detect a cycle without
storing visited nodes.

- Video: [Linked List Cycle](https://www.youtube.com/watch?v=gBTe7lFR3vc) — NeetCode

```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) (NC150) | Easy | O(n) | O(1) | [Linked List Cycle](https://www.youtube.com/watch?v=gBTe7lFR3vc) |  |
| [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | O(n) | O(1) | [Xavier Elon](https://www.youtube.com/watch?v=pfA0VuvwpVg) |  |
| [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | O(n) | O(1) | [NeetCodeIO](https://www.youtube.com/watch?v=A2_ldqM4QcY) |  |
| [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=wjYnzkAhcNk) |  |

For Find the Duplicate Number, treat each array value as the next index in an
implicit linked list; Floyd's cycle detection finds the repeated value.

## 3. Dummy nodes and list merging

**Use it when:** The result head may change, or you need to merge sorted lists
by relinking their existing nodes.

A sentinel node simplifies edge cases when the result head may change. Reuse
nodes as you merge sorted lists.

- Video: [Merge Two Sorted Lists](https://www.youtube.com/watch?v=XIdigk956u0) — NeetCode

```python
dummy = tail = ListNode()
while first and second:
    if first.val <= second.val:
        tail.next, first = first, first.next
    else:
        tail.next, second = second, second.next
    tail = tail.next
tail.next = first or second
return dummy.next
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) (NC150) | Easy | O(n + m) | O(1) | [Merge Two Sorted Lists](https://www.youtube.com/watch?v=XIdigk956u0) | [Code](../practice/merge_two_sorted_lists.py) |
| [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=XVuQxVej6y8) |  |
| [Reorder List](https://leetcode.com/problems/reorder-list/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=S5bfdUTrKLM) |  |
| [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) (NC150) | Medium | O(max(n, m)) | O(1), excluding output | [NeetCode](https://www.youtube.com/watch?v=wgFPrzTjm7s) |  |

## 4. Weaving nodes to copy a list with random pointers

**Use it when:** You must clone a linked structure with arbitrary cross-links
and want to avoid a separate node-to-copy map.

Interleave each copied node after its original, assign copied random pointers
through the adjacent originals, then split the two lists apart.

- Video: [Copy List with Random Pointer](https://www.youtube.com/watch?v=5Y2EiZST97Y) — NeetCode

```text
for each original node:
    insert its copy immediately after it
for each original node:
    copy.random = original.random.next, if original.random exists
split the interleaved nodes into the original and copied lists
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) (NC150) | Medium | O(n) | O(1), excluding output | [Copy List with Random Pointer](https://www.youtube.com/watch?v=5Y2EiZST97Y) |  |

In the Add Two Numbers row above, `n` and `m` are the two list lengths.

## 5. Doubly linked list plus hash map

**Use it when:** Operations need both O(1) lookup by key and O(1) movement or
removal of a node, as in an LRU cache.

Use the map to find a node by key and the doubly linked list to move or remove
it in O(1).

```text
node = nodes_by_key[key]
detach(node)
attach_after_head(node)
```

On insertion, add the new node after the head and store it in the map. If the
capacity is exceeded, remove the node before the tail and delete its map entry.

For the LRU Cache practice problem and local solution, see
[Hash Maps and Sets](hash_maps_and_sets.md).
