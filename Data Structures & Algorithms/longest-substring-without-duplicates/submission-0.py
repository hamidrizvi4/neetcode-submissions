class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maap = {}
        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] in maap:
                l = max(maap[s[r]] + 1, l)
            maap[s[r]] = r
            res = max(res, r - l + 1)
        return res