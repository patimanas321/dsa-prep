# Tries

A trie (prefix tree) stores words by shared prefixes. Each edge represents one
character, so a word of length L can be inserted or searched in O(L) time.
Time bounds include work to produce results; extra-space bounds exclude
returned output.

## 1. Insert, exact search, and prefix search

Follow or create one child per character. Mark the final node as a complete
word so a prefix is not mistaken for a full word.

- Video: [Implement a Trie: Insert, Search, StartsWith](https://www.youtube.com/watch?v=oobqoCJlHA0) — NeetCode

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

root = TrieNode()
node = root
for ch in word:
    if ch not in node.children:
        node.children[ch] = TrieNode()
    node = node.children[ch]
node.is_word = True
```

| Practice problem | Difficulty | Optimal time | Optimal extra space |
|---|---|---:|---:|
| [Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/) (NC150) | Medium | O(L) per operation | O(S) |

`S` is the total number of characters inserted; `L` is the query length.

## 2. Wildcard search

When a pattern character can match many children, recursively explore those
branches and stop when one completes the pattern.

- Video: [Design Add and Search Words with Trie DFS](https://www.youtube.com/watch?v=BTf05gs_8iU) — NeetCode

```python
def search(node, pattern, index):
    if index == len(pattern):
        return node.is_word
    if pattern[index] != ".":
        child = node.children.get(pattern[index])
        return child is not None and search(child, pattern, index + 1)
    return any(search(child, pattern, index + 1)
               for child in node.children.values())
```

| Practice problem | Difficulty | Optimal time | Optimal extra space |
|---|---|---:|---:|
| [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) (NC150) | Medium | O(26^L) worst-case search | O(S) |
