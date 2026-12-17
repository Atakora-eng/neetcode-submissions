class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # Build the trie using plain dictionaries as nodes
        root = {}
        for word in strs:
            node = root
            for ch in word:
                node = node.setdefault(ch, {})
            node["#"] = True              # marks where a word ends

        # Walk down while every word shares the next letter
        prefix = []
        node = root
        while len(node) == 1 and "#" not in node:
            ch = next(iter(node))
            prefix.append(ch)
            node = node[ch]

        return "".join(prefix)