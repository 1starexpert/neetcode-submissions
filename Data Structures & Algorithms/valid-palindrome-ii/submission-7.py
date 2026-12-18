class Solution:
    def validPalindrome(self, s: str) -> bool:
        """
        eceec
        """
        l = 0
        r = len(s) - 1
        while l <= r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                skipL = s[l + 1: r + 1]
                skipR = s[l : r]
                return skipL == skipL[::-1] or skipR == skipR[::-1]
        return True

        