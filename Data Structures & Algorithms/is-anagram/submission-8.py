class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # compare if they have the same number of characters for all characters
        total_characters = {}
        for character in s:
            total_characters[character] = total_characters.get(character, 0) + 1

        total_t = {}
        for character in t:
            total_t[character] = total_t.get(character, 0) + 1
        return total_characters == total_t
