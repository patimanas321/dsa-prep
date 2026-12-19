# Stacks

A stack is last-in, first-out (LIFO). Stack problems often involve nested
structure, remembering unresolved values, or processing items in reverse order.

Each pattern has a base template; adapt its conditions and updates to the
specific problem.

Time bounds include work to produce results; extra-space bounds exclude
returned output. Let n be the input size, r and c the matrix dimensions, and q
the number of operations. Design-problem operation costs are given per
operation.

## 1. Matching and nested structures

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
| [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Medium | O(n) | O(n) |  |  |
| [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | O(n) | O(n) |  |  |
| [Decode String](https://leetcode.com/problems/decode-string/) | Medium | O(n + L) | O(n + L) |  |  |

For Decode String, `n` is the encoded length and `L` is the decoded output
length.

## 2. Monotonic stack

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
| [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | O(n + m) | O(n) |  |  |
| [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium | O(n) | O(n) |  |  |
| [Car Fleet](https://leetcode.com/problems/car-fleet/) (NC150) | Medium | O(n log n) | O(n) |  |  |

## 3. Boundaries and histogram problems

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
| [Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Medium | O(n) | O(n) |  |  |
| [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard | O(r * c) | O(c) |  |  |

## 4. Expression evaluation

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
| [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Hard | O(n) | O(n) |  |  |
| [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium | O(n) | O(1) |  |  |

## 5. Stack with auxiliary state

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
| [Design a Stack With Increment Operation](https://leetcode.com/problems/design-a-stack-with-increment-operation/) | Medium | O(1) amortized per operation | O(n) |  |  |

## 6. Implementing one structure using another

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
| [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | O(1) amortized per operation | O(n) |  |  |
