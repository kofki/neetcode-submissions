class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for word in strs:
            char = [0] * 26
            for character in word:
                char[ord(character) - ord('a')] += 1
            anagrams[tuple(char)].append(word)
        return list(anagrams.values())