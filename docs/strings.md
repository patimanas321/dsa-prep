# Strings

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 5 | 7 | 1 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).
The core Hard question has [interview-frequency evidence](../README.md#hard-question-evidence).

Many string problems use the same patterns as arrays, with character counts,
indices, and substrings as the data.

Each pattern has a base template; adapt its conditions and updates to the
specific problem.

Time bounds include work to produce results; extra-space bounds exclude
returned output. Let n and m be input string lengths, N the number of words, K
their average length, and Sigma the alphabet size. Trie space includes stored
dictionary characters.

## 1. Character counts and signatures

**Use it when:** Strings must be compared or grouped by their character
multiset, regardless of character order.

Count characters or build a canonical key to group strings that have the same
contents, such as anagrams.

- Video: [Group Anagrams](https://www.youtube.com/watch?v=vzdNOK2oB2E) — NeetCode

For lowercase English letters, use a fixed-size frequency signature:

```python
counts = [0] * 26
for ch in word:
    counts[ord(ch) - ord("a")] += 1
key = tuple(counts)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Valid Anagram](https://leetcode.com/problems/valid-anagram/) (NC150) | Easy | O(n) | O(1) for a fixed alphabet | [Valid Anagram](https://www.youtube.com/watch?v=9UtInBqnCgA) |  |
| [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | O(n + m) | O(1) for a fixed alphabet | [NeetCode](https://www.youtube.com/watch?v=G8xtZy0fDKg) |  |

For grouping strings by a canonical character-count key, see the
[Hash Maps and Sets](hash_maps_and_sets.md) guide.

## 2. Two pointers: palindromes and subsequences

**Use it when:** You compare characters from both ends for a palindrome, or
scan two strings together to check a subsequence.

Compare characters from opposite ends, or skip characters according to the
problem's rules.

- Video: [Valid Palindrome](https://www.youtube.com/watch?v=jJXJ16kPFWg) — NeetCode

Base palindrome check:

```python
left, right = 0, len(s) - 1
while left < right:
    if s[left] != s[right]:
        return False
    left += 1
    right -= 1
return True
```

For one allowed deletion, on a mismatch check the two possible skips: `left + 1`
or `right - 1`.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) (NC150) | Easy | O(n) | O(1) | [Valid Palindrome](https://www.youtube.com/watch?v=jJXJ16kPFWg) |  |
| [Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=JrxRYBwG6EI) |  |
| [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Easy | O(n + m) | O(1) | [Aditya Verma](https://www.youtube.com/watch?v=QVntmksK2es) |  |

For Is Subsequence, scan both strings from left to right, advancing the
subsequence pointer only when characters match.

## 3. Sliding window

**Use it when:** You need a contiguous substring satisfying a condition that
can be tracked with counts or membership as the window moves.

Maintain a substring while tracking character counts or membership. Move the
left edge when the current window violates the required condition.

- Video: [Longest Substring Without Repeating Characters](https://www.youtube.com/watch?v=wiGpQwVHdE0) — NeetCode

Variable-size window:

```python
left = 0
for right, ch in enumerate(s):
    add_to_window(ch)
    while window_is_invalid():
        remove_from_window(s[left])
        left += 1
    update_answer(left, right)
```

The window state and invalidity condition depend on the problem.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) (NC150) | Medium | O(n) expected | O(min(n, Sigma)) | [Longest Substring Without Repeating Characters](https://www.youtube.com/watch?v=wiGpQwVHdE0) | [Code](../practice/longest_substring_without_repeating_characters.py) |
| [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) (NC150) | Medium | O(n) | O(1) for uppercase English letters | [NeetCode](https://www.youtube.com/watch?v=gqXU1UyA8pk) |  |
| [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) (NC150) | Hard | O(n + m) | O(Sigma) | [NeetCode](https://www.youtube.com/watch?v=jSto0O4AJbM) |  |
| [Longest K Unique Characters Substring](https://www.geeksforgeeks.org/problems/longest-k-unique-characters-substring0853/1) | Medium | O(n) expected | O(min(n, Sigma)) | [Aditya Verma](https://www.youtube.com/watch?v=Lav6St0W_pQ) |  |

## 4. Expand around center

**Use it when:** You need palindromic substrings and can treat each character
or gap as a possible center.

For palindrome substrings, expand outward from each character and each gap
between characters.

- Video: [Longest Palindromic Substring](https://www.youtube.com/watch?v=XYQecbcd6_c) — NeetCode

Try both odd- and even-length centers:

```python
def expand(left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        record_palindrome(left, right)
        left -= 1
        right += 1

for center in range(len(s)):
    expand(center, center)
    expand(center, center + 1)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) (NC150) | Medium | O(n^2) | O(1), excluding output | [Longest Palindromic Substring](https://www.youtube.com/watch?v=XYQecbcd6_c) |  |
| [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) (NC150) | Medium | O(n^2) | O(1) | [NeetCode](https://www.youtube.com/watch?v=4RACzI5-du8) |  |

## 5. String matching and KMP

**Use it when:** You need to find a pattern in text efficiently, especially
when partial matches can share reusable prefixes.

Use a prefix table to avoid rechecking characters after a partial match fails.

- Video: [KMP: Find the First Occurrence in a String](https://www.youtube.com/watch?v=JoF0Z7nVSrA) — NeetCode

Build the longest-prefix-suffix table (`lps`) for a pattern:

```python
lps = [0] * len(pattern)
matched = 0
for i in range(1, len(pattern)):
    while matched and pattern[i] != pattern[matched]:
        matched = lps[matched - 1]
    if pattern[i] == pattern[matched]:
        matched += 1
    lps[i] = matched
```

Search for the first occurrence using the prefix table:

```python
if not pattern:
    return 0

matched = 0
for i, ch in enumerate(text):
    while matched and ch != pattern[matched]:
        matched = lps[matched - 1]
    if ch == pattern[matched]:
        matched += 1
        if matched == len(pattern):
            return i - len(pattern) + 1
return -1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy | O(n + m) | O(m) | [KMP: Find the First Occurrence in a String](https://www.youtube.com/watch?v=JoF0Z7nVSrA) |  |

## 6. Tries and prefixes

**Use it when:** Many words share prefixes and operations include prefix
queries, dictionary lookup, or incremental word insertion.

A trie shares common prefixes between words and supports efficient prefix
searches.

- Video: [Implement Trie: Insert, Search, StartsWith](https://www.youtube.com/watch?v=oobqoCJlHA0) — NeetCode

Basic trie insertion:

```python
node = root
for ch in word:
    if ch not in node.children:
        node.children[ch] = TrieNode()
    node = node.children[ch]
node.is_word = True
```

Start with `root = TrieNode()`. Search follows the same child links; exact-word
search also checks `is_word`.

For trie operations and wildcard search, see
[Miscellaneous: Tries](miscellaneous.md#5-insert-exact-search-and-prefix-search).
Grid backtracking practice is in [Backtracking](backtracking.md).

## 7. Dynamic programming on strings

**Use it when:** A string task asks whether a string can be segmented, or asks
for an optimal/counting result over subsequences or edits.

Define states over one or two string positions to solve segmentation,
subsequence, or edit problems.

- Video: [Longest Common Subsequence](https://www.youtube.com/watch?v=Ua0GhsJSlWM) — NeetCode

For Word Break, let `dp[i]` mean `s[i:]` can be segmented:

```python
dp = [False] * (len(s) + 1)
dp[len(s)] = True
for i in range(len(s) - 1, -1, -1):
    for word in words:
        end = i + len(word)
        if s.startswith(word, i) and dp[end]:
            dp[i] = True
            break
```

For two-string subsequence DP such as LCS, the state uses both string indices:

```text
dp[0][j] = dp[i][0] = 0
if first[i - 1] == second[j - 1]:
    dp[i][j] = dp[i - 1][j - 1] + 1
else:
    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
```

For string segmentation, subsequence, and edit-distance DP practice (including
the local Word Break solution), see
[Dynamic Programming](dynamic_programming.md).

## 8. Length-prefixed encoding

**Use it when:** You must serialize multiple arbitrary strings unambiguously,
even when the strings contain delimiter characters.

Prefix each string with its length and a delimiter. Length prefixes allow the
decoder to distinguish delimiters inside the original strings.

- Video: [Encode and Decode Strings](https://www.youtube.com/watch?v=B1k_sxOSgv8) — NeetCode

```python
encoded = "".join(f"{len(value)}#{value}" for value in values)

decoded = []
index = 0
while index < len(encoded):
    delimiter = encoded.index("#", index)
    length = int(encoded[index:delimiter])
    start = delimiter + 1
    decoded.append(encoded[start:start + length])
    index = start + length
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/) (NC150) | Medium | O(S) | O(N) temporary references, excluding output | [Encode and Decode Strings](https://www.youtube.com/watch?v=B1k_sxOSgv8) |  |

`S` is the total number of characters and `N` is the number of strings.
