# Arrays

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 5 | 24 | 1 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).
The core Hard question has [interview-frequency evidence](../README.md#hard-question-evidence).

These are core interview patterns, ordered from fundamentals to more specialized
problems. The practice lists are suggestions, not a requirement to solve them
all at once.

Each pattern has a base template; adapt its conditions and updates to the
specific problem.

Time bounds below are standard optimal targets; extra-space bounds exclude
returned output. Hash-map operations are expected O(1). For sort-based
problems, Python's sorting implementation may use O(n) temporary space.

## 1. Hashing and frequency maps

**Use it when:** A one-pass membership or count lookup can replace repeated
searches, such as detecting duplicates or matching values.

Use a set or dictionary to remember values or counts, often reducing repeated
searches to one pass.

- Video: [Two Sum](https://www.youtube.com/watch?v=KLlXCFG5TnA) — NeetCode

Frequency-map template:

```python
counts = {}
for value in nums:
    counts[value] = counts.get(value, 0) + 1
```

For focused practice on hash-map and set patterns, see
[Hash Maps and Sets](hash_maps_and_sets.md).

## 2. Two pointers

**Use it when:** The input is sorted or two ends of a range can move toward each
other to find a pair, partition, or valid range.

Move two indices through the array to find pairs or maintain a range. This is
especially useful with sorted input.

- Video: [3Sum](https://www.youtube.com/watch?v=jzZsG8n2R9A) — NeetCode

Base algorithm for a sorted two-sum search:

```python
left, right = 0, len(nums) - 1
while left < right:
    current_sum = nums[left] + nums[right]
    if current_sum == target:
        return [left, right]
    if current_sum < target:
        left += 1
    else:
        right -= 1
```

For other problems, change the condition that decides which pointer moves.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=cQ1Oz4ckceM) | [Code](../practice/two_sum_ii.py) |
| [3Sum](https://leetcode.com/problems/3sum/) (NC150) | Medium | O(n^2) | O(1), excluding sort workspace | [NeetCode](https://www.youtube.com/watch?v=jzZsG8n2R9A) | [Code](../practice/three_sum.py) |
| [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=UuiTKBwPgAo) | [Code](../practice/container_with_most_water.py) |

## 3. Sliding window

**Use it when:** The target is a contiguous subarray and a window's validity can
be maintained as its endpoints move.

Maintain a contiguous range. Use a fixed window for an exact size; use a
variable window when the problem's conditions let you expand or shrink it
safely.

- Videos: [Fixed-size window](https://www.youtube.com/watch?v=KtpqeN0Goro) and
  [variable-size window](https://www.youtube.com/watch?v=cyu_nuW5utA) — Aditya Verma

Fixed-size window:

```python
window_sum = sum(nums[i] for i in range(k))
best = window_sum
for right in range(k, len(nums)):
    window_sum += nums[right] - nums[right - k]
    best = max(best, window_sum)
```

Variable-size window:

```python
left = 0
for right, value in enumerate(nums):
    add_to_window(value)
    while window_is_invalid():
        remove_from_window(nums[left])
        left += 1
    update_answer(left, right)
```

The validity condition and window updates depend on the problem. The variable
template needs a condition that makes expanding and shrinking safe.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Max Sum Subarray of Size K (GFG)](https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1) | Easy | O(n) | O(1) | [Aditya Verma](https://www.youtube.com/watch?v=KtpqeN0Goro) | [Code](../practice/max_sum_subarray_of_size_k.py) |
| [First Negative Integer in Every Window of Size K (GFG)](https://www.geeksforgeeks.org/problems/first-negative-integer-in-every-window-of-size-k3345/1) | Medium | O(n) | O(k) | [Aditya Verma](https://www.youtube.com/watch?v=uUXXEgK2Jh8) | [Code](../practice/first_negative_in_every_window.py) |
| [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=aYqYMIqZx5s) | [Code](../practice/minimum_size_subarray_sum.py) |

For the first-negative problem, keep a deque of negative indices and remove
those outside the current window. The front is the first negative, or the
answer is `0` if the deque is empty.

For the optional longest-subarray-with-sum-K variant, prefix-sum indices also
handle negative values; its sliding-window explanation assumes nonnegative
values.

## 4. Prefix and suffix accumulations

**Use it when:** Range queries or per-index answers need accumulated
contributions from elements before or after that index.

Precompute or maintain cumulative values to answer range questions or combine
the contribution from each side of an index.

- Video: [Subarray Sum Equals K](https://www.youtube.com/watch?v=fFVZt-6sgyo) — NeetCode

Prefix array for range sums:

```python
prefix = [0] * (len(nums) + 1)
for i, value in enumerate(nums):
    prefix[i + 1] = prefix[i] + value

range_sum = prefix[right + 1] - prefix[left]
```

For counting subarrays with sum `k`, keep frequencies of earlier prefix sums:

```python
counts = {0: 1}
prefix_sum = answer = 0
for value in nums:
    prefix_sum += value
    answer += counts.get(prefix_sum - k, 0)
    counts[prefix_sum] = counts.get(prefix_sum, 0) + 1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=u89i60lYx8U) | [Code](../practice/find_pivot_index.py) |
| [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) (NC150) | Medium | O(n) | O(1), excluding output | [NeetCode](https://www.youtube.com/watch?v=bNvIQI2wAjk) | [Code](../practice/product_of_array_except_self.py) |
| [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | O(n) expected | O(min(n, k)) | [NeetCode](https://www.youtube.com/watch?v=bcXy-T4Sc3E) | [Code](../practice/subarray_sums_divisible_by_k.py) |
| [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (NC150) | Hard | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=ZI2z5pq0TqA) | [Code](../practice/trapping_rain_water.py) |

For the prefix-frequency solution to target-sum subarrays, see
[Hash Maps and Sets](hash_maps_and_sets.md).
For divisibility, count earlier prefix sums by remainder modulo `k`.

The Trapping Rain Water local solution uses two pointers and O(1) extra space.

## 5. Kadane's algorithm

**Use it when:** You need the best-sum contiguous subarray of variable length,
and negative values mean a sliding window cannot be shrunk by a simple rule.

Track the best-sum subarray ending at the current position; discard a negative
running prefix when it cannot help a future subarray.

- Video: [Maximum Subarray](https://www.youtube.com/watch?v=5WZl3MMT0Eg) — NeetCode

Base algorithm:

```python
current = best = nums[0]
for value in nums[1:]:
    current = max(value, current + value)
    best = max(best, current)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=5WZl3MMT0Eg) | [Code](../practice/maximum_subarray.py) |
| [Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=y1VEygeHpGU) |  |
| [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=fxT9KjakYPM) |  |
| [Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/) | Medium | O(n) | O(1) | [Cracking FAANG](https://www.youtube.com/watch?v=fTkkeDvqeIo) |  |

For absolute sums, track both maximum and minimum subarray sums. For circular
sums, compare the ordinary maximum with the total minus the minimum subarray,
while handling an all-negative array. For one deletion, track the best sum
with and without a deletion.

## 6. Binary search

**Use it when:** The input is sorted or a yes/no feasibility test changes
monotonically, so half the candidates can be discarded each step.

Use the sorted order, or a monotonic yes/no condition, to discard half of the
remaining search space at each step.

- Video: [Binary Search](https://www.youtube.com/watch?v=s4DPM8ct1pI) — NeetCode
- Video: [Binary Search on Answer](https://www.youtube.com/watch?v=IZP_8-JZqhM) — Aditya Verma

Base algorithm for an exact match in a sorted array:

```python
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Binary Search](https://leetcode.com/problems/binary-search/) (NC150) | Easy | O(log n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=s4DPM8ct1pI) |  |
| [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) (NC150) | Medium | O(log(rows * cols)) | O(1) | [NeetCode](https://www.youtube.com/watch?v=Ber2pi2C0j0) |  |
| [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) (NC150) | Medium | O(log n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=U8XENwh8Oy8) | [Code](../practice/search_in_rotated_sorted_array.py) |
| [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) (NC150) | Medium | O(log n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=nIVW4P8b1VA) |  |
| [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) (NC150) | Medium | O(n log M) | O(1) | [NeetCode](https://www.youtube.com/watch?v=U2SozAs9RzA) |  |
| [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | O(log n) | O(1) | [Aditya Verma](https://www.youtube.com/watch?v=zr_AoTxzn0Y) |  |
| [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium | O(log n) | O(1) | [Aditya Verma](https://www.youtube.com/watch?v=OINnBJTRrMU) |  |

For Koko, `M` is the largest pile size.

## 7. Sorting and intervals

**Use it when:** The task involves overlapping ranges or selecting compatible
intervals, and sorting makes neighboring decisions sufficient.

Sort intervals by their start or end, then scan once to merge overlaps or
select non-overlapping ranges.

- Video: [Merge Intervals](https://www.youtube.com/watch?v=44H3cEC2fFM) — NeetCode

Base algorithm:

```python
merged = []
for start, end in sorted(intervals):
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Merge Intervals](https://leetcode.com/problems/merge-intervals/) (NC150) | Medium | O(n log n) | O(n) for Python sort workspace | [NeetCode](https://www.youtube.com/watch?v=44H3cEC2fFM) |  |
| [Insert Interval](https://leetcode.com/problems/insert-interval/) (NC150) | Medium | O(n) | O(1), excluding output | [NeetCode](https://www.youtube.com/watch?v=A8NUOmlwOlM) |  |
| [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) (NC150) | Medium | O(n log n) | O(n) for Python sort workspace | [NeetCode](https://www.youtube.com/watch?v=nONCGxWoUfM) |  |
| [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) (NC150) | Easy | O(n log n) | O(n) for Python sort workspace | [NeetCode](https://www.youtube.com/watch?v=PaJxqZVPhbg) |  |
| [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) (NC150) | Medium | O(n log n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=FdzJmTCVyJU) | [Code](../practice/meeting_rooms_ii.py) |

## 8. Matrix traversal

**Use it when:** A matrix must be visited or transformed in a required order,
such as by rows, diagonals, layers, or boundaries.

Treat rows and columns as boundaries. Update those boundaries as you traverse
or transform the matrix.

- Video: [Spiral Matrix](https://www.youtube.com/watch?v=BJnMZNwUk1M) — NeetCode

For spiral traversal, keep four boundaries and shrink each after visiting it:

```python
def spiral_order(matrix):
    rows, cols = len(matrix), len(matrix[0])
    result = []
    top, bottom = 0, rows - 1
    left, right = 0, cols - 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) (NC150) | Medium | O(rows * cols) | O(1), excluding output | [NeetCode](https://www.youtube.com/watch?v=BJnMZNwUk1M) | [Code](../practice/spiral_matrix.py) |
| [Rotate Image](https://leetcode.com/problems/rotate-image/) (NC150) | Medium | O(n^2) | O(1) | [NeetCode](https://www.youtube.com/watch?v=fMSJSS7eO1w) |  |
| [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) (NC150) | Medium | O(rows * cols) | O(1) | [NeetCode](https://www.youtube.com/watch?v=T41rL0L3Pnw) |  |

## 9. Cyclic sort and index placement

**Use it when:** Values belong to a small range tied to the array length, and
you need missing or duplicate values with little extra space.

When values are constrained to a range related to the array length, place each
value at its matching index to find missing or duplicate values.

- Video: [Missing Number](https://www.youtube.com/watch?v=WnPLSRLSANE) — NeetCode

For values in `1..n`, place each value at index `value - 1`:

```python
i = 0
while i < len(nums):
    correct = nums[i] - 1
    if 1 <= nums[i] <= len(nums) and nums[i] != nums[correct]:
        nums[i], nums[correct] = nums[correct], nums[i]
    else:
        i += 1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Missing Number](https://leetcode.com/problems/missing-number/) (NC150) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=WnPLSRLSANE) |  |

## 10. In-place permutation

**Use it when:** You need the next or previous lexicographic arrangement of the
same elements without allocating another array.

Find the rightmost position that can be increased, swap it with the next
larger suffix value, then reverse the suffix into ascending order.

```python
pivot = len(nums) - 2
while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
    pivot -= 1

if pivot >= 0:
    successor = len(nums) - 1
    while nums[successor] <= nums[pivot]:
        successor -= 1
    nums[pivot], nums[successor] = nums[successor], nums[pivot]

left, right = pivot + 1, len(nums) - 1
while left < right:
    nums[left], nums[right] = nums[right], nums[left]
    left += 1
    right -= 1
```

If the input is already the greatest permutation, the entire array is reversed
to its smallest permutation.

Additional exercises for this pattern are in [optional practice](optional_practice.md).
