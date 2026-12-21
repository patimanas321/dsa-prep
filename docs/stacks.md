# Stacks

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 3 | 6 | 1 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).

A stack is last-in, first-out (LIFO). Stack problems often involve nested
structure, remembering unresolved values, or processing items in reverse order.

Adapt each template's conditions and updates to the specific problem.

Time bounds include work to produce results; extra-space bounds exclude
returned output. Let n be the input size, r and c the matrix dimensions, and q
the number of operations. Design-problem operation costs are given per
operation.

## 1. Matching, nesting, and evaluation

**Use it when:** Items must be matched or processed in last-in, first-out
order, as with balanced delimiters, nested structures, or postfix expressions.

Push an expected closing symbol or opening position, then pop when a matching
pair is completed. For postfix expressions, push operands and pop the right
operand before the left when applying an operator.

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
| [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) (NC150) | Easy | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=WTzjTskDFMg) | [Code](../practice/valid_parentheses.py) |
| [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Medium | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=mgQ4O9iUEbg) |  |
| [Decode String](https://leetcode.com/problems/decode-string/) | Medium | O(n + L) | O(n + L) | [NeetCode](https://www.youtube.com/watch?v=qB0zZpBJlh8) |  |
| [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) (NC150) | Medium | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=iu0082c4HDE) |  |

For Decode String, `n` is the encoded length and `L` is the decoded output
length.

## 2. Monotonic stack

**Use it when:** Each item needs its next greater or smaller value, or a range
extends until a greater or smaller value blocks it.

Keep values or indices in increasing or decreasing order. Pop entries when a
new value resolves the next-greater or next-smaller question for them.

For next-greater values, keep indices whose answers are not known yet:

```python
stack = []
answer = [-1] * len(nums)
for i, value in enumerate(nums):
    while stack and nums[stack[-1]] < value:
        answer[stack.pop()] = value
    stack.append(i)
```

Reverse the comparison for next-smaller problems. For histogram boundaries,
pop taller bars to calculate their widest rectangle:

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
| [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | O(n + m) | O(n) | [NeetCode](https://www.youtube.com/watch?v=68a1Dc_qVq4) |  |
| [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) (NC150) | Medium | O(n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=cTBiBSnjO3c) |  |
| [Car Fleet](https://leetcode.com/problems/car-fleet/) (NC150) | Medium | O(n log n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=Pr6T-3yB9RM) |  |
| [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) (NC150) | Hard | O(n) | O(n) | [Maximum Area Histogram](https://www.youtube.com/watch?v=J2X70jj_I1o)<br>[NeetCode](https://www.youtube.com/watch?v=zx5Sw9130L0) |  |

## 3. Stack design

**Use it when:** A stack must support an extra query or implement a different
data structure's behavior.

To implement a queue with two stacks, push new values onto an input stack.
When the output stack is empty, transfer all input values to it before removing
or inspecting the front. Each value is transferred at most once, so operations
take amortized O(1) time.

For a minimum query, store each value with the minimum seen at that point:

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
| [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | O(1) amortized per operation | O(n) | [NeetCode](https://www.youtube.com/watch?v=eanwa3ht3YQ) | [Code](../practice/implement_queue_using_stacks.py) |
| [Min Stack](https://leetcode.com/problems/min-stack/) (NC150) | Medium | O(1) per operation | O(n) | [NeetCode](https://www.youtube.com/watch?v=qkLl7nAwDPo) |  |
