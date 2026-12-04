class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        return next((i for i in range((n + 1) // 2) if s[i] == s[~i]), -1)
