# Bit Manipulation

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 4 | 1 | 0 |

Bit operations process an integer's binary representation directly. They are
useful for parity, masks, and fixed-width integer tasks. Time bounds include
work to produce results; extra-space bounds exclude returned output.

## 1. XOR for paired values

**Use it when:** Values cancel in pairs under XOR, leaving a unique or
unpaired value to identify.

Because `x ^ x == 0` and `x ^ 0 == x`, XORing all values leaves the one value
that appears only once.

- Video: [Single Number](https://www.youtube.com/watch?v=qMPX1AOa83k) — NeetCode

```python
answer = 0
for value in nums:
    answer ^= value
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Single Number](https://leetcode.com/problems/single-number/) (NC150) | Easy | O(n) | O(1) | [Single Number](https://www.youtube.com/watch?v=qMPX1AOa83k) |  |

## 2. Read and transform bits

**Use it when:** The task asks about individual bits, bit flags, or fixed-width
integer representations.

Use shifts and masks to inspect one bit at a time. For fixed-width problems,
process exactly the specified number of bits.

- Video: [Number of 1 Bits](https://www.youtube.com/watch?v=5Km3utixwZs) — NeetCode

```python
ones = 0
for _ in range(bit_width):
    ones += value & 1
    value >>= 1
```

For reversing the same fixed-width word:

```python
reversed_value = 0
for _ in range(bit_width):
    reversed_value = (reversed_value << 1) | (value & 1)
    value >>= 1
```

For counting set bits for every value from zero through `n`:

```python
bits = [0] * (n + 1)
for value in range(1, n + 1):
    bits[value] = bits[value >> 1] + (value & 1)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) (NC150) | Easy | O(w) | O(1) | [Number of 1 Bits](https://www.youtube.com/watch?v=5Km3utixwZs) |  |
| [Reverse Bits](https://leetcode.com/problems/reverse-bits/) (NC150) | Easy | O(w) | O(1) | [NeetCode](https://www.youtube.com/watch?v=UcoN6UjAI64) |  |
| [Counting Bits](https://leetcode.com/problems/counting-bits/) (NC150) | Easy | O(n) | O(1), excluding the result | [NeetCode](https://www.youtube.com/watch?v=RyBM56RIWrM) |  |
| [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) (NC150) | Medium | O(w) | O(1) | [NeetCode](https://www.youtube.com/watch?v=gVUrDV4tZfY) |  |

For addition without `+`, XOR gives the partial sum and AND shifted left gives
the carry. Mask intermediate values to the fixed word width.

```python
mask = (1 << bit_width) - 1
while second:
    carry = (first & second) << 1
    first = (first ^ second) & mask
    second = carry & mask
return first if first < (1 << (bit_width - 1)) else ~(first ^ mask)
```

`w` is the fixed integer width. The NeetCode list's Missing Number problem is
kept with array index-placement practice in [Arrays](arrays.md); XOR is another
valid solution for it.
