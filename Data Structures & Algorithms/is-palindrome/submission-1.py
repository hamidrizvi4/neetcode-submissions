class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.alphaN(s[l]):
                l += 1
            while r > l and not self.alphaN(s[r]):
                r -= 1

            if s[l].upper() != s[r].upper():
                return False
            l, r = l + 1, r - 1
        return True


    def alphaN(self, x):
        return (ord('A') <= ord(x) <= ord ('Z') or 
        ord('a') <= ord(x) <= ord ('z') or
        ord('0') <= ord(x) <= ord ('9'))
        