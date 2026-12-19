class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)
        current = ""
        for i in range(n):
            current += words[i]
            if not s.startswith(current):
                return False
            if s == current:
                return True
        return False