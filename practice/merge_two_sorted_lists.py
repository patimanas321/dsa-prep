# Problem: https://leetcode.com/problems/merge-two-sorted-lists/
from __future__ import annotations


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:
        raise NotImplementedError("Implement mergeTwoLists")


def build_list(values: list[int]) -> ListNode | None:
    dummy = tail = ListNode()
    for value in values:
        node = ListNode(value)
        tail.next = node
        tail = node
    return dummy.next


def list_values(head: ListNode | None) -> list[int]:
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    # Expected output: [1, 1, 2, 3, 4, 4], then [], then [0]
    examples = (
        ([1, 2, 4], [1, 3, 4]),
        ([], []),
        ([], [0]),
    )
    for values1, values2 in examples:
        list1 = build_list(values1)
        list2 = build_list(values2)
        merged = Solution().mergeTwoLists(list1, list2)
        print(list_values(merged))
