class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t: 
            return ""
        
        countT = {}

        for c in t:
            countT[c] = 1 + countT.get(c,0)

        l, r = 0, 0
        window = {}
        have = 0
        need = len(countT)

        res = [-1, -1]
        resLen = float("inf")

        for r in range(len(s)):
            c = s[r]
            window[s[r]] = 1 + window.get(s[r], 0)

            if c in countT and window[c] == countT[c]:
                have += 1

            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                leftChar = s[l]
                window[leftChar] -= 1

                if leftChar in countT and window[leftChar] < countT[leftChar]:
                    have -= 1

                l += 1
        if resLen == float("inf"):
            return ""

        return s[res[0]:res[1] + 1]

        



