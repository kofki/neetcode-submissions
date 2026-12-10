class Solution:
    def longestPalindrome(self, s: str) -> str:
        # brute force: create every single substring in s O(n^2) and then confirming if palindrome O(n)
        # approach, assume every index is the center of a palindrome and expand around this center
        resIdx = 0
        resLen = 0
        for i in range(len(s)):
            l, r = i, i
            while l>= 0 and r < len(s) and s[l] == s[r]:
                if (r-l + 1) > resLen:
                    resIdx = l
                    resLen = r - l + 1
                l -= 1
                r += 1
            
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resIdx = l
                    resLen = r - l + 1
                l -= 1
                r += 1
        return s[resIdx : resIdx + resLen]

            
