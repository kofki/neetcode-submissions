class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # compare if they have the same number of characters for all characters
        return Counter(s) == Counter(t)
