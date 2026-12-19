# Problem: https://leetcode.com/problems/design-add-and-search-words-data-structure/

class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, TrieNode] = {}
        # Distinguishes a complete word from a prefix.
        self.is_end_of_word = False

class WordDictionary:
    def __init__(self) -> None:
        self.root = TrieNode()

    def _getOrCreateNode(self, root: TrieNode, ch:str) -> TrieNode:
        if ch not in root.children:
            root.children[ch] = TrieNode()

        return root.children[ch]


    def addWord(self, word: str) -> None:
        n = len(word)

        def recurse(node: TrieNode, i: int):
            # The full word has been added to the Trie.
            if i >= n:
                node.is_end_of_word = True
                return

            childNode = self._getOrCreateNode(node, word[i])
            recurse(childNode, i + 1)

        recurse(self.root, 0)

    def search(self, word: str) -> bool:
        n = len(word)

        def recurse(node: TrieNode, i: int) -> bool:
            # Reached end of word
            if i == n:
                return node.is_end_of_word

            # A wildcard matches any one letter, so try every child.
            if word[i] == ".":
                for child in node.children.values():
                    if recurse(child, i + 1):
                        return True
                return False

            # character not found
            if word[i] not in node.children:
                return False

            return recurse(node.children[word[i]], i + 1)

        return recurse(self.root, 0)


if __name__ == "__main__":
    word_dictionary = WordDictionary()
    for word in ("bad", "dad", "mad"):
        word_dictionary.addWord(word)

    examples = (("pad", False), ("bad", True), (".ad", True), ("b..", True))
    for word, expected in examples:
        print(f"{word}: {word_dictionary.search(word)} (expected {expected})")
