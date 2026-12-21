# Stacks

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 4 | 11 | 3 |

A stack is last-in, first-out (LIFO). Stack problems often involve nested
structure, remembering unresolved values, or processing items in reverse order.

Each pattern has a base template; adapt its conditions and updates to the
specific problem.

Time bounds include work to produce results; extra-space bounds exclude
returned output. Let n be the input size, r and c the matrix dimensions, and q
the number of operations. Design-problem operation costs are given per
operation.

## 1. Matching and nested structures

**Use it when:** Symbols or operations must be matched in last-opened,
first-closed order, as with balanced delimiters or nested structures.

Push an expected closing symbol or opening position, then pop when a matching
pair is completed.

- Video: [Valid Parentheses](https://www.youtube.com/watch?v=WTzjTskDFMg) — NeetCode

Base bracket-matching algorithm:

```python
opening_for = {")": "(", "]": "[", "}": "{"}
stack = []
for ch in text:
    if ch in "([{":
        stack.append(ch)
    elif ch in opening_for:
        if not stack or stack.pop() != opening_for[ch]:
            return False
return not stack
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) (NC150) | Easy | O(n) | O(n) | [Valid Parentheses](https://www.youtube.com/watch?v=WTzjTskDFMg) | [Code](../practice/valid_parentheses.py) |
| [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Medium | O(n) | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=mgQ4O9iUEbg) |  |
| [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=qYlHrAKJfyA) |  |
| [Decode String](https://leetcode.com/problems/decode-string/) | Medium | O(n + L) | O(n + L) | [NeetCode](https://www.youtube.com/watch?v=qB0zZpBJlh8) |  |

For Decode String, `n` is the encoded length and `L` is the decoded output
length.

## 2. Monotonic stack

**Use it when:** Each item needs its next greater or smaller value, and newer
items can resolve earlier items that have not found a boundary yet.

Keep values or indices in increasing or decreasing order. Pop entries when a
new value resolves the next-greater or next-smaller question for them.

- Videos: [Next Greater Element](https://www.youtube.com/watch?v=NXOOYYwpbg4) — Aditya Verma;
  [Daily Temperatures](https://www.youtube.com/watch?v=cTBiBSnjO3c) — NeetCode

For next-greater values, keep indices whose answers are not known yet:

```python
stack = []
answer = [-1] * len(nums)
for i, value in enumerate(nums):
    while stack and nums[stack[-1]] < value:
        answer[stack.pop()] = value
    stack.append(i)
```

Reverse the comparison for next-smaller problems.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) (NC150) | Medium | O(n) | O(n) | [Daily Temperatures](https://www.youtube.com/watch?v=cTBiBSnjO3c) |  |
| [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | O(n + m) | O(n) | [NeetCode](https://www.youtube.com/watch?v=68a1Dc_qVq4) |  |
| [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium | O(n) | O(n) | [take U forward](https://www.youtube.com/watch?v=7PrncD7v9YQ) |  |
| [Car Fleet](https://leetcode.com/problems/car-fleet/) (NC150) | Medium | O(n log n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=Pr6T-3yB9RM) |  |

## 3. Boundaries and histogram problems

**Use it when:** A value's contribution or rectangle width extends until a
nearest smaller or greater element blocks it.

Use a monotonic stack to find the nearest smaller or greater boundary for each
element, then calculate its contribution over a range.

- Videos: [Maximum Area Histogram](https://www.youtube.com/watch?v=J2X70jj_I1o) — Aditya Verma;
  [Largest Rectangle in Histogram](https://www.youtube.com/watch?v=zx5Sw9130L0) — NeetCode

For each bar, pop taller bars to calculate their widest rectangle:

```python
stack = []
best = 0
for right in range(len(heights) + 1):
    current = heights[right] if right < len(heights) else 0
    while stack and heights[stack[-1]] > current:
        height = heights[stack.pop()]
        left = stack[-1] + 1 if stack else 0
        best = max(best, height * (right - left))
    stack.append(right)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) (NC150) | Hard | O(n) | O(n) | [Maximum Area Histogram](https://www.youtube.com/watch?v=J2X70jj_I1o)<br>[Largest Rectangle in Histogram](https://www.youtube.com/watch?v=zx5Sw9130L0) |  |
| [Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium | O(n) | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=aX1F2-DrBkQ) |  |
| [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard | O(r * c) | O(c) | [take U forward](https://www.youtube.com/watch?v=ttVu6G7Ayik) |  |

## 4. Expression evaluation

**Use it when:** Tokens must be evaluated in a defined order, such as postfix
expressions or operators with precedence.

Use a stack to hold operands or operators while respecting evaluation order.

- Video: [Evaluate Reverse Polish Notation](https://www.youtube.com/watch?v=iu0082c4HDE) — NeetCode

For Reverse Polish Notation, pop the right operand before the left:

```python
stack = []
for token in tokens:
    if token_is_operator(token):
        right = stack.pop()
        left = stack.pop()
        stack.append(apply(token, left, right))
    else:
        stack.append(int(token))
answer = stack[-1]
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) (NC150) | Medium | O(n) | O(n) | [Evaluate Reverse Polish Notation](https://www.youtube.com/watch?v=iu0082c4HDE) |  |
| [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Hard | O(n) | O(n) | [Cracking FAANG](https://www.youtube.com/watch?v=zsJ-J08Qgdk) |  |
| [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium | O(n) | O(1) | [Cracking FAANG](https://www.youtube.com/watch?v=W3Rg4HVSZ9k) |  |

## 5. Stack with auxiliary state

**Use it when:** A stack must support an extra query, such as retrieving its
minimum or maximum, in O(1).

Store extra information alongside stack values so operations such as retrieving
the current minimum stay constant-time.

- Video: [Design Min Stack](https://www.youtube.com/watch?v=qkLl7nAwDPo) — NeetCode

Store each value with the minimum seen at that point:

```python
stack = []

def push(value):
    minimum = min(value, stack[-1][1]) if stack else value
    stack.append((value, minimum))

def get_min():
    return stack[-1][1]
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Min Stack](https://leetcode.com/problems/min-stack/) (NC150) | Medium | O(1) per operation | O(n) | [Design Min Stack](https://www.youtube.com/watch?v=qkLl7nAwDPo) |  |
| [Design a Stack With Increment Operation](https://leetcode.com/problems/design-a-stack-with-increment-operation/) | Medium | O(1) amortized per operation | O(n) | [NeetCoders](https://www.youtube.com/watch?v=riiRy5YdjVA) |  |

## 6. Implementing one structure using another

**Use it when:** A problem requires queue or stack behavior but only provides
the other structure's operations.

Use two stacks to provide queue behavior, or a queue to provide stack behavior.

- Video: [Implement Stack Using Queues](https://www.youtube.com/watch?v=rW4vm0-DLYc) — NeetCode

For a stack backed by one queue, rotate older values behind the newest value
after each push:

```python
from collections import deque

queue = deque()

def push(value):
    queue.append(value)
    for _ in range(len(queue) - 1):
        queue.append(queue.popleft())

def pop():
    return queue.popleft()
```

Push is O(n) and pop is O(1). The complementary queue-with-two-stacks
implementation has amortized O(1) operations.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Implement Stack Using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy | O(n) push, O(1) pop | O(n) | [Implement Stack Using Queues](https://www.youtube.com/watch?v=rW4vm0-DLYc) |  |
| [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | O(1) amortized per operation | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=eanwa3ht3YQ) | [Code](../practice/implement_queue_using_stacks.py) |
