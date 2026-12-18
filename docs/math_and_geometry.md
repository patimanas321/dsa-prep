# Math and Geometry

These interview problems use number properties, arithmetic, or in-place matrix
transforms. Time bounds include work to produce results; extra-space bounds
exclude returned output.

## 1. Number properties and cycles

For iterative number transforms, detect cycles with a set or use Floyd's
slow/fast-pointer method to keep extra space constant.

- Video: [Happy Number](https://www.youtube.com/watch?v=ljz85bxOYJ0) — NeetCode

```python
slow = fast = n
while True:
    slow = transform(slow)
    fast = transform(transform(fast))
    if slow == fast:
        return slow == 1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space |
|---|---|---:|---:|
| [Happy Number](https://leetcode.com/problems/happy-number/) (NC150) | Easy | O(log n) | O(1) |
| [Reverse Integer](https://leetcode.com/problems/reverse-integer/) (NC150) | Medium | O(log n) | O(1) |

```python
sign = -1 if value < 0 else 1
remaining = abs(value)
reversed_value = 0
while remaining:
    reversed_value = reversed_value * 10 + remaining % 10
    remaining //= 10
reversed_value *= sign
return reversed_value if -(2**31) <= reversed_value < 2**31 else 0
```

## 2. Arithmetic and exponentiation

Process digits from right to left when carrying, and use exponentiation by
squaring to reduce the number of multiplications.

- Video: [Pow(x, n)](https://www.youtube.com/watch?v=g9YQyYi4IQQ) — NeetCode

For incrementing a number represented as digits:

```python
for index in range(len(digits) - 1, -1, -1):
    if digits[index] < 9:
        digits[index] += 1
        return digits
    digits[index] = 0
return [1] + digits
```

For multiplying decimal strings, accumulate digit products into shifted
positions:

```python
result = [0] * (len(first) + len(second))
for i in range(len(first) - 1, -1, -1):
    for j in range(len(second) - 1, -1, -1):
        product = int(first[i]) * int(second[j]) + result[i + j + 1]
        result[i + j + 1] = product % 10
        result[i + j] += product // 10
```

For exponentiation by squaring:

```python
result = 1
if exponent < 0:
    base = 1 / base
    exponent = -exponent
while exponent:
    if exponent % 2:
        result *= base
    base *= base
    exponent //= 2
```

| Practice problem | Difficulty | Optimal time | Optimal extra space |
|---|---|---:|---:|
| [Plus One](https://leetcode.com/problems/plus-one/) (NC150) | Easy | O(n) | O(1), modifying input |
| [Pow(x, n)](https://leetcode.com/problems/powx-n/) (NC150) | Medium | O(log abs(n)) | O(1) |
| [Multiply Strings](https://leetcode.com/problems/multiply-strings/) (NC150) | Medium | O(n * m) | O(n + m) for the temporary digit buffer |

`n` and `m` are the lengths of the input strings.

The matrix geometry problems [Rotate Image](arrays.md),
[Spiral Matrix](arrays.md), and [Set Matrix Zeroes](arrays.md) remain in the
Arrays guide to avoid listing those questions twice.
